import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

xls = pd.ExcelFile('Result.xlsx')
df = xls.parse('LongTail')
xls.close()

fig, axes = plt.subplots(1, 3, figsize=(15, 5))  # Create a 1x3 grid of subplots

for idx, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
    data = df[df['Data'] == data_name]
    data_HyperCL = data[data['Method'] == 'HyperCL']
    data_HyperCL = [data_HyperCL['Group{}'.format(i)].values[0] for i in range(1, 6)]
    data_HGCF = data[data['Method'] == 'HGCF']
    data_HGCF = [data_HGCF['Group{}'.format(i)].values[0] for i in range(1, 6)]

    # Create bar plots
    bar_width = 0.4
    x = np.arange(1, 6)
    barx1 = x - bar_width * 0.5
    barx2 = x + bar_width * 0.5
    p2 = axes[idx].bar(barx2, data_HyperCL, width=bar_width)
    p1 = axes[idx].bar(barx1, data_HGCF, width=bar_width)
    axes[idx].set_xticks(x)
    axes[idx].tick_params(axis='both', labelsize=14)
    axes[idx].set_title(data_name, fontdict={'family': 'Arial', 'size': 22})
    axes[idx].set_xlabel('Item Group', fontdict={'family': 'Arial', 'size': 22})
    axes[idx].set_ylabel('Recall@20(%)', fontdict={'family': 'Arial', 'size': 22})

    # Create line plot
    line_data = [100 * (data_HyperCL[i] - data_HGCF[i]) / data_HGCF[i] for i in range(5)]
    ax = axes[idx].twinx()
    line, = ax.plot(x, line_data, color='red', marker='o', label='Improve')
    ax.tick_params(axis='both', labelsize=14)
    if data_name == 'Amazon-CD':
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: "{}%".format(x)))
    else:
        ax.yaxis.set_major_formatter(FuncFormatter(lambda x, _: "{:g}%".format(x)))

# Adjust layout to prevent overlap
plt.tight_layout()

# Add legend in the middle below the subplots
fig.legend(handles=[p2[0], p1[0], line], labels=['HyperCL', 'w/o CL', 'Improve(%)'], loc='lower center',
           prop={'family': 'Arial', 'size': 22}, bbox_to_anchor=(0.5, -0.12), ncol=3)
plt.autoscale()

# Save the combined figure
plt.savefig('Fig/LongTail.svg', transparent=False, bbox_inches='tight', format='svg')
