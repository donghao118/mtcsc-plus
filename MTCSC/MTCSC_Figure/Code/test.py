import numpy as np
import matplotlib.pyplot as plt

# 生成示例数据
true_data = np.random.rand(2816, 7)  # 真实值
pred_data = np.random.rand(2816, 7)  # 预测值
mask_data = np.random.randint(2, size=(2816, 7))  # 标记数据，取值为0或1

# 截取前500个数据
true_data = true_data[:500, :]
pred_data = pred_data[:500, :]
mask_data = mask_data[:500, :]

# 创建子图
num_dimensions = 7
fig, axes = plt.subplots(num_dimensions, 1, figsize=(10, 20))

# 遍历维度，画图对比并标记
for i in range(num_dimensions):
    axes[i].plot(true_data[:, i], label='True')
    axes[i].plot(pred_data[:, i], label='Predicted')
    # 标记为1的位置
    mask_indices = np.where(mask_data[:, i] == 1)[0]
    for idx in mask_indices:
        axes[i].axvline(x=idx, color='red', linestyle='--', linewidth=1)
    axes[i].set_title(f'Dimension {i+1}')
    axes[i].legend()

# 自动调整子图间距
plt.tight_layout()
plt.show()
