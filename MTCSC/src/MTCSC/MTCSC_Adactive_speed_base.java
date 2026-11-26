package MTCSC;

import MTCSC.entity.*;
import MTCSC.util.MathUtil;
import java.util.ArrayList;
import java.util.Collections;

public class MTCSC_Adactive_speed_base {
    private int SWSize = 200;
    private int bucket = 5;
    private double Lambda = 2;
    private ArrayList<Double> speed_w1, speed_wnow;

    public MTCSC_Adactive_speed_base() {
        this.reset_as_base();
    }

    public void reset_as_base() {
        this.speed_w1 = new ArrayList<Double>();
        this.speed_wnow = new ArrayList<Double>();
    }

    public double getSMAX() {
        return 0.0;
    }

    public void setLambda(double lambda) {
        this.Lambda = lambda;
    }

    public void setSWSize(int swsize) {
        this.SWSize = swsize;
    }

    public void setBucket(int b) {
        this.bucket = b;
    }

    public boolean addSpeed(TimePoint2 p1, TimePoint2 p2) {
        double s = TimePoint2.speed_org(p1, p2);
        return this.addSpeed(s);
    }

    public boolean addSpeed(TimePointN p1, TimePointN p2) {
        double s = TimePointN.speed_org(p1, p2);
        return this.addSpeed(s);
    }

    public boolean addSpeed(double s) {
        if (this.swfull()) {
            double last_s = this.speed_wnow.remove(0);
            this.speed_w1.remove(0);
            this.speed_w1.add(last_s);
            this.speed_wnow.add(s);
        } else if (this.speed_w1.size() == this.SWSize) {
            this.speed_wnow.add(s);
        } else {
            this.speed_w1.add(s);
        }
        return this.swfull();
    }

    public boolean swfull() {
        return this.speed_wnow.size() == this.SWSize && this.speed_w1.size() == this.SWSize;
    }

    public ArrayList<Integer> calcPossibilityRange(ArrayList<Double> w) {
        ArrayList<Integer> Bucket = new ArrayList<Integer>(this.bucket + 1);
        for (int i = 0; i < this.bucket + 1; i++) {
            Bucket.add(0);
        }
        double range = this.getSMAX() / this.bucket;
        for (Double i : w) {
            int index = (int) (i / range);
            if (index > this.bucket) {
                index = this.bucket;
            }
            Bucket.set(index, Bucket.get(index) + 1);
        }
        return Bucket;
    }

    public static double calcJ(double alpha, double s, double spre, double rho) {
        double speed_constraint = (s + spre) == 0.0 ? 0.0 : Math.abs((s - spre) / (s + spre));
        return 1 - alpha + rho * speed_constraint;
    }

    public double calcSMAX() {
        if (!this.swfull()) {
            return this.getSMAX();
        }
        ArrayList<Integer> pre = calcPossibilityRange(this.speed_w1), now = calcPossibilityRange(this.speed_wnow);

        double dv = MathUtil.JSDivergence(pre, now);
        double rho = Math.pow(this.Lambda, 1 - 2 * dv);
        double linp = 1.0 / this.SWSize;
        double alpha = 0.0;
        double vnext = 0.0;
        double min_j = -1.0;

        ArrayList<Double> speednow = new ArrayList<Double>(this.speed_wnow);
        Collections.sort(speednow);
        double spre = this.getSMAX();

        for (Double s : speednow) {
            alpha += linp;
            double new_j = MTCSC_Adactive_speed_base.calcJ(alpha, s, spre, rho);
            if (min_j < 0 || min_j >= 0 && new_j <= min_j) {
                vnext = s;
                min_j = new_j;
            }
        }
        return vnext;
    }
}
