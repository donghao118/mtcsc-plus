package test;

import java.io.BufferedReader;
import java.io.FileReader;
import java.util.ArrayList;
import java.util.Collections;
import java.util.List;

import MTCSC.LinearModel;

public class WekaTaoTrainUni {
    private static final String DATA_PATH = "data/TAO/tao_train.csv";
    private static final String MODEL_DIR = "models/";
    private static final double TRAIN_RATIO = 0.8;
    private static final int WINDOW_K = 20;
    private static final int INPUT_DIM = 1;
    private static final int DIM_COUNT = 3;

    public static void main(String[] args) throws Exception {
        List<DataRow> rows = readDataRows(DATA_PATH);
        List<ExperimentResult> results = new ArrayList<>();

        System.out.println("Dataset = " + DATA_PATH);
        for (int dim = 0; dim < DIM_COUNT; dim++) {
            List<double[]> sequence = buildSequence(rows, dim);
            int dimNumber = dim + 1;
            results.add(runModelExperiment(
                    LinearModel.MODEL_RANDOM_FOREST,
                    "random_forest_tao_dim" + dimNumber + ".model",
                    dimNumber,
                    sequence));
            results.add(runModelExperiment(
                    LinearModel.MODEL_TWO_LAYER_PERCEPTRON,
                    "two_layer_perceptron_tao_dim" + dimNumber + ".model",
                    dimNumber,
                    sequence));
            results.add(runModelExperiment(
                    LinearModel.MODEL_XGBOOST,
                    "xgboost_tao_dim" + dimNumber + ".model",
                    dimNumber,
                    sequence));
        }

        printResultTable(results);
        printSamplePredictions(results, rows);
    }

    private static ExperimentResult runModelExperiment(
            String modelName, String modelFileName, int dimNumber, List<double[]> sequence) throws Exception {
        LinearModel model = new LinearModel(INPUT_DIM, modelName);
        LinearModel.TrainResult result = model.train(sequence, WINDOW_K, TRAIN_RATIO);

        String modelPath = MODEL_DIR + modelFileName;
        model.save(modelPath);
        LinearModel loadedModel = LinearModel.load(modelPath);

        return new ExperimentResult(loadedModel, result, modelPath, dimNumber);
    }

    private static void printResultTable(List<ExperimentResult> results) {
        System.out.printf("%-22s %5s %8s %10s %10s %14s %14s%n",
                "Model", "Dim", "WindowK", "TrainSize", "TestSize", "TrainMSE", "TestMSE");
        for (ExperimentResult experiment : results) {
            System.out.printf("%-22s %5d %8d %10d %10d %14.6f %14.6f %n",
                    experiment.model.getModelName(),
                    experiment.dimNumber,
                    experiment.model.getWindowK(),
                    experiment.trainResult.trainSize,
                    experiment.trainResult.testSize,
                    experiment.trainResult.trainMse,
                    experiment.trainResult.testMse);
        }
    }

    private static void printSamplePredictions(List<ExperimentResult> results, List<DataRow> rows) throws Exception {
        if (results.isEmpty()) {
            return;
        }

        int firstTestIndex = WINDOW_K + results.get(0).trainResult.trainSize;
        System.out.println();
        System.out.println("Sample predictions:");
        System.out.printf("%10s %5s %12s", "Timestamp", "Dim", "Truth");
        for (ExperimentResult experiment : results) {
            System.out.printf(" %22s", experiment.model.getModelName() + "_d" + experiment.dimNumber);
        }
        System.out.println();

        for (int i = firstTestIndex; i < Math.min(firstTestIndex + 10, rows.size()); i++) {
            System.out.printf("%10d", rows.get(i).timestamp);
            for (int dim = 0; dim < DIM_COUNT; dim++) {
                ArrayList<double[]> history = new ArrayList<>(
                        buildSequence(rows.subList(i - WINDOW_K, i), dim));
                System.out.printf("%5d %12s", dim + 1, formatValue(rows.get(i).truth[dim]));
                for (ExperimentResult experiment : results) {
                    if (experiment.dimNumber == dim + 1) {
                        double[] pred = experiment.model.predict(history);
                        System.out.printf(" %22s", formatValue(pred[0]));
                    }
                }
                System.out.println();
                if (dim + 1 < DIM_COUNT) {
                    System.out.printf("%10s", "");
                }
            }
        }
    }

    private static String formatValue(double value) {
        return String.format("%.4f", value);
    }

    private static List<double[]> buildSequence(List<DataRow> rows, int dim) {
        List<double[]> sequence = new ArrayList<>();
        for (DataRow row : rows) {
            sequence.add(new double[] {row.truth[dim]});
        }
        return sequence;
    }

    private static List<DataRow> readDataRows(String dataPath) throws Exception {
        List<DataRow> rows = new ArrayList<>();
        try (BufferedReader br = new BufferedReader(new FileReader(dataPath))) {
            String line;
            while ((line = br.readLine()) != null) {
                String[] vals = line.split(",");
                if (vals.length < 5) {
                    throw new IllegalArgumentException("Bad TAO row: " + line);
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
        private final int dimNumber;

        private ExperimentResult(LinearModel model, LinearModel.TrainResult trainResult, String modelPath, int dimNumber) {
            this.model = model;
            this.trainResult = trainResult;
            this.modelPath = modelPath;
            this.dimNumber = dimNumber;
        }
    }
}
