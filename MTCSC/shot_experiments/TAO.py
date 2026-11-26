from os import path

import numpy as np
import time

from models.SHoTClean_C import SHoTClean_C
from tools.utils import Assist

input_file_name = "TAO/tao_test.csv"

def error_rate_test(together: bool = False, input_file: str=input_file_name, s_max=2.8807, s_min=-2.8807):
    assist = Assist()

    xline_len = 10
    method_num = 1
    total_drate = np.zeros(xline_len)
    total_rms = np.zeros((xline_len, method_num))
    total_cost = np.zeros((xline_len, method_num))
    total_node_changed = np.zeros((xline_len, method_num))
    total_time = np.zeros((xline_len, method_num))
    total_precision = np.zeros((xline_len, method_num))
    total_recall = np.zeros((xline_len, method_num))
    total_f1 = np.zeros((xline_len, method_num))
    total_acc  = np.zeros(shape=(xline_len, method_num))
    size = 1


    for i in range(xline_len):
        drate = round(0.05 + 0.025 * i, 3)
        # drate = 0.80
        total_drate[i] = drate

        exp_time = 10 
        for j in range(exp_time):
            seed = j + 1

            # SHoTClean C
            dirty_series = assist.read_data_tao(input_file, ",", line_num=5000)
            if together:
                dirty_series = assist.add_uniform_noise(dirty_series, drate, seed)
            else:
                dirty_series = assist.add_uniform_noise_seperate(dirty_series, drate, seed)
            SHoTClean_C_Soft = SHoTClean_C(dirty_series, s_max, s_min, 10, is_soft=True)
            start_time = time.perf_counter()
            result_series_SHoTClean_C_Soft = SHoTClean_C_Soft.mainScreen()
            end_time = time.perf_counter()
            print(drate, j, end_time-start_time)
            rms_SHoTClean_C_Soft = assist.calc_rms(result_series_SHoTClean_C_Soft)
            cost_SHoTClean_C_Soft = assist.calc_cost(result_series_SHoTClean_C_Soft)
            num_SHoTClean_C_Soft = assist.calc_num(result_series_SHoTClean_C_Soft)
            acc_SHoTClean_C_Soft = assist.calc_acc(result_series_SHoTClean_C_Soft)
            
            total_rms[i][0] += rms_SHoTClean_C_Soft
            total_cost[i][0] += cost_SHoTClean_C_Soft
            total_node_changed[i][0] += num_SHoTClean_C_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_C_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_C_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_C_Soft)
            total_acc[i][0]  += acc_SHoTClean_C_Soft
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    name = ["Methods" , "SHoTClean-C"]
    if together:
        dir = f"./results/MultiDimension/TAO/errorRate/together"
    else:
        dir = f"./results/MultiDimension/TAO/errorRate/separate"
    write_file_name = path.join(dir, "RMS.csv")
    assist.write_csv(write_file_name, name, total_drate, total_rms)
    write_file_name = path.join(dir, "COST.csv")
    assist.write_csv(write_file_name, name, total_drate, total_cost)
    write_file_name = path.join(dir, "NUM.csv")
    assist.write_csv(write_file_name, name, total_drate, total_node_changed)
    write_file_name = path.join(dir, "TIME.csv")
    assist.write_csv(write_file_name, name, total_drate, total_time)
    write_file_name = path.join(dir, "PRECISION.csv")
    assist.write_csv(write_file_name, name, total_drate, total_precision)
    write_file_name = path.join(dir, "RECALL.csv")
    assist.write_csv(write_file_name, name, total_drate, total_recall)
    write_file_name = path.join(dir, "F1.csv")
    assist.write_csv(write_file_name, name, total_drate, total_f1)
    write_file_name = path.join(dir, "ACC.csv")
    assist.write_csv(write_file_name, name, total_drate, total_acc)

def error_rate_seperate():
    return error_rate_test(together=False)
def error_rate_together():
    return error_rate_test(together=True)

def data_size_test(together: bool = False, input_file: str=input_file_name, s_max=2.8801, s_min=-2.8807):
    assist = Assist()
    
    method_num = 1
    xline_len = 10
    drate = 0.05
    total_sizes = np.zeros(xline_len)
    total_rms = np.zeros((xline_len, method_num))
    total_cost = np.zeros((xline_len, method_num))
    total_node_changed = np.zeros((xline_len, method_num))
    total_time = np.zeros((xline_len, method_num))
    total_precision = np.zeros((xline_len, method_num))
    total_recall = np.zeros((xline_len, method_num))
    total_f1 = np.zeros((xline_len, method_num))
    total_acc  = np.zeros((xline_len, method_num))

    for i in range(xline_len):
        data_size = 5000 * (i+1)
        total_sizes[i] = data_size

        exp_time = 10 
        for j in range(exp_time):
            seed = j + 1

            # SHoTClean C
            dirty_series = assist.read_data_tao(input_file, ",", line_num=data_size)
            if together:
                dirty_series = assist.add_uniform_noise(dirty_series, drate, seed)
            else:
                dirty_series = assist.add_uniform_noise_seperate(dirty_series, drate, seed)
            SHoTClean_C_Soft = SHoTClean_C(dirty_series, s_max, s_min, 10, is_soft=True)
            start_time = time.perf_counter()
            result_series_SHoTClean_C_Soft = SHoTClean_C_Soft.mainScreen()
            end_time = time.perf_counter()
            print(data_size, j, end_time-start_time)
            rms_SHoTClean_C_Soft = assist.calc_rms(result_series_SHoTClean_C_Soft)
            cost_SHoTClean_C_Soft = assist.calc_cost(result_series_SHoTClean_C_Soft)
            num_SHoTClean_C_Soft = assist.calc_num(result_series_SHoTClean_C_Soft)
            acc_SHoTClean_C_Soft = assist.calc_acc(result_series_SHoTClean_C_Soft)
            
            total_rms[i][0] += rms_SHoTClean_C_Soft
            total_cost[i][0] += cost_SHoTClean_C_Soft
            total_node_changed[i][0] += num_SHoTClean_C_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_C_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_C_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_C_Soft)
            total_acc[i][0]  += acc_SHoTClean_C_Soft
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    name = ["Methods" , "SHoTClean-C"]
    if together:
        dir = f"./results/MultiDimension/TAO/dataSize/together"
    else:
        dir = f"./results/MultiDimension/TAO/dataSize/separate"
    write_file_name = path.join(dir, "RMS.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_rms)
    write_file_name = path.join(dir, "COST.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_cost)
    write_file_name = path.join(dir, "NUM.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_node_changed)
    write_file_name = path.join(dir, "TIME.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_time)
    write_file_name = path.join(dir, "PRECISION.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_precision)
    write_file_name = path.join(dir, "RECALL.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_recall)
    write_file_name = path.join(dir, "F1.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_f1)
    write_file_name = path.join(dir, "ACC.csv")
    assist.write_csv(write_file_name, name, total_sizes, total_acc)

def data_size_seperate():
    return data_size_test(together=False)
def data_size_together():
    return data_size_test(together=True)

if __name__ == "__main__":
    error_rate_seperate()
    error_rate_together()
    data_size_seperate()
    data_size_together()
    
