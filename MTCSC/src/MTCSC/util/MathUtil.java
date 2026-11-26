package MTCSC.util;

import java.util.ArrayList;

public class MathUtil {
    public static double KLDivergence(ArrayList<Integer> pDistribution, ArrayList<Integer> qDistribution) {
        if (pDistribution == null || qDistribution == null) {
            throw new IllegalArgumentException("Distributions must not be null");
        }
        if (pDistribution.size() != qDistribution.size()) {
            throw new IllegalArgumentException("Distributions must have the same size");
        }

        int pTotal = 0;
        int qTotal = 0;
        for (int i = 0; i < pDistribution.size(); i++) {
            int pCount = pDistribution.get(i);
            int qCount = qDistribution.get(i);
            if (pCount < 0 || qCount < 0) {
                throw new IllegalArgumentException("Distribution counts must be non-negative");
            }
            pTotal += pCount;
            qTotal += qCount;
        }
        if (pTotal == 0 || qTotal == 0) {
            throw new IllegalArgumentException("Distribution totals must be positive");
        }

        double klDiv = 0.0;
        for (int i = 0; i < pDistribution.size(); i++) {
            double pVal = (double) pDistribution.get(i) / (double) pTotal;
            double qVal = (double) qDistribution.get(i) / (double) qTotal;
            if (pVal > 0) {
                if (qVal == 0) {
                    return Double.POSITIVE_INFINITY;
                }
                klDiv += pVal * Math.log(pVal / qVal);
            }
        }
        return klDiv;
    }

    public static double JSDivergence(ArrayList<Integer> pDistribution, ArrayList<Integer> qDistribution) {
        if (pDistribution == null || qDistribution == null) {
            throw new IllegalArgumentException("Distributions must not be null");
        }
        if (pDistribution.size() != qDistribution.size()) {
            throw new IllegalArgumentException("Distributions must have the same size");
        }

        int pTotal = 0;
        int qTotal = 0;
        for (int i = 0; i < pDistribution.size(); i++) {
            int pCount = pDistribution.get(i);
            int qCount = qDistribution.get(i);
            if (pCount < 0 || qCount < 0) {
                throw new IllegalArgumentException("Distribution counts must be non-negative");
            }
            pTotal += pCount;
            qTotal += qCount;
        }
        if (pTotal == 0 || qTotal == 0) {
            throw new IllegalArgumentException("Distribution totals must be positive");
        }

        double jsDiv = 0.0;
        for (int i = 0; i < pDistribution.size(); i++) {
            double pVal = (double) pDistribution.get(i) / (double) pTotal;
            double qVal = (double) qDistribution.get(i) / (double) qTotal;
            double mVal = (pVal + qVal) / 2.0;
            if (pVal > 0) {
                jsDiv += 0.5 * pVal * Math.log(pVal / mVal);
            }
            if (qVal > 0) {
                jsDiv += 0.5 * qVal * Math.log(qVal / mVal);
            }
        }
        return jsDiv;
    }
}
