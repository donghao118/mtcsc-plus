import pandas as pd
import matplotlib.pyplot as plt

# 读取CSV文件
df_ArrowHead = pd.read_csv('../../result/Application/Classification/ArrowHead.csv', index_col=0)
df_BeetleFly = pd.read_csv('../../result/Application/Classification/BeetleFly.csv', index_col=0)
df_Car = pd.read_csv('../../result/Application/Classification/Car.csv', index_col=0)
df_OliveOil = pd.read_csv('../../result/Application/Classification/OliveOil.csv', index_col=0)

# 创建画布
fig, ax = plt.subplots(figsize=(10, 4))

# 绘制柱形图
bar_width = 1.0
hatches = ['/', '\\', '', '*', '+', 'o', 'x', '.']
j = 0
# ArrowHead
for i, method in enumerate(df_ArrowHead.columns):
    ax.bar([j * bar_width], df_ArrowHead[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
handles, labels = ax.get_legend_handles_labels()
j += 3
# BeetleFly
for i, method in enumerate(df_BeetleFly.columns):
    ax.bar([j * bar_width], df_BeetleFly[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
j += 3
# Car
for i, method in enumerate(df_Car.columns):
    ax.bar([j * bar_width], df_Car[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
j += 3
# OliveOil
for i, method in enumerate(df_OliveOil.columns):
    ax.bar([j * bar_width], df_OliveOil[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1

# ax.set_title('F1 score for Classification on UCR dataset', fontsize=20)
ax.set_ylabel('F1-score', fontsize=20)
# 设置X轴刻度为指定的四个字符串
custom_xticks = [3.5, 14.5, 25.5, 36.5]
custom_xticklabels = ['ArrowHead', 'BeetleFly', 'Car', 'OliveOil']
ax.set_xticks(custom_xticks)
ax.set_xticklabels(custom_xticklabels, fontsize=20)
# 设置Y轴刻度字体大小
ax.tick_params(axis='y', labelsize=17)  # 设置Y轴刻度字体大小为12

# 添加图例
# ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=len(df.columns))

fig.legend(handles=handles, labels=labels, prop={'family': 'Arial', 'size': 17}, loc='lower center', ncol=4, frameon=False,
           bbox_to_anchor=(0.52, 0.78), bbox_transform=fig.transFigure)  # 生成总的图例并放置在画布的顶部

# 显示图形
# plt.tight_layout()
plt.subplots_adjust(left=0.1, right=0.95, top=0.805, bottom=0.095, wspace=0.2, hspace=0.2)
plt.savefig('../../result/Application/Classification/Classification.eps', format='eps')
plt.savefig('../../fig/Classification.eps', format='eps')
plt.show()
