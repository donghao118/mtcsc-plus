package MTCSC.entity;

import java.util.ArrayList;

public class TimePointN {
	private int Size;
	private long timestamp;
	private ArrayList<Double> Orgval; // the original one
	private ArrayList<Double> Modify;
	private ArrayList<Double> Truth;
	private boolean label = false;

	public static double distance(TimePointN p1, TimePointN p2) {
		if (p1.Modify.size() != p2.Modify.size()) {
			throw new IllegalArgumentException("维度不一致");
		}

		double sum = 0.0;
		for (int i = 0; i < p1.Modify.size(); i++) {
			double diff = p1.Modify.get(i) - p2.Modify.get(i);
			sum += diff * diff;
		}

		return Math.sqrt(sum);
	}

	public static double speed(TimePointN p1, TimePointN p2) {
		return TimePointN.distance(p1, p2) / Math.abs(p1.getTimestamp() - p2.getTimestamp());
	}

	public static double distance_org(TimePointN p1, TimePointN p2) {
		if (p1.Orgval.size() != p2.Orgval.size()) {
			throw new IllegalArgumentException("维度不一致");
		}

		double sum = 0.0;
		for (int i = 0; i < p1.Orgval.size(); i++) {
			double diff = p1.Orgval.get(i) - p2.Orgval.get(i);
			sum += diff * diff;
		}

		return Math.sqrt(sum);
	}

	public static double speed_org(TimePointN p1, TimePointN p2) {
		return TimePointN.distance_org(p1, p2) / Math.abs(p1.getTimestamp() - p2.getTimestamp());
	}

	public TimePointN(int n, long timestamp, ArrayList<Double> orgval, ArrayList<Double> truth) {
		this.Size = n;
		setTimestamp(timestamp);
		setOrgval(orgval);
		setTruth(truth);
		setModify(orgval);
	}

	public TimePointN(int n, long timestamp, ArrayList<Double> orgval, ArrayList<Double> modified,
			ArrayList<Double> truth) {
		this.Size = n;
		setTimestamp(timestamp);
		setOrgval(orgval);
		setModify(modified);
		setTruth(truth);
	}

	public void setN(int index, double orgval, double modify, double truth) {
		this.Orgval.set(index, orgval);
		this.Modify.set(index, modify);
		this.Truth.set(index, truth);
	}

	public void setN(int index, double orgval, double modify) {
		this.Orgval.set(index, orgval);
		this.Modify.set(index, modify);
	}

	public void setN(int index, double orgval) {
		this.Orgval.set(index, orgval);
		this.Modify.set(index, orgval);
	}

	public void setTimestamp(long timestamp) {
		this.timestamp = timestamp;
	}

	public long getTimestamp() {
		return timestamp;
	}

	public void setOrgval(ArrayList<Double> orgval) {
		this.Orgval = new ArrayList<Double>(orgval);
	}

	public ArrayList<Double> getOrgval() {
		ArrayList<Double> orgval = this.Orgval;
		return orgval;
	}

	public void setModify(ArrayList<Double> modify) {
		this.Modify = new ArrayList<Double>(modify);
	}

	public ArrayList<Double> getModify() {
		ArrayList<Double> modify = this.Modify;
		return modify;
	}

	public void setTruth(ArrayList<Double> truth) {
		this.Truth = new ArrayList<Double>(truth);
	}

	public ArrayList<Double> getTruth() {
		ArrayList<Double> truth = this.Truth;
		return truth;
	}

	public boolean isLabel() {
		return label;
	}

	public void setLabel(boolean label) {
		this.label = label;
	}

}
