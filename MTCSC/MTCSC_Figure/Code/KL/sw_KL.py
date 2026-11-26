"""
计算相邻n个数据的KL散度，比如相邻50个数据，即0~50的速度与50~100速度的KL散度
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def kl_divergence(p, q, size):
    """
    计算KL散度
    """
    kl_div = 0.0
    epsilon = 1/size  # 设置一个很小的正数
    q[q == 0] = epsilon  # 将q中为零的值替换为epsilon
    for i in range(len(p)):
        if p[i] > 0:
            kl_div += p[i] * np.log(p[i] / q[i])
    return kl_div


# 读取CSV文件
filename = 'DS-dirty.csv'
# filename = 'DS-clean.csv'
filepath = '../../GPS/'+filename
df = pd.read_csv(filepath)

# 计算时间戳之差
df['timestamp_diff'] = df['timestamp'].diff()
# 计算欧氏距离
df['distance'] = np.sqrt((df['x'].diff())**2 + (df['y'].diff())**2)
# 计算速度
df['velocity'] = df['distance'] / df['timestamp_diff']

# 将速度分为6个区间
bins = [0, 0.44, 0.88, 1.32, 1.76, 2.2, np.inf]  # 区间边界
labels = ['0-0.44', '0.44-0.88', '0.88-1.32', '1.32-1.76', '1.76-2.2', '>2.2']  # 区间标签
df['velocity_category'] = pd.cut(df['velocity'], bins=bins, labels=labels)


# 创建画布和两个子图
fig, axes = plt.subplots(1, 3, figsize=(10, 3))  # 设置画布大小和子图数量

kl_divergences = []
n = 50  # 设置相邻数据点的数量
num_intervals = len(df) - n - n

for i in range(1, num_intervals):
    start_index = i
    end_index = i + n
    if end_index == 891:
        a = 0
    end_edn_index = end_index + n
    frequency_one = df[start_index:end_index]['velocity_category'].value_counts(normalize=True).sort_index()
    frequency_two = df[end_index:end_edn_index]['velocity_category'].value_counts(normalize=True).sort_index()
    kl_div = kl_divergence(frequency_one, frequency_two, n)
    kl_divergences.append(kl_div)

# 绘制图表
axes[0].plot(range(n+1, num_intervals+n), kl_divergences)
axes[0].set_xlabel('Time', fontsize=17)
axes[0].set_ylabel('KL Divergence', fontsize=17)
axes[0].set_title('(a) w='+str(n), fontsize=20)
axes[0].set_xlim(n+1, num_intervals+n)
axes[0].set_xticks([2000, 4000, 6000])  # 设置刻度位置
axes[0].set_ylim(0, 5)
axes[0].tick_params(which='major', labelsize=15)
# plt.xlim(n+1, num_intervals+n)
# plt.ylim(0, 1)  # 设置y轴的范围为0到1
# plt.yticks(np.arange(0, 2.1, 0.25))  # 设置y轴的刻度为每0.1一个刻度
axes[0].axvspan(891, 1783, color='green', alpha=0.3)
axes[0].axvspan(2642, 3533, color='green', alpha=0.3)
# axes[0].gca().axvspan(891, 1783, color='green', alpha=0.3)
# axes[0].gca().axvspan(2642, 3533, color='green', alpha=0.3)

kl_divergences = []
n = 150  # 设置相邻数据点的数量
num_intervals = len(df) - n - n

for i in range(1, num_intervals):
    start_index = i
    end_index = i + n
    if end_index == 891:
        a = 0
    end_edn_index = end_index + n
    frequency_one = df[start_index:end_index]['velocity_category'].value_counts(normalize=True).sort_index()
    frequency_two = df[end_index:end_edn_index]['velocity_category'].value_counts(normalize=True).sort_index()
    kl_div = kl_divergence(frequency_one, frequency_two, n)
    kl_divergences.append(kl_div)

# 绘制图表
axes[1].plot(range(n+1, num_intervals+n), kl_divergences)
axes[1].set_xlabel('Time', fontsize=17)
axes[1].set_ylabel('KL Divergence', fontsize=17)
axes[1].set_title('(b) w='+str(n), fontsize=20)
axes[1].set_xlim(n+1, num_intervals+n)
axes[1].set_ylim(0, 5)
axes[1].tick_params(which='major', labelsize=15)
# axes[0, 0].set_xticks(x_ticks)  # 设置刻度位置
# plt.xlim(n+1, num_intervals+n)
# plt.ylim(0, 1)  # 设置y轴的范围为0到1
# plt.yticks(np.arange(0, 2.1, 0.25))  # 设置y轴的刻度为每0.1一个刻度
axes[1].axvspan(891, 1783, color='green', alpha=0.3)
axes[1].axvspan(2642, 3533, color='green', alpha=0.3)
# axes[1].gca().axvspan(891, 1783, color='green', alpha=0.3)
# axes[1].gca().axvspan(2642, 3533, color='green', alpha=0.3)

kl_divergences = []
n = 300  # 设置相邻数据点的数量
num_intervals = len(df) - n - n

for i in range(1, num_intervals):
    start_index = i
    end_index = i + n
    if end_index == 891:
        a = 0
    end_edn_index = end_index + n
    frequency_one = df[start_index:end_index]['velocity_category'].value_counts(normalize=True).sort_index()
    frequency_two = df[end_index:end_edn_index]['velocity_category'].value_counts(normalize=True).sort_index()
    kl_div = kl_divergence(frequency_one, frequency_two, n)
    kl_divergences.append(kl_div)

# 绘制图表
axes[2].plot(range(n+1, num_intervals+n), kl_divergences)
axes[2].set_xlabel('Time', fontsize=17)
axes[2].set_ylabel('KL Divergence', fontsize=17)
axes[2].set_title('(c) w='+str(n), fontsize=20)
axes[2].set_xlim(n+1, num_intervals+n)
axes[2].set_ylim(0, 5)
axes[2].tick_params(which='major', labelsize=15)
# axes[0, 0].set_xticks(x_ticks)  # 设置刻度位置
# plt.xlim(n+1, num_intervals+n)
# plt.ylim(0, 1)  # 设置y轴的范围为0到1
# plt.yticks(np.arange(0, 2.1, 0.25))  # 设置y轴的刻度为每0.1一个刻度
axes[2].axvspan(891, 1783, color='green', alpha=0.3)
axes[2].axvspan(2642, 3533, color='green', alpha=0.3)
# axes[2].gca().axvspan(891, 1783, color='green', alpha=0.3)
# axes[2].gca().axvspan(2642, 3533, color='green', alpha=0.3)

plt.subplots_adjust(left=0.07, right=0.99, top=0.90, bottom=0.20, wspace=0.22)
plt.savefig('../../fig/KLws.svg', format='svg', bbox_inches='tight')
plt.savefig('../../fig/KLws.eps', format='eps', bbox_inches='tight')
plt.show()
