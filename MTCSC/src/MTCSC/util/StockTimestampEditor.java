package MTCSC.util;

import java.io.BufferedReader;
import java.io.FileReader;
import java.io.FileWriter;
import java.io.IOException;
import java.io.PrintWriter;
import java.util.Locale;
import java.util.Random;

/**
 * Add an arrival timestamp column by shifting each creation timestamp forward
 * by a non-negative random offset.
 *
 * Supported distributions:
 * gaussian mean stddev [seed]
 * uniform min max [seed]
 * poisson lambda [seed]
 */
public class StockTimestampEditor {

    private enum DistributionType {
        GAUSSIAN,
        UNIFORM,
        POISSON
    }

    public static void main(String[] args) {
        if (args.length < 5) {
            printUsage();
            return;
        }

        String inputFile = args[0];
        String outputFile = args[1];
        DistributionType type = parseDistribution(args[2]);
        Random random = buildRandom(args, type);

        switch (type) {
            case GAUSSIAN:
                double mean = Double.parseDouble(args[3]);
                double stddev = Double.parseDouble(args[4]);
                if (stddev < 0) {
                    throw new IllegalArgumentException("stddev must be non-negative");
                }
                rewriteWithGaussianShift(inputFile, outputFile, mean, stddev, random);
                break;
            case UNIFORM:
                long min = Long.parseLong(args[3]);
                long max = Long.parseLong(args[4]);
                if (min < 0 || max < 0 || min > max) {
                    throw new IllegalArgumentException("uniform requires 0 <= min <= max");
                }
                rewriteWithUniformShift(inputFile, outputFile, min, max, random);
                break;
            case POISSON:
                double lambda = Double.parseDouble(args[3]);
                if (lambda < 0) {
                    throw new IllegalArgumentException("lambda must be non-negative");
                }
                rewriteWithPoissonShift(inputFile, outputFile, lambda, random);
                break;
            default:
                throw new IllegalStateException("unsupported distribution");
        }
    }

    private static Random buildRandom(String[] args, DistributionType type) {
        int seedIndex = type == DistributionType.POISSON ? 4 : 5;
        if (args.length > seedIndex) {
            long seed = Long.parseLong(args[seedIndex]);
            return new Random(seed);
        }
        return new Random();
    }

    private static DistributionType parseDistribution(String arg) {
        String normalized = arg.toLowerCase(Locale.ROOT);
        if ("gaussian".equals(normalized)) {
            return DistributionType.GAUSSIAN;
        }
        if ("uniform".equals(normalized)) {
            return DistributionType.UNIFORM;
        }
        if ("poisson".equals(normalized)) {
            return DistributionType.POISSON;
        }
        throw new IllegalArgumentException("unsupported distribution: " + arg);
    }

    public static void rewriteWithGaussianShift(String inputFile, String outputFile,
            double mean, double stddev, Random random) {
        rewriteTimestamps(inputFile, outputFile, new ShiftGenerator() {
            @Override
            public long nextShift() {
                long shift = Math.round(mean + random.nextGaussian() * stddev);
                return Math.max(0L, shift);
            }
        });
    }

    public static void rewriteWithUniformShift(String inputFile, String outputFile,
            long min, long max, Random random) {
        rewriteTimestamps(inputFile, outputFile, new ShiftGenerator() {
            @Override
            public long nextShift() {
                if (min == max) {
                    return min;
                }
                long range = max - min + 1;
                long value = (long) Math.floor(random.nextDouble() * range);
                return min + value;
            }
        });
    }

    public static void rewriteWithPoissonShift(String inputFile, String outputFile,
            double lambda, Random random) {
        rewriteTimestamps(inputFile, outputFile, new ShiftGenerator() {
            @Override
            public long nextShift() {
                return samplePoisson(lambda, random);
            }
        });
    }

    private static void rewriteTimestamps(String inputFile, String outputFile,
            ShiftGenerator shiftGenerator) {
        try (BufferedReader br = new BufferedReader(new FileReader(inputFile));
                PrintWriter pw = new PrintWriter(new FileWriter(outputFile))) {

            String line;
            while ((line = br.readLine()) != null) {
                if (line.trim().isEmpty()) {
                    continue;
                }

                String[] vals = line.split(",", -1);
                if (vals.length < 2) {
                    throw new IllegalArgumentException(
                            "invalid line, expected at least 2 columns: " + line);
                }

                long creationTimestamp = Long.parseLong(vals[0]);
                long arrivalTimestamp = creationTimestamp + shiftGenerator.nextShift();

                StringBuilder sb = new StringBuilder();
                sb.append(creationTimestamp).append(',').append(arrivalTimestamp);
                for (int i = 1; i < vals.length; i++) {
                    sb.append(',').append(vals[i]);
                }
                pw.println(sb.toString());
            }
        } catch (IOException e) {
            throw new RuntimeException("failed to rewrite timestamps", e);
        }
    }

    private static long samplePoisson(double lambda, Random random) {
        if (lambda == 0) {
            return 0L;
        }
        double limit = Math.exp(-lambda);
        int k = 0;
        double product = 1.0;
        do {
            k++;
            product *= random.nextDouble();
        } while (product > limit);
        return k - 1L;
    }

    private interface ShiftGenerator {
        long nextShift();
    }

    private static void printUsage() {
        System.out.println("Usage:");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor <inputFile> <outputFile> gaussian <mean> <stddev> [seed]");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor <inputFile> <outputFile> uniform <min> <max> [seed]");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor <inputFile> <outputFile> poisson <lambda> [seed]");
        System.out.println("Examples:");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor data/STOCK/stock12k.data data/STOCK/stock12k_gaussian.data gaussian 5 2 42");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor data/STOCK/stock12k.data data/STOCK/stock12k_uniform.data uniform 0 10 42");
        System.out.println(
                "  java MTCSC.util.StockTimestampEditor data/STOCK/stock12k.data data/STOCK/stock12k_poisson.data poisson 3.0 42");
    }
}
