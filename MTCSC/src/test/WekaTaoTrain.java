package test;

import java.io.BufferedReader;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import MTCSC.LinearModel;
/**
 * 
Model                   WindowK  TrainSize   TestSize       TrainMSE        TestMSE
RandomForest                 20      19984       4996       0.512431       0.330837 
TwoLayerPerceptron           20      19984       4996       0.456682       0.393479 
XGBoost                      20      19984       4996       0.701798       0.585468 
 */



public class WekaTaoTrain {
    private static final String DATA_PATH = "data/TAO/tao_train.csv";
    private static final String MODEL_DIR = "models/";
    private static final double TRAIN_RATIO = 0.8;
    private static final int WINDOW_K = 20;
    private static final int INPUT_DIM = 3;

    public static void main(String[] args) throws Exception {
        List<DataRow> rows = readDataRows(DATA_PATH);
        List<double[]> sequence = buildSequence(rows);
        List<ExperimentResult> results = new ArrayList<>();

        System.out.println("Dataset = " + DATA_PATH);
        results.add(runModelExperiment(LinearModel.MODEL_RANDOM_FOREST, "random_forest_tao.model", sequence));
        results.add(runModelExperiment(
                LinearModel.MODEL_TWO_LAYER_PERCEPTRON, "two_layer_perceptron_tao.model", sequence));
        results.add(runModelExperiment(LinearModel.MODEL_XGBOOST, "xgboost_tao.model", sequence));

        printResultTable(results);
        printSamplePredictions(results, rows, sequence);
    }

    private static ExperimentResult runModelExperiment(
            String modelName, String modelFileName, List<double[]> sequence) throws Exception {
        LinearModel model = new LinearModel(INPUT_DIM, modelName);
        LinearModel.TrainResult result = model.train(sequence, WINDOW_K, TRAIN_RATIO);

        String modelPath = MODEL_DIR + modelFileName;
        model.save(modelPath);
        LinearModel loadedModel = LinearModel.load(modelPath);

        return new ExperimentResult(loadedModel, result, modelPath);
    }

    private static void printResultTable(List<ExperimentResult> results) {
        System.out.printf("%-22s %8s %10s %10s %14s %14s%n",
                "Model", "WindowK", "TrainSize", "TestSize", "TrainMSE", "TestMSE");
        for (ExperimentResult experiment : results) {
            System.out.printf("%-22s %8d %10d %10d %14.6f %14.6f %n",
                    experiment.model.getModelName(),
                    experiment.model.getWindowK(),
                    experiment.trainResult.trainSize,
                    experiment.trainResult.testSize,
                    experiment.trainResult.trainMse,
                    experiment.trainResult.testMse);
        }
    }

    private static void printSamplePredictions(
            List<ExperimentResult> results, List<DataRow> rows, List<double[]> sequence) throws Exception {
        if (results.isEmpty()) {
            return;
        }

        int firstTestIndex = WINDOW_K + results.get(0).trainResult.trainSize;
        System.out.println();
        System.out.println("Sample predictions:");
        System.out.printf("%10s %26s", "Timestamp", "Truth(x,y,z)");
        for (ExperimentResult experiment : results) {
            System.out.printf(" %22s", experiment.model.getModelName());
        }
        System.out.println();

        for (int i = firstTestIndex; i < Math.min(firstTestIndex + 10, rows.size()); i++) {
            ArrayList<double[]> history = new ArrayList<>(sequence.subList(i - WINDOW_K, i));
            System.out.printf("%10d %18s", rows.get(i).timestamp, formatVector(sequence.get(i)));
            for (ExperimentResult experiment : results) {
                double[] pred = experiment.model.predict(history);
                System.out.printf(" %22s", formatVector(pred));
            }
            System.out.println();
        }
    }

    private static String formatVector(double[] values) {
        return String.format("(%.4f,%.4f,%.4f)", values[0], values[1], values[2]);
    }

    private static List<double[]> buildSequence(List<DataRow> rows) {
        List<double[]> sequence = new ArrayList<>();
        for (DataRow row : rows) {
            sequence.add(row.truth);
        }
        return sequence;
    }

    private static List<DataRow> readDataRows(String dataPath) throws Exception {
        List<DataRow> rows = new ArrayList<>();
        try (BufferedReader br = new BufferedReader(new FileReader(dataPath))) {
            String line;
            while ((line = br.readLine()) != null) {
                String[] vals = line.split(",");
                if (vals.length < 7) {
                    throw new IllegalArgumentException("Bad dynamic speed row: " + line);
                }
                long timestamp = Long.parseLong(vals[0].trim());
                double truthX = Double.parseDouble(vals[1].trim()) * 10.0;
                double truthY = Double.parseDouble(vals[2].trim());
                double truthZ = Double.parseDouble(vals[3].trim()) * 40.0;
                rows.add(new DataRow(timestamp, new double[] {truthX, truthY, truthZ}));
            }
        }
        Collections.sort(rows, (a, b) -> Long.compare(a.timestamp, b.timestamp));
        if (rows.size() <= WINDOW_K) {
            throw new IllegalArgumentException("Need more than " + WINDOW_K + " rows: " + dataPath);
        }
        return rows;
    }

    private static class DataRow {
        private final long timestamp;
        private final double[] truth;

        private DataRow(long timestamp, double[] truth) {
            this.timestamp = timestamp;
            this.truth = truth;
        }
    }

    private static class ExperimentResult {
        private final LinearModel model;
        private final LinearModel.TrainResult trainResult;
        private final String modelPath;

        private ExperimentResult(LinearModel model, LinearModel.TrainResult trainResult, String modelPath) {
            this.model = model;
            this.trainResult = trainResult;
            this.modelPath = modelPath;
        }
    }
}
