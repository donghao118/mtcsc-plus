package MTCSC.entity;

import java.util.ArrayList;

public class TimeSeriesN {
	private ArrayList<TimePointN> Timeseries;

	public TimeSeriesN(ArrayList<TimePointN> timeseries) {
		setTimeseries(timeseries);
	}

	public TimeSeriesN() {
		setTimeseries(new ArrayList<TimePointN>());
	}

	public static TimeSeriesN merge(ArrayList<TimeSeries> seriesList) {
		if (seriesList == null || seriesList.isEmpty()) {
			throw new IllegalArgumentException("seriesList cannot be null");
		}

		int n = seriesList.size();
		ArrayList<ArrayList<TimePoint>> columns = new ArrayList<>();
		int length = -1;

		for (int d = 0; d < n; d++) {
			TimeSeries series = seriesList.get(d);

			if (series == null || series.getTimeseries() == null) {
				throw new IllegalArgumentException(
						d + " dimension must not be null");
			}

			ArrayList<TimePoint> points = series.getTimeseries();

			if (length == -1) {
				length = points.size();
			} else if (points.size() != length) {
				throw new IllegalArgumentException(
						"Length of each dimension of Timeseries must be the same");
			}

			columns.add(points);
		}

		TimeSeriesN merged = new TimeSeriesN();

		for (int i = 0; i < length; i++) {
			TimePoint first = columns.get(0).get(i);

			if (first == null) {
				throw new IllegalArgumentException("TimePoint cannot be null");
			}

			long timestamp = first.getTimestamp();

			ArrayList<Double> values = new ArrayList<>();
			ArrayList<Double> truths = new ArrayList<>();
			ArrayList<Double> modifies = new ArrayList<>();

			for (int d = 0; d < n; d++) {
				TimePoint point = columns.get(d).get(i);

				if (point == null || point.getTimestamp() != timestamp) {
					throw new IllegalArgumentException(
							"timestamp of  " + i + "th dimension must be the same");
				}

				values.add(point.getValue());
				truths.add(point.getTruth());
				modifies.add(point.getModify());
			}

			TimePointN pointN = new TimePointN(
					n, timestamp, values, modifies, truths);

			merged.addPoint(pointN);
		}

		return merged;
	}

	public ArrayList<TimePointN> getTimeseries() {
		return this.Timeseries;
	}

	public void setTimeseries(ArrayList<TimePointN> timeseries) {
		this.Timeseries = timeseries;
	}

	public void addPoint(TimePointN tp) {
		this.Timeseries.add(tp);
	}

	public int getLength() {
		return this.Timeseries.size();
	}

	public void removePoint(int index) {
		this.Timeseries.remove(index);
	}

}
