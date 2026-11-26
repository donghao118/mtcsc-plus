from pathlib import Path
import time

import numpy as np
from tools.utils import Assist
from models.SHoTClean_C import SHoTClean_C


INPUT_FILE_NAME = "example/example1.data"
OUTPUT_DIRECTORY = Path(__file__).resolve().parents[1] / "result" / "example"

S_MAX = 2.2
S_MIN = -2.2
WINDOW_SIZE = 10


def save_example_result(time_series, filename):
    OUTPUT_DIRECTORY.mkdir(parents=True, exist_ok=True)
    output_file = OUTPUT_DIRECTORY / filename

    with output_file.open("w", encoding="utf-8", newline="") as file:
        file.write("timestamp,ox,oy,tx,ty\n")
        for point in time_series.get_timeseries():
            value = np.asarray(point.get_value(), dtype=float)
            truth = np.asarray(point.get_truth(), dtype=float)
            file.write(
                f"{int(point.get_timestamp())},"
                f"{value[0]},{value[1]},"
                f"{truth[0]},{truth[1]}\n"
            )
    return output_file


def run_baseline(dirty_series):
    try:
        baseline = SHoTClean_C(
            dirty_series, S_MAX, S_MIN, WINDOW_SIZE, is_soft=True
        )
        return "SHoTClean-C", baseline.mainScreen()
    except (ImportError, ModuleNotFoundError, ValueError) as exc:
        raise RuntimeError(f"SHoTClean-C execution failed: {exc}") from exc


def print_report(method_name, dirty_rms, repair_rms, cost, elapsed_ms, num, result_series):
    print(f"{method_name}:")
    print(f"    Dirty RMS error is {dirty_rms}")
    print(f"    Repair RMS error is {repair_rms}")
    print(f"    Cost is {cost}")
    print(f"    Time is {elapsed_ms}")
    print(f"    The number of modified points is {num}")

    for point in result_series.get_timeseries():
        orgval = np.asarray(point.get_noise(), dtype=float)
        modify = np.asarray(point.get_value(), dtype=float)
        truth = np.asarray(point.get_truth(), dtype=float)
        print(
            f"{int(point.get_timestamp())}, "
            f"x_orgval={orgval[0]} ,x_modify={modify[0]} , x_truth={truth[0]} , "
            f"y_orgval={orgval[1]} ,y_modify={modify[1]} , y_truth={truth[1]}"
        )


def main():
    assist = Assist()

    dirty_series = assist.read_data(INPUT_FILE_NAME, ",", size=1.0)
    dirty_rms = assist.calc_rms(dirty_series)

    start_time = time.perf_counter()
    method_name, result_series = run_baseline(dirty_series)
    end_time = time.perf_counter()

    repair_rms = assist.calc_rms(time_series=result_series)
    cost = assist.calc_cost(result_series)
    num = assist.calc_num(result_series)
    elapsed_ms = (end_time - start_time) * 1000

    output_file = save_example_result(result_series, "SHoTClean-C.csv")
    print_report(method_name, dirty_rms, repair_rms, cost, elapsed_ms, num, result_series)
    print(f"Saved result to {output_file}")


if __name__ == "__main__":
    main()
