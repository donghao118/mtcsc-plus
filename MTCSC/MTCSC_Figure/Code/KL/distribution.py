import matplotlib.pyplot as plt
import numpy as np


def plot_bar_chart(data):
    num_bars = len(data)
    bar_width = 0.35
    index = np.arange(0, 12*bar_width, bar_width)

    plt.bar(index, data, bar_width, label='Data', edgecolor='black')

    plt.xlabel('Timestamp', fontsize=20)
    plt.ylabel('Probability', fontsize=20)
    plt.title('w=150', fontsize=20)
    # 设置X轴刻度为指定的四个字符串
    custom_xticks = [1.925]
    custom_xticklabels = ['829']
    plt.xticks(custom_xticks, custom_xticklabels, fontsize=20)
    plt.tick_params(which='major', labelsize=18)

    plt.tight_layout()
    plt.savefig('../../fig/KLexample.eps', format='eps', bbox_inches='tight')
    plt.show()


# 示例数据
data = [0, 0, 0, 90, 60, 0, 3, 4, 1, 44, 25, 73]
data = [x / 150 for x in data]

plot_bar_chart(data)
