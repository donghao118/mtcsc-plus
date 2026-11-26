"""
前n个数据与全体数据的KL散度
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


def kl_divergence(p, q):
    """
    计算KL散度
    """
    q[q == 0] = 0.00005  # 将q中为零的值替换为0.005
    return np.sum(p * np.log(p / q))


# 读取CSV文件
# filename = 'dirty.csv'
filename = 'clean.csv'
filepath = '../GPS/'+filename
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

# 计算全体数据的区间频率
total_frequency = df['velocity_category'].value_counts(normalize=True)
print(total_frequency)

# 获取前n个点的速度区间频率
n = 2  # 设置前n个点
frequency_first_n = df.head(n)['velocity_category'].value_counts(normalize=True)
print(frequency_first_n)

# 计算KL散度
kl_div = kl_divergence(total_frequency, frequency_first_n)

# 打印结果
print("KL散度：", kl_div)

# 初始化记录KL散度的列表
kl_divergences = []

# 从前n个到前len个数据计算KL散度
for n in range(2, len(df)+1):
    frequency_first_n = df.head(n)['velocity_category'].value_counts(normalize=True)
    kl_div = kl_divergence(total_frequency, frequency_first_n)
    kl_divergences.append(kl_div)

# 绘制图表
plt.plot(range(2, len(df)+1), kl_divergences)
plt.xlabel('Number of Data Points')
plt.ylabel('KL Divergence')
plt.title('GPS')
plt.ylim(0, 1)  # 设置y轴的范围为0到1
plt.yticks(np.arange(0, 1.1, 0.1))  # 设置y轴的刻度为每0.1一个刻度
plt.savefig('../fig/KL'+filename+'.svg', format='svg', bbox_inches='tight')
plt.savefig('../fig/KL'+filename+'.eps', format='eps', bbox_inches='tight')
plt.show()
