package MTCSC;

import java.io.Serializable;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.Arrays;

import weka.classifiers.AbstractClassifier;
import weka.classifiers.Classifier;
import weka.classifiers.functions.MultilayerPerceptron;
import weka.classifiers.functions.SimpleLinearRegression;
import weka.classifiers.trees.RandomForest;
import weka.core.Attribute;
import weka.core.DenseInstance;
import weka.core.Instance;
import weka.core.Instances;
import weka.core.SerializationHelper;

public class LinearModel {
    public static final String MODEL_RANDOM_FOREST = "RandomForest";
    public static final String MODEL_SIMPLE_LINEAR_REGRESSION = "SimpleLinearRegression";
    public static final String MODEL_TWO_LAYER_PERCEPTRON = "TwoLayerPerceptron";
    public static final String MODEL_XGBOOST = "XGBoost";
    public static final String[] valid_methods = {MODEL_RANDOM_FOREST, MODEL_SIMPLE_LINEAR_REGRESSION, MODEL_TWO_LAYER_PERCEPTRON, MODEL_XGBOOST};

    private static final double DEFAULT_TRAIN_RATIO = 0.8;

    private final int inputDim;
    private String modelName;
    private Classifier[] classifiers;
    private int windowK;
    private Instances header;
    private boolean trained;

    public static boolean verify_model_name(String model) {
        return Arrays.asList(valid_methods).contains(model);
    }
    public LinearModel(int inputDim) throws Exception {
        this(inputDim, MODEL_RANDOM_FOREST);
    }

    public LinearModel(int inputDim, String modelName) throws Exception {
        if (inputDim <= 0) {
            throw new IllegalArgumentException("inputDim must be > 0");
        }
        this.inputDim = inputDim;
        this.modelName = normalizeModelName(modelName);
        this.classifiers = null;
        this.windowK = -1;
        this.trained = false;
    }

    public TrainResult train(List<double[]> sequence, int k) throws Exception {
        return train(sequence, k, DEFAULT_TRAIN_RATIO);
    }

    public TrainResult train(List<double[]> sequence, int k, double trainRatio) throws Exception {
        validateSequence(sequence);
        if (k <= 0) {
            throw new IllegalArgumentException("k must be > 0");
        }
        if (trainRatio <= 0.0 || trainRatio >= 1.0) {
            throw new IllegalArgumentException("trainRatio must be in (0, 1)");
        }
        if (sequence.size() <= k) {
            throw new IllegalArgumentException("sequence length must be > k");
        }

        int sampleCount = sequence.size() - k;
        if (sampleCount < 2) {
            throw new IllegalArgumentException("not enough samples for train/test split");
        }

        int trainSize = (int) Math.floor(sampleCount * trainRatio);
        trainSize = Math.max(1, Math.min(trainSize, sampleCount - 1));
        int testSize = sampleCount - trainSize;

        double totalTrainSse = 0.0;
        double totalTestSse = 0.0;
        int totalTrainCount = 0;
        int totalTestCount = 0;
        this.classifiers = new Classifier[this.inputDim];
        for (int d = 0; d < this.inputDim; d++) {
            Instances allDim = createDataset("linear_model_dim_" + d, k, sampleCount);
            for (int i = k; i < sequence.size(); i++) {
                allDim.add(buildSample(sequence, i, k, d, allDim));
            }

            Instances trainDim = new Instances(allDim, 0, trainSize);
            Instances testDim = new Instances(allDim, trainSize, testSize);

            Classifier clf = createClassifier(this.modelName);
            clf.buildClassifier(trainDim);
            this.classifiers[d] = clf;

            totalTrainSse += sumSquaredError(clf, trainDim);
            totalTestSse += sumSquaredError(clf, testDim);
            totalTrainCount += trainDim.numInstances();
            totalTestCount += testDim.numInstances();
        }

        this.windowK = k;
        this.header = createDataset("linear_model_header", k, 0);
        this.trained = true;

        double trainMse = totalTrainCount == 0 ? Double.NaN : totalTrainSse / totalTrainCount;
        double testMse = totalTestCount == 0 ? Double.NaN : totalTestSse / totalTestCount;
        return new TrainResult(trainSize, testSize, trainMse, testMse);
    }

    public double[] predict(ArrayList<double[]> history) throws Exception {
        ensureTrained();
        if (history == null || history.size() != this.windowK) {
            throw new IllegalArgumentException("history size must equal k = " + this.windowK);
        }
        for (double[] vec : history) {
            validateVector(vec);
        }

        double[] output = new double[this.inputDim];
        for (int targetDim = 0; targetDim < this.inputDim; targetDim++) {
            Instance inst = buildPredictInstance(history, targetDim, this.header);
            output[targetDim] = this.classifiers[targetDim].classifyInstance(inst);
        }
        return output;
    }

    public void save(String filePath) throws Exception {
        ensureTrained();
        Path path = Paths.get(filePath);
        Path parent = path.getParent();
        if (parent != null) {
            Files.createDirectories(parent);
        }

        ModelBundle bundle = new ModelBundle(
                this.inputDim,
                this.modelName,
                this.windowK,
                this.header,
                copyClassifiers(this.classifiers));
        SerializationHelper.write(path.toString(), bundle);
    }

    public static LinearModel load(String filePath) throws Exception {
        Object obj = SerializationHelper.read(filePath);
        if (!(obj instanceof ModelBundle)) {
            throw new IllegalArgumentException("invalid model file: " + filePath);
        }
        ModelBundle bundle = (ModelBundle) obj;

        LinearModel model = new LinearModel(bundle.inputDim, bundle.modelName);
        model.windowK = bundle.windowK;
        model.header = new Instances(bundle.header, 0);
        model.classifiers = copyClassifiers(bundle.classifiers);
        model.trained = true;
        return model;
    }

    public int getInputDim() {
        return inputDim;
    }

    public String getModelName() {
        return modelName;
    }

    public int getWindowK() {
        return windowK;
    }

    private static String normalizeModelName(String modelName) {
        if (modelName == null || modelName.trim().isEmpty()) {
            return MODEL_RANDOM_FOREST;
        }
        String trimmed = modelName.trim();
        if (MODEL_RANDOM_FOREST.equalsIgnoreCase(trimmed)) {
            return MODEL_RANDOM_FOREST;
        }
        if (MODEL_SIMPLE_LINEAR_REGRESSION.equalsIgnoreCase(trimmed)) {
            return MODEL_SIMPLE_LINEAR_REGRESSION;
        }
        if (MODEL_TWO_LAYER_PERCEPTRON.equalsIgnoreCase(trimmed)
                || "MultilayerPerceptron".equalsIgnoreCase(trimmed)) {
            return MODEL_TWO_LAYER_PERCEPTRON;
        }
        if (MODEL_XGBOOST.equalsIgnoreCase(trimmed)) {
            return MODEL_XGBOOST;
        }
        throw new IllegalArgumentException("unsupported model: " + modelName);
    }

    private static Classifier createClassifier(String modelName) throws Exception {
        if (MODEL_RANDOM_FOREST.equals(modelName)) {
            RandomForest rf = new RandomForest();
            rf.setOptions(new String[] {"-I", "200", "-depth", "10"});
            return rf;
        } else if (MODEL_SIMPLE_LINEAR_REGRESSION.equals(modelName)) {
            return new SimpleLinearRegression();
        } else if (MODEL_TWO_LAYER_PERCEPTRON.equals(modelName)) {
            return createTwoLayerPerceptron();
        } else if (MODEL_XGBOOST.equals(modelName)) {
            return createXGBoostClassifier();
        }
        throw new IllegalArgumentException("unsupported model: " + modelName);
    }

    private static Classifier createTwoLayerPerceptron() throws Exception {
        MultilayerPerceptron mlp = new MultilayerPerceptron();
        mlp.setHiddenLayers("20,10");
        mlp.setLearningRate(0.1);
        mlp.setMomentum(0.2);
        mlp.setTrainingTime(200);
        mlp.setSeed(42);
        mlp.setNormalizeAttributes(true);
        mlp.setNormalizeNumericClass(true);
        return mlp;
    }

    private static Classifier createXGBoostClassifier() throws Exception {
        // Use reflection so the project can compile without Weka's XGBoost package present.
        final String xgbClass = "weka.classifiers.trees.XGBoost";
        try {
            Class<?> clazz = Class.forName(xgbClass);
            if (!Classifier.class.isAssignableFrom(clazz)) {
                throw new IllegalStateException(xgbClass + " is not a Weka Classifier");
            }
            Classifier clf = (Classifier) clazz.getDeclaredConstructor().newInstance();
            setXGBoostParam(clf, "silent", 1);
            return clf;
        } catch (ClassNotFoundException e) {
            throw new IllegalStateException(
                    "MODEL_XGBOOST requires Weka XGBoost package. Missing class: " + xgbClass
                            + ". Install Weka package 'XGBoost' and ensure related jars are on classpath.",
                    e);
        }
    }

    @SuppressWarnings("unchecked")
    private static void setXGBoostParam(Classifier clf, String name, Object value) throws Exception {
        java.lang.reflect.Field paramsField = clf.getClass().getDeclaredField("params");
        paramsField.setAccessible(true);
        Map<String, Object> params = (Map<String, Object>) paramsField.get(clf);
        params.put(name, value);
    }

    private Instances createDataset(String relationName, int k, int capacity) {
        ArrayList<Attribute> attrs = new ArrayList<>();
        for (int t = 0; t < k; t++) {
            for (int d = 0; d < this.inputDim; d++) {
                attrs.add(new Attribute("x_t" + t + "_d" + d));
            }
        }
        attrs.add(new Attribute("target"));
        Instances data = new Instances(relationName, attrs, capacity);
        data.setClassIndex(data.numAttributes() - 1);
        return data;
    }

    private Instance buildSample(List<double[]> sequence, int curIndex, int k, int targetDim, Instances dataset) {
        double[] current = sequence.get(curIndex);
        double[] values = new double[k * this.inputDim + 1];
        int idx = 0;
        for (int t = curIndex - k; t < curIndex; t++) {
            double[] vec = sequence.get(t);
            for (int d = 0; d < this.inputDim; d++) {
                values[idx++] = vec[d];
            }
        }
        values[idx] = current[targetDim];
        DenseInstance inst = new DenseInstance(1.0, values);
        inst.setDataset(dataset);
        return inst;
    }

    private Instance buildPredictInstance(List<double[]> history, int targetDim, Instances dataset) {
        double[] values = new double[this.windowK * this.inputDim + 1];
        int idx = 0;
        for (double[] vec : history) {
            for (int d = 0; d < this.inputDim; d++) {
                values[idx++] = vec[d];
            }
        }
        values[idx] = 0.0;
        DenseInstance inst = new DenseInstance(1.0, values);
        inst.setDataset(dataset);
        return inst;
    }

    private static double sumSquaredError(Classifier classifier, Instances data) throws Exception {
        if (data.numInstances() == 0) {
            return Double.NaN;
        }
        double sse = 0.0;
        for (int i = 0; i < data.numInstances(); i++) {
            Instance inst = data.instance(i);
            double pred = classifier.classifyInstance(inst);
            double err = pred - inst.classValue();
            sse += err * err;
        }
        return sse;
    }

    private void validateVector(double[] vec) {
        if (vec == null || vec.length != this.inputDim) {
            throw new IllegalArgumentException("each vector length must be inputDim = " + this.inputDim);
        }
    }

    private void ensureTrained() {
        if (!this.trained || this.classifiers == null || this.header == null || this.windowK <= 0) {
            throw new IllegalStateException("model is not trained/loaded");
        }
    }

    private void validateSequence(List<double[]> sequence) {
        if (sequence == null || sequence.isEmpty()) {
            throw new IllegalArgumentException("sequence must not be empty");
        }
        for (double[] vec : sequence) {
            validateVector(vec);
        }
    }

    private static Classifier[] copyClassifiers(Classifier[] source) throws Exception {
        Classifier[] copied = new Classifier[source.length];
        for (int i = 0; i < source.length; i++) {
            copied[i] = AbstractClassifier.makeCopy(source[i]);
        }
        return copied;
    }

    private static class ModelBundle implements Serializable {
        private static final long serialVersionUID = 1L;
        private final int inputDim;
        private final String modelName;
        private final int windowK;
        private final Instances header;
        private final Classifier[] classifiers;

        private ModelBundle(int inputDim, String modelName, int windowK, Instances header, Classifier[] classifiers) {
            this.inputDim = inputDim;
            this.modelName = modelName;
            this.windowK = windowK;
            this.header = new Instances(header, 0);
            this.classifiers = classifiers;
        }
    }

    public static class TrainResult {
        public final int trainSize;
        public final int testSize;
        public final double trainMse;
        public final double testMse;

        public TrainResult(int trainSize, int testSize, double trainMse, double testMse) {
            this.trainSize = trainSize;
            this.testSize = testSize;
            this.trainMse = trainMse;
            this.testMse = testMse;
        }
    }
}
