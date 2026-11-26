import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 读取CSV文件
df_walk = pd.read_csv('../../result/DynamicSpeed/dynamicSpeed2.data_walk.csv', index_col=0)
df_run = pd.read_csv('../../result/DynamicSpeed/dynamicSpeed2.data_run.csv', index_col=0)
df_bicycle = pd.read_csv('../../result/DynamicSpeed/dynamicSpeed2.data_bicycle.csv', index_col=0)

# 创建画布
fig, ax = plt.subplots(figsize=(10, 4))

# 绘制柱形图
bar_width = 1.0
hatches = ['*', '', '\\', 'O', '', '+', 'o', 'x', '.', '|', '-', '/']

j = 0
# walk
for i, method in enumerate(df_walk.columns):
    if method != 'MTCSC-A':  # 排除空行
        ax.bar([j * bar_width], df_walk[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
        j += 1
    else:
        ax.bar([j * bar_width], df_walk[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='lightgrey',
               edgecolor='black')
        j += 1
handles, labels = ax.get_legend_handles_labels()
j += 3
# run
for i, method in enumerate(df_run.columns):
    if method != 'MTCSC-A':  # 排除空行
        ax.bar([j * bar_width], df_run[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='white',
               edgecolor='black')
        j += 1
    else:
        ax.bar([j * bar_width], df_run[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='lightgrey',
               edgecolor='black')
        j += 1
j += 3
# bicycle
for i, method in enumerate(df_bicycle.columns):
    if method != 'MTCSC-A':  # 排除空行
        ax.bar([j * bar_width], df_bicycle[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='white',
               edgecolor='black')
        j += 1
    else:
        ax.bar([j * bar_width], df_bicycle[method]['RMS'], width=bar_width, label=method, hatch=hatches[i], color='lightgrey',
               edgecolor='black')
        j += 1
j += 3


ax.set_ylabel('RMSE', fontsize=20, labelpad=10)
# 设置X轴刻度为指定的四个字符串
custom_xticks = [5.5, 20.5, 35.5]
custom_xticklabels = ['walking', 'running', 'cycling']
ax.set_xticks(custom_xticks)
ax.set_xticklabels(custom_xticklabels, fontsize=20)
# 设置Y轴刻度字体大小
ax.tick_params(axis='y', labelsize=17)  # 设置Y轴刻度字体大小为12
# 设置Y轴显示范围
ax.set_ylim(0, 2)  # 设置Y轴范围为0到2

# 设置Y轴刻度间隔

ax.set_yticks([0, 0.5, 1, 1.4, 2])
# 单独添加Y轴刻度值1.4

custom_yticklabels = ['0.0', '0.5', '1.0', '1.4', '2.0']
ax.set_yticklabels(custom_yticklabels, fontsize=16)
ax.axhline(y=1.4, color='k', linestyle='--')

# 添加图例
# ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=len(df.columns))

fig.legend(handles=handles, labels=labels, prop={'family': 'Arial', 'size': 17}, loc='lower center', ncol=4, frameon=False,
           bbox_to_anchor=(0.52, 0.71), bbox_transform=fig.transFigure)  # 生成总的图例并放置在画布的顶部

# 显示图形
# plt.tight_layout()
plt.subplots_adjust(left=0.1, right=0.95, top=0.75, bottom=0.096, wspace=0.2, hspace=0.2)
plt.savefig('../../result/DynamicSpeed/adaptive-speed.eps', format='eps')
plt.savefig('../../fig/adaptive-speed.eps', format='eps')
plt.show()
