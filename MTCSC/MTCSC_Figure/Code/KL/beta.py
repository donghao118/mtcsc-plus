import matplotlib.pyplot as plt
import pandas as pd

# 读取CSV文件并绘制子图
def plot_csv_data(csv_files):
    fig, axs = plt.subplots(1, 3, figsize=(10, 3))  # 一行三列的子图

    for i, file in enumerate(csv_files):
        data = pd.read_csv(file, header=None)  # 读取CSV文件
        x = data[0]  # 第一列数据作为x轴
        y = data[1]  # 第二列数据作为y轴

        axs[i].plot(x, y)  # 绘制子图
        axs[i].set_xlabel('Modify factor $\\beta$', fontsize=17)  # 设置横坐标标题和字体大小
        axs[i].set_ylabel('RMSE', fontsize=17, labelpad=-10)  # 设置纵坐标标题和字体大小
        axs[i].tick_params(axis='both', which='major', labelsize=15)  # 设置刻度字体大小
        axs[i].set_xlim(0, 1)  # 设置横坐标范围
        axs[i].set_ylim(0, 6)  # 设置纵坐标范围
        extra_y_tick = 1.4
        axs[i].set_yticks(list(axs[i].get_yticks()) + [extra_y_tick])
        axs[i].set_yticklabels(
            [f"{tick:.1f}" if tick == extra_y_tick else f"{tick:.0f}" for tick in axs[i].get_yticks()])
        # axs[i].axhspan(0, 1.407, color='green', alpha=0.3)
        axs[i].axhline(y=1.4, color='red', linestyle='--')

        # 设置横坐标刻度
        x_ticks = [0.25, 0.5, 0.75, 1]
        custom_xticklabels = ['0.25', '0.5', '0.75', '1']
        axs[i].set_xticks(x_ticks)  # 设置刻度位置
        axs[i].set_xticklabels(custom_xticklabels, fontsize=15)

        if i == 0:
            axs[i].set_title('(d) w=50', fontsize=20)  # 设置第一个子图标题和字体大小
        elif i == 1:
            axs[i].set_title('(e) w=150', fontsize=20)  # 设置第二个子图标题和字体大小
        elif i == 2:
            axs[i].set_title('(f) w=300', fontsize=20)  # 设置第三个子图标题和字体大小

    # plt.tight_layout()  # 调整子图布局
    plt.subplots_adjust(left=0.07, right=0.99, top=0.90, bottom=0.20, wspace=0.22)
    plt.savefig('../../fig/KLbeta.svg', format='svg', bbox_inches='tight')
    plt.savefig('../../fig/KLbeta.eps', format='eps', bbox_inches='tight')
    plt.show()

# 三个CSV文件的文件名
csv_files = ['../../result/DynamicSpeed_Beta/50Beta.csv', '../../result/DynamicSpeed_Beta/150Beta.csv', '../../result/DynamicSpeed_Beta/300Beta.csv']

# 调用函数绘制图形
plot_csv_data(csv_files)
