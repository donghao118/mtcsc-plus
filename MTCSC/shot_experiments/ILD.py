from math import exp
from os import path

import numpy as np
import time

from models.SHoTClean_C import SHoTClean_C
from models.SHoTClean_P1 import SHoTClean_P1
from tools.utils import Assist, Assist_Single

input_file_name = "ILD/temhum43k.data"
input_file_name_single = "ILD/tem43k.data"

def univariate_error_rate():
    assist = Assist_Single()
    s_max = 0.050001
    s_min = -0.050001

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
    total_acc = np.zeros((xline_len, method_num))

    for i in range(xline_len):
        drate = round(0.05 + 0.025 * i, 3)
        # drate = 0.80
        total_drate[i] = drate
    
        exp_time = 10 
        for j in range(exp_time):
            seed = j + 1
    
            # SHoTClean P1
            dirty_series = assist.read_data(input_file_name_single, ",", dataSize=5000)
            dirty_series = assist.add_noise_ILD2(dirty_series, drate, seed)
            SHoTClean_P1_Soft = SHoTClean_P1(dirty_series, s_max, s_min, 10, is_soft=True)
            start_time = time.perf_counter()
            result_series_SHoTClean_P1_Soft = SHoTClean_P1_Soft.mainScreen()
            end_time = time.perf_counter()
            print(drate, j, end_time-start_time)
            rms_SHoTClean_P1_Soft = assist.calc_rms(result_series_SHoTClean_P1_Soft)
            cost_SHoTClean_P1_Soft = assist.calc_cost(result_series_SHoTClean_P1_Soft)
            acc_SHoTClean_P1_Soft = assist.calc_num(result_series_SHoTClean_P1_Soft)
                
            total_rms[i][0] += rms_SHoTClean_P1_Soft
            total_cost[i][0] += cost_SHoTClean_P1_Soft
            total_node_changed[i][0] += acc_SHoTClean_P1_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_P1_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_P1_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_P1_Soft)
            total_acc[i][0] += assist.calc_acc(result_series_SHoTClean_P1_Soft)
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    print(total_rms)
    print(total_cost)
    print(total_node_changed)
    print(total_time)
    name = ["Methods" , "SHoTClean-C"]
    dir = f"./results/One/tem/errorRate/"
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

def univariate_data_size():
    assist = Assist_Single()
    s_max = 0.050001
    s_min = -0.050001
    
    xline_len = 9
    method_num = 1
    drate = 0.05
    total_sizes = np.zeros(xline_len)
    total_rms = np.zeros((xline_len, method_num))
    total_cost = np.zeros((xline_len, method_num))
    total_node_changed = np.zeros((xline_len, method_num))
    total_time = np.zeros((xline_len, method_num))
    total_precision = np.zeros((xline_len, method_num))
    total_recall = np.zeros((xline_len, method_num))
    total_f1 = np.zeros((xline_len, method_num))
    total_acc  = np.zeros(shape=(xline_len, method_num))


    for i in range(xline_len):
        data_size = 5000 * (i+1)
        total_sizes[i] = data_size

        exp_time = 10 
        exp_time = 10 
        for j in range(exp_time):
            seed = j + 1
    
            # SHoTClean P1
            dirty_series = assist.read_data(input_file_name_single, ",", dataSize=data_size)
            dirty_series = assist.add_noise_ILD2(dirty_series, drate, seed)
            SHoTClean_P1_Soft = SHoTClean_P1(dirty_series, s_max, s_min, 10, is_soft=True)
            start_time = time.perf_counter()
            result_series_SHoTClean_P1_Soft = SHoTClean_P1_Soft.mainScreen()
            end_time = time.perf_counter()
            print(data_size, j, end_time-start_time)
            rms_SHoTClean_P1_Soft = assist.calc_rms(result_series_SHoTClean_P1_Soft)
            cost_SHoTClean_P1_Soft = assist.calc_cost(result_series_SHoTClean_P1_Soft)
            acc_SHoTClean_P1_Soft = assist.calc_num(result_series_SHoTClean_P1_Soft)
                
            total_rms[i][0] += rms_SHoTClean_P1_Soft
            total_cost[i][0] += cost_SHoTClean_P1_Soft
            total_node_changed[i][0] += acc_SHoTClean_P1_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_P1_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_P1_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_P1_Soft)
            total_acc[i][0] += assist.calc_acc(result_series_SHoTClean_P1_Soft)
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    name = ["Methods" , "SHoTClean-C"]
    dir = f"./results/One/tem/dataSize/"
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

def error_rate_test(together: bool = False):
    assist = Assist()
    s_max = 0.28285
    s_min = -0.28285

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
            dirty_series = assist.read_data(input_file_name, ",", line_num=5000)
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
            acc_SHoTClean_C_Soft = assist.calc_num(result_series_SHoTClean_C_Soft)
            
            total_rms[i][0] += rms_SHoTClean_C_Soft
            total_cost[i][0] += cost_SHoTClean_C_Soft
            total_node_changed[i][0] += acc_SHoTClean_C_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_C_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_C_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_C_Soft)
            total_acc[i][0] += assist.calc_acc(result_series_SHoTClean_C_Soft)
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    print(total_rms)
    print(total_cost)
    print(total_node_changed)
    print(total_time)
    name = ["Methods" , "SHoTClean-C"]
    if together:
        dir = f"./results/Two/TemHum/errorRate/together/"
    else:
        dir = f"./results/Two/TemHum/errorRate/separate/"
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

def data_size_test(together: bool = False):
    assist = Assist()
    s_max = 0.28285
    s_min = -0.28285
    
    method_num = 1
    xline_len = 9
    drate = 0.05
    total_sizes = np.zeros(xline_len)
    total_rms = np.zeros((xline_len, method_num))
    total_cost = np.zeros((xline_len, method_num))
    total_node_changed = np.zeros((xline_len, method_num))
    total_time = np.zeros((xline_len, method_num))
    total_precision = np.zeros((xline_len, method_num))
    total_recall = np.zeros((xline_len, method_num))
    total_f1 = np.zeros((xline_len, method_num))
    total_acc = np.zeros((xline_len, method_num))

    for i in range(xline_len):
        data_size = 5000 * (i+1)
        total_sizes[i] = data_size

        exp_time = 10 
        for j in range(exp_time):
            seed = j + 1

            # SHoTClean C
            dirty_series = assist.read_data(input_file_name, ",", line_num=data_size)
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
            acc_SHoTClean_C_Soft = assist.calc_num(result_series_SHoTClean_C_Soft)
            
            total_rms[i][0] += rms_SHoTClean_C_Soft
            total_cost[i][0] += cost_SHoTClean_C_Soft
            total_node_changed[i][0] += acc_SHoTClean_C_Soft
            total_time[i][0] += (end_time - start_time) * 1000
            total_precision[i][0] += assist.calc_precision(result_series_SHoTClean_C_Soft)
            total_recall[i][0] += assist.calc_recall(result_series_SHoTClean_C_Soft)
            total_f1[i][0] += assist.calc_f1(result_series_SHoTClean_C_Soft)
            total_acc[i][0] += assist.calc_acc(result_series_SHoTClean_C_Soft)
        total_rms[i][0] /= exp_time
        total_cost[i][0] /= exp_time
        total_node_changed[i][0] /= exp_time
        total_time[i][0] /= exp_time
        total_precision[i][0] /= exp_time
        total_recall[i][0] /= exp_time
        total_f1[i][0] /= exp_time
        total_acc[i][0] /= exp_time
    print(total_rms)
    print(total_cost)
    print(total_node_changed)
    print(total_time)
    name = ["Methods" , "SHoTClean-C"]
    if together:
        dir = f"./results/Two/TemHum/dataSize/together/"
    else:
        dir = f"./results/Two/TemHum/dataSize/separate/"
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
    data_size_seperate()
    data_size_together()
    error_rate_together()
    univariate_data_size()
    univariate_error_rate()
