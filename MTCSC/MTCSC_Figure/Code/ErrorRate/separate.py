"""
ILD 和 TAO 的 errorRate_separate
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

directory = '../../result/two/TemHum/errorRate/separate/'
# 读取CSV文件
df_RMS = pd.read_csv(directory + 'RMS.csv', index_col=0)  # 假设您的CSV文件名为'your_file.csv'，并将第一列作为索引
# df_RMS = np.log(df_RMS)  # 对数据取对数
df_Time = pd.read_csv(directory + 'time.csv', index_col=0)  # 时间成本的CSV文件
df_Time += np.e
# df_Time = np.log(df_Time)
df_Distance = pd.read_csv(directory + 'COST.csv', index_col=0)  # repair distance
# df_Distance = np.log(df_Distance)  # 对数据取对数
df_Number = pd.read_csv(directory + 'NUM.csv', index_col=0)  # fixed point number
# df_Number = np.log(df_Number)

# 定义标记样式列表
marker_styles = ['^', 's', 'd', 'x', 'p', 'H', '*', 'v', '>', '<', 'h']
# 定义颜色列表
colors = ['red', 'lightgreen', 'purple', 'brown', 'gray', 'orange', 'orangered', 'teal', 'pink', 'turquoise', 'y']


# 创建画布和两个子图
fig, axes = plt.subplots(2, 2, figsize=(15, 10))  # 设置画布大小和子图数量

# RMSE
for i, method in enumerate(df_RMS.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        axes[0, 0].plot(df_RMS.columns.astype(float) * 100, df_RMS.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制折线图，并添加不同的数据标记
axes[0, 0].set_xlabel('Error rate %', fontsize=23)  # 设置横坐标标签
axes[0, 0].set_ylabel('RMSE', fontsize=23, labelpad=-10)  # 设置纵坐标标签
axes[0, 0].set_yscale('log')
axes[0, 0].set_title('(a) Temperature and Humidity (ILD)', fontsize=23)  # 设置标题
x_ticks = df_RMS.columns.astype(float) * 100
custom_xticklabels = ['5', '7.5', '10', '12.5', '15', '17.5', '20', '22.5', '25', '27.5']
axes[0, 0].set_xticks(x_ticks)  # 设置刻度位置
axes[0, 0].set_xticklabels(custom_xticklabels, fontsize=20)
axes[0, 0].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小

# Time cost
for i, method in enumerate(df_Time.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        axes[0, 1].plot(df_Time.columns.astype(float) * 100, df_Time.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制时间成本的折线图
axes[0, 1].set_xlabel('Error rate %', fontsize=23)  # 设置横坐标标签
axes[0, 1].set_ylabel('Time cost (ms)', fontsize=23)  # 设置左侧纵坐标标签
axes[0, 1].set_yscale('log')
axes[0, 1].set_title('(b) Temperature and Humidity (ILD)', fontsize=23)  # 设置标题
x_ticks = df_Time.columns.astype(float) * 100
custom_xticklabels = ['5', '7.5', '10', '12.5', '15', '17.5', '20', '22.5', '25', '27.5']
axes[0, 1].set_xticks(x_ticks)  # 设置刻度位置
axes[0, 1].set_xticklabels(custom_xticklabels, fontsize=20)
axes[0, 1].tick_params(which='major', labelsize=20)

directory = '../../result/MultiDimension/TAO/errorRate/separate/'
# 读取CSV文件
df_RMS = pd.read_csv(directory + 'RMS.csv', index_col=0)  # 假设您的CSV文件名为'your_file.csv'，并将第一列作为索引
# df_RMS = np.log(df_RMS)  # 对数据取对数
df_Time = pd.read_csv(directory + 'time.csv', index_col=0)  # 时间成本的CSV文件
df_Time += np.e
# df_Time = np.log(df_Time)
df_Distance = pd.read_csv(directory + 'COST.csv', index_col=0)  # repair distance
# df_Distance = np.log(df_Distance)  # 对数据取对数
df_Number = pd.read_csv(directory + 'NUM.csv', index_col=0)  # fixed point number
# df_Number = np.log(df_Number)

# RMSE
for i, method in enumerate(df_RMS.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        axes[1, 0].plot(df_RMS.columns.astype(float) * 100, df_RMS.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制折线图，并添加不同的数据标记
axes[1, 0].set_xlabel('Error rate %', fontsize=23)  # 设置横坐标标签
axes[1, 0].set_ylabel('RMSE', fontsize=23, labelpad=-10)  # 设置纵坐标标签
axes[1, 0].set_yscale('log')
axes[1, 0].set_title('(c) TAO', fontsize=23)  # 设置标题
x_ticks = df_RMS.columns.astype(float) * 100
custom_xticklabels = ['5', '7.5', '10', '12.5', '15', '17.5', '20', '22.5', '25', '27.5']
axes[1, 0].set_xticks(x_ticks)  # 设置刻度位置
axes[1, 0].set_xticklabels(custom_xticklabels, fontsize=20)
axes[1, 0].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小

# Time cost
for i, method in enumerate(df_Time.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        axes[1, 1].plot(df_Time.columns.astype(float) * 100, df_Time.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制时间成本的折线图
axes[1, 1].set_xlabel('Error rate %', fontsize=23)  # 设置横坐标标签
axes[1, 1].set_ylabel('Time cost (ms)', fontsize=23)  # 设置左侧纵坐标标签
axes[1, 1].set_title('(d) TAO', fontsize=23)  # 设置标题
axes[1, 1].set_yscale('log')
x_ticks = df_Time.columns.astype(float) * 100
custom_xticklabels = ['5', '7.5', '10', '12.5', '15', '17.5', '20', '22.5', '25', '27.5']
axes[1, 1].set_xticks(x_ticks)  # 设置刻度位置
axes[1, 1].set_xticklabels(custom_xticklabels, fontsize=20)
axes[1, 1].tick_params(which='major', labelsize=20)

# 总的图例
handles, labels = axes[0, 0].get_legend_handles_labels()
# 放大图例中的图案
for handle in handles:
    # handle.set_linewidth(3)  # 设置线条粗细为3（可以根据需要调整粗细）
    handle.set_markersize(10)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[0, 1].get_legend_handles_labels()[0]:
    handle.set_markersize(10)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[1, 0].get_legend_handles_labels()[0]:
    handle.set_markersize(10)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[1, 1].get_legend_handles_labels()[0]:
    handle.set_markersize(10)  # 设置标记大小为10（可以根据需要调整大小）

fig.legend(handles=handles, labels=labels, prop={'family': 'Arial', 'size': 20}, loc='lower center', ncol=6, frameon=False,
           bbox_to_anchor=(0.5, 0.882), bbox_transform=fig.transFigure)  # 生成总的图例并放置在画布的顶部

# 调整子图之间的间距
plt.subplots_adjust(left=0.07, right=0.995, top=0.86, bottom=0.07, wspace=0.16, hspace=0.3)
plt.savefig('../../fig/drate-separate.eps', format='eps')
# 显示图形
plt.show()
