import pandas as pd
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']
plt.rcParams['axes.unicode_minus'] = False  # 解决保存图像是负号'-'显示为方块的问题
plt.rcParams['font.size'] = 12
plt.figure(figsize=(14, 8))

data = pd.read_csv(r'../../result/Example/example1.csv')
data.head()

final = 11
x_1 = data.loc[:final, "ox"]
y_1 = data.loc[:final, "oy"]
plt.plot(y_1, x_1, marker='o', color='k', label=r'Observation', markersize=12, linewidth=2)

x_2 = data.loc[:final, "tx"]
y_2 = data.loc[:final, "ty"]
plt.plot(y_2, x_2, marker="<", color='g', label=r'Truth', markersize=10, linewidth=2)

# EWMA
data = pd.read_csv(r'../../result/Example/EWMA.csv')
x_1 = data.loc[:final, "ox"]
y_1 = data.loc[:final, "oy"]
plt.plot(y_1, x_1, marker='H', color='orange', label=r'Smooth', markersize=10, linewidth=2)

# MTCSC
data = pd.read_csv(r'../../result/Example/MTCSC.csv')
x_1 = data.loc[:final, "ox"]
y_1 = data.loc[:final, "oy"]
plt.plot(y_1, x_1, marker='^', color='red', label=r'MTCSC', markersize=10, linewidth=2)

# Minimum change principle
data = pd.read_csv(r'../../result/Example/QCQP.csv')
x_1 = data.loc[:final, "ox"]
y_1 = data.loc[:final, "oy"]
plt.plot(y_1, x_1, marker='x', color='blue', label=r'Minimum change principle', markersize=12, linewidth=2)

# SCREEN
data = pd.read_csv(r'../../result/Example/SCREEN.csv')
x_1 = data.loc[:final, "ox"]
y_1 = data.loc[:final, "oy"]

plt.plot(y_1, x_1, marker='d', color='purple', label=r'SCREEN', markersize=8, linewidth=2)
plt.tick_params(which='major', labelsize=25)
plt.legend(prop={'family': 'Arial', 'size': 23}, frameon=False)
# plt.title("GPS", fontsize=23)
plt.xlabel('X', fontsize=25)
plt.ylabel('Y', fontsize=25)

plt.scatter(9.981, 5.78, s=1000, facecolors='none', edgecolors='slategrey', linestyle='--', linewidth=2)  # 添加圆圈
plt.arrow(8.8, 5.78, 0.6, 0, color='slategrey', head_width=0.1, head_length=0.2)
plt.text(8.8, 5.68, '$error_{1}$', color='k', ha='right', va='bottom', fontdict={'family': 'Arial', 'size': 20})
plt.scatter(11.572, 6.52, s=1000, facecolors='none', edgecolors='slategrey', linestyle='--', linewidth=2)  # 添加圆圈
plt.arrow(11.572, 5.82, 0, 0.3, color='slategrey', head_width=0.1, head_length=0.15)
plt.text(11.572, 5.55, '$error_{2}$', color='k', ha='center', va='bottom', fontdict={'family': 'Arial', 'size': 20})
plt.scatter(11.849, 11.13, s=1000, facecolors='none', edgecolors='slategrey', linestyle='--', linewidth=2)  # 添加圆圈
plt.arrow(10.8, 11.13, 0.5, 0, color='slategrey', head_width=0.1, head_length=0.2)
plt.text(10.7, 11.03, '$error_{3}$', color='k', ha='right', va='bottom', fontdict={'family': 'Arial', 'size': 20})




plt.subplots_adjust(left=0.07, right=0.98, top=0.99, bottom=0.1)
# plt.savefig('../../result/Example/example1.eps', format='eps', bbox_inches='tight')
# plt.savefig('../../fig/example1.eps', format='eps', bbox_inches='tight')
plt.savefig('../../result/Example/example1.svg', format='svg', bbox_inches='tight')
plt.savefig('../../fig/example1.svg', format='svg', bbox_inches='tight')
# axes.figure.savefig('../../result/Example/example1.eps', format='eps', bbox_inches='tight')
# axes.figure.savefig('../../fig/example1.eps', format='eps', bbox_inches='tight')
plt.show()
