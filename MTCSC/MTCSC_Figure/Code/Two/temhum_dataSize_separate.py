"""
temperature and humidity 的 dataSize_separate
"""

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

directory = 'MTCSC_Figure/result/Two/TemHum/dataSize/separate/'
# 读取CSV文件
df_RMS = pd.read_csv(directory + 'RMS.csv', index_col=0)  # 假设您的CSV文件名为'your_file.csv'，并将第一列作为索引
# df_RMS = np.log(df_RMS)  # 对数据取对数
df_Time = pd.read_csv(directory + 'TIME.csv', index_col=0)  # 时间成本的CSV文件
df_Time += np.e
df_Time = np.log(df_Time)
df_Distance = pd.read_csv(directory + 'COST.csv', index_col=0)  # repair distance
# df_Distance = np.log(df_Distance)  # 对数据取对数
df_Number = pd.read_csv(directory + 'NUM.csv', index_col=0)  # fixed point number
# df_Number = np.log(df_Number)

# 定义标记样式列表
marker_styles = ['^', 's', 'd', 'x', 'p', 'H', '*', 'v', '>', 'h', 'o', '<']
# 定义颜色列表
colors = ['red', 'lightgreen', 'purple', 'brown', 'gray', 'orange', 'orangered', 'teal', 'pink', 'y', 'cyan', 'magenta']

# 创建画布和两个子图
fig, axes = plt.subplots(2, 2, figsize=(15, 10))  # 设置画布大小和子图数量

# RMSE
for i, method in enumerate(df_RMS.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        print(i, method)
        axes[0, 0].plot(df_RMS.columns.astype(float) / 1000, df_RMS.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制折线图，并添加不同的数据标记
axes[0, 0].set_xlabel('Data size', fontsize=23)  # 设置横坐标标签
axes[0, 0].set_ylabel('RMSE', fontsize=23)  # 设置纵坐标标签
axes[0, 0].set_title('(a)', fontsize=23)  # 设置标题
x_ticks = df_RMS.columns.astype(float) / 1000
axes[0, 0].set_xticks(x_ticks)  # 设置刻度位置
custom_xticklabels = ['5k', '10k', '15k', '20k', '25k', '30k', '35k', '40k', '45k']
axes[0, 0].set_xticklabels(custom_xticklabels, fontsize=20)
axes[0, 0].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小

# 绘制时间成本的折线图
for i, method in enumerate(df_Time.index):  # 遍历方法名称并获取索引
    if method != '':  # 排除空行
        axes[0, 1].plot(df_Time.columns.astype(float) / 1000, df_Time.loc[method], marker=marker_styles[i], label=method, color=colors[i])  # 绘制时间成本的折线图
axes[0, 1].set_xlabel('Data size', fontsize=23)  # 设置横坐标标签
axes[0, 1].set_ylabel('Time cost (ms)', fontsize=23)  # 设置左侧纵坐标标签
axes[0, 1].set_title('(b)', fontsize=23)  # 设置标题
x_ticks = df_Time.columns.astype(float) / 1000
axes[0, 1].set_xticks(x_ticks)  # 设置刻度位置
custom_xticklabels = ['5k', '10k', '15k', '20k', '25k', '30k', '35k', '40k', '45k']
axes[0, 1].set_xticklabels(custom_xticklabels, fontsize=20)
axes[0, 1].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小

# repair distance
for i, method in enumerate(df_Distance.index):  # 遍历方法名称并获取索引
    if method != '' and method != 'HTD':  # 排除空行
        axes[1, 0].plot(df_Distance.columns.astype(float) / 1000, df_Distance.loc[method], marker=marker_styles[i], label=method, color=colors[i])  #
axes[1, 0].set_xlabel('Data size', fontsize=23)  # 设置横坐标标签
axes[1, 0].set_ylabel('Repair distance', fontsize=23)  # 设置纵坐标标签
axes[1, 0].set_title('(c)', fontsize=23)  # 设置标题
x_ticks = df_Distance.columns.astype(float) / 1000
axes[1, 0].set_xticks(x_ticks)  # 设置刻度位置
custom_xticklabels = ['5k', '10k', '15k', '20k', '25k', '30k', '35k', '40k', '45k']
axes[1, 0].set_xticklabels(custom_xticklabels, fontsize=20)
axes[1, 0].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小


datasize = [5000, 10000, 15000, 20000, 25000, 30000, 35000, 40000, 42899]
# fixed point number
for i, method in enumerate(df_Number.index):  # 遍历方法名称并获取索引
    if method != '' and method != 'EWMA':  # 排除空行
        axes[1, 1].plot(df_Number.columns.astype(float) / 1000, df_Number.loc[method].astype(float)/datasize, marker=marker_styles[i], label=method, color=colors[i])  #
axes[1, 1].set_xlabel('Data size', fontsize=23)  # 设置横坐标标签
axes[1, 1].set_ylabel('Repair number', fontsize=23)  # 设置纵坐标标签
axes[1, 1].set_title('(d)', fontsize=23)  # 设置标题
x_ticks = df_Number.columns.astype(float) / 1000
axes[1, 1].set_xticks(x_ticks)  # 设置刻度位置
custom_xticklabels = ['5k', '10k', '15k', '20k', '25k', '30k', '35k', '40k', '45k']
axes[1, 1].set_xticklabels(custom_xticklabels, fontsize=20)
# axes[1, 1].set_yticks([0, 2, 4, 6, 8, 10, 12])  # 设置刻度位置
# custom_yticklabels = ['0', '2', '4', '6', '8', '10', '12']
# axes[1, 1].set_yticklabels(custom_yticklabels, fontsize=20)
axes[1, 1].tick_params(which='major', labelsize=20)  # 设置横纵坐标刻度的字体大小

# 总的图例
handles, labels = axes[0, 0].get_legend_handles_labels()
# 放大图例中的图案
for handle in handles:
    # handle.set_linewidth(3)  # 设置线条粗细为3（可以根据需要调整粗细）
    handle.set_markersize(8)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[0, 1].get_legend_handles_labels()[0]:
    handle.set_markersize(8)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[1, 0].get_legend_handles_labels()[0]:
    handle.set_markersize(8)  # 设置标记大小为10（可以根据需要调整大小）
for handle in axes[1, 1].get_legend_handles_labels()[0]:
    handle.set_markersize(8)  # 设置标记大小为10（可以根据需要调整大小）

fig.legend(handles=handles, labels=labels, prop={'family': 'Arial', 'size': 23}, loc='lower center', ncol=5, frameon=False,
           bbox_to_anchor=(0.5, 0.882), bbox_transform=fig.transFigure)  # 生成总的图例并放置在画布的顶部

# 调整子图之间的间距
plt.subplots_adjust(left=0.07, right=0.995, top=0.86, bottom=0.07, wspace=0.15, hspace=0.3)
plt.savefig(directory + 'temhum_dataSize_separate.eps', format='eps')
plt.savefig('MTCSC_Figure/fig/temhum_dataSize_separate.eps', format='eps')
# 显示图形
plt.show()
