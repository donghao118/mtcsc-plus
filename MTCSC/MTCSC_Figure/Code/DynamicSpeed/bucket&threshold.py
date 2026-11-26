import matplotlib.pyplot as plt
import pandas as pd

# 读取CSV文件并绘制子图
def plot_csv_data(csv_files):
    fig, axs = plt.subplots(1, 2, figsize=(7, 2.5))  # 一行列列的子图

    for i, file in enumerate(csv_files):
        data = pd.read_csv(file, header=None)  # 读取CSV文件
        x = data[0]  # 第一列数据作为x轴
        y = data[1]  # 第二列数据作为y轴

        axs[i].plot(x, y)  # 绘制子图
        axs[i].set_ylabel('RMSE', fontsize=17, labelpad=0)  # 设置纵坐标标题和字体大小
        axs[i].tick_params(axis='both', which='major', labelsize=15)  # 设置刻度字体大小

        if i == 0:
            axs[i].set_xlim(2, 50)  # 设置横坐标范围
            axs[i].set_ylim(0.4, 0.9)  # 设置纵坐标范围
            x_ticks = [2, 10, 30, 50]
            axs[i].set_xticks(x_ticks)  # 设置刻度位置
            axs[i].set_xlabel('Bucket number $b$', fontsize=17)  # 设置第一个子图标题和字体大小
            axs[i].set_title('(a)', fontsize=17)
        elif i == 1:
            axs[i].set_xlim(0.1, 5)  # 设置横坐标范围
            x_ticks = [0.1, 1, 3, 5]
            custom_xticklabels = ['0.1', '1', '3', '5']
            axs[i].set_xticks(x_ticks)  # 设置刻度位置
            axs[i].set_xticklabels(custom_xticklabels, fontsize=15)
            axs[i].set_ylim(0, 5)  # 设置纵坐标范围
            axs[i].set_xlabel('Threshold $\\tau$', fontsize=17)  # 设置第二个子图标题和字体大小
            axs[i].set_title('(b)', fontsize=17)

    # plt.tight_layout()  # 调整子图布局
    plt.subplots_adjust(left=0.10, right=0.98, top=0.88, bottom=0.25, wspace=0.18)
    # plt.savefig('../../fig/bucketThreshold.svg', format='svg', bbox_inches='tight')
    plt.savefig('../../fig/bucketThreshold.eps', format='eps', bbox_inches='tight')
    plt.show()

# 三个CSV文件的文件名
csv_files = ['../../result/DynamicSpeed_Bucket/Bucket.csv', '../../result/DynamicSpeed_Threshold/Threshold.csv']

# 调用函数绘制图形
plot_csv_data(csv_files)
