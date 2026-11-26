import pandas as pd
import matplotlib.pyplot as plt

# 读取CSV文件
df_ArrowHead = pd.read_csv('../../result/Application/Classification/ArrowHead.csv', index_col=0)
# df_Car = pd.read_csv('../../result/Application/Classification/Car.csv', index_col=0)
df_Car = pd.read_csv('../../result/Application/Classification/AtrialFibrillation.csv', index_col=0)
df_DiatomSizeReduction = pd.read_csv('../../result/Application/Cluster/DiatomSizeReduction_RI.csv', index_col=0)
# df_Meat = pd.read_csv('../../result/Application/Cluster/Meat_RI.csv', index_col=0)
df_Meat = pd.read_csv('../../result/Application/Cluster/StandWalkJump_RI.csv', index_col=0)
# df_DiatomSizeReduction = pd.read_csv('../../result/Application/Cluster/DiatomSizeReduction.csv', index_col=0)
# df_Meat = pd.read_csv('../../result/Application/Cluster/Meat.csv', index_col=0)
# df_BeetleFly = pd.read_csv('../../result/Application/Classification/BeetleFly.csv', index_col=0)
# df_OliveOil = pd.read_csv('../../result/Application/Classification/OliveOil.csv', index_col=0)

# 创建画布
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

# 绘制柱形图
bar_width = 1.0
hatches = ['/', '\\', '', '*', '+', 'o', 'x', '.']
j = 0
# ArrowHead
for i, method in enumerate(df_ArrowHead.columns):
    axes[0].bar([j * bar_width], df_ArrowHead[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
handles, labels = axes[0].get_legend_handles_labels()
j += 2
# BeetleFly
for i, method in enumerate(df_Car.columns):
    axes[0].bar([j * bar_width], df_Car[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1

j = 0
# DiatomSizeReduction
for i, method in enumerate(df_DiatomSizeReduction.columns):
    axes[1].bar([j * bar_width], df_DiatomSizeReduction[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
j += 2
# Meat
for i, method in enumerate(df_Meat.columns):
    axes[1].bar([j * bar_width], df_Meat[method], width=bar_width, label=method, hatch=hatches[i], color='white', edgecolor='black')
    j += 1
# axes[1].set_ylim(-0.1, 1.05)
# custom_yticks = [-0.1, 0.0, 0.2, 0.4, 0.6, 0.8, 1.0]
# custom_yticklabels = ['-0.1', '0.0', '0.2', '0.4', '0.6', '0.8', '1.0']
# axes[1].set_yticks(custom_yticks)
# axes[1].set_yticklabels(custom_yticklabels, fontsize=20)

axes[0].set_title('(a) Classification', fontsize=20)
axes[1].set_title('(b) Cluster', fontsize=20)

axes[0].set_ylabel('F1-score', fontsize=20)
# axes[1].set_ylabel('ARI', fontsize=20)
axes[1].set_ylabel('RI', fontsize=20)

# 设置X轴刻度为指定的四个字符串
custom_xticks = [3.5, 13.5]
custom_xticklabels = ['ArrowHead', 'AtrialFib']
axes[0].set_xticks(custom_xticks)
axes[0].set_xticklabels(custom_xticklabels, fontsize=20)

custom_xticklabels = ['DSR', 'SWJ']
axes[1].set_xticks(custom_xticks)
axes[1].set_xticklabels(custom_xticklabels, fontsize=20)
# 设置Y轴刻度字体大小
axes[0].tick_params(axis='y', labelsize=17)  # 设置Y轴刻度字体大小为12
axes[1].tick_params(axis='y', labelsize=17)  # 设置Y轴刻度字体大小为12

# 添加图例
# ax.legend(loc='upper center', bbox_to_anchor=(0.5, 1.15), ncol=len(df.columns))

fig.legend(handles=handles, labels=labels, prop={'family': 'Arial', 'size': 17}, loc='lower center', ncol=4, frameon=False,
           bbox_to_anchor=(0.52, 0.78), bbox_transform=fig.transFigure)  # 生成总的图例并放置在画布的顶部

# 显示图形
# plt.tight_layout()
plt.subplots_adjust(left=0.08, right=0.99, top=0.75, bottom=0.095, wspace=0.25, hspace=0.2)
plt.savefig('../../fig/Classification-Cluster.eps', format='eps')
plt.show()
