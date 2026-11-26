import pandas as pd
import matplotlib.pyplot as plt

xls = pd.ExcelFile('Result.xlsx')
df = xls.parse('Layer')
xls.close()

fig, axes = plt.subplots(2, 6, figsize=(30, 8))

metric_map = {'R10': 'Recall@10(%)', 'R20': 'Recall@20(%)', 'N10': 'NDCG@10(%)', 'N20': 'NDCG@20(%)'}
zorder_map = {"HyperCL": 6, "HGCF": 3, "HRCF": 3, "SGL": 3}
color_map = {"HyperCL": '#1f77b4', "HGCF": '#ff7f0e', "HRCF": '#ffc000', "SGL": '#2ca02c'}

for idx, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
    data = df[df['Data'] == data_name]
    for idx1, metric in enumerate(["R10", "N10"]):
        for method in ["HyperCL", "HGCF", "HRCF", "SGL"]:
            subset = data[data['Method'] == method]
            axes[0][2*idx+idx1].plot(subset['Layer'], subset[metric] * 100, marker='o', markersize=6, label=f'{method}',
                                     zorder=zorder_map[method], color=color_map[method])
        axes[0][2*idx+idx1].tick_params(axis='both', labelsize=13)
        axes[0][2*idx+idx1].set_title(data_name, fontdict={'family': 'Arial', 'size': 22})
        axes[0][2*idx+idx1].set_xlabel('Layer', fontdict={'family': 'Arial', 'size': 22})
        axes[0][2*idx+idx1].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})


for idx, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
    data = df[df['Data'] == data_name]
    for idx1, metric in enumerate(["R20", "N20"]):
        for method in ["HyperCL", "HGCF", "HRCF", "SGL"]:
            subset = data[data['Method'] == method]
            axes[1][2*idx+idx1].plot(subset['Layer'], subset[metric] * 100, marker='o', markersize=6, label=f'{method}',
                                     zorder=zorder_map[method], color=color_map[method])
        axes[1][2*idx+idx1].tick_params(axis='both', labelsize=13)
        axes[1][2*idx+idx1].set_title(data_name, fontdict={'family': 'Arial', 'size': 22})
        axes[1][2*idx+idx1].set_xlabel('Layer', fontdict={'family': 'Arial', 'size': 22})
        axes[1][2*idx+idx1].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})

handles, _ = axes[0][0].get_legend_handles_labels()

plt.tight_layout()
fig.legend(handles=handles, loc='lower center', prop={'family': 'Arial', 'size': 22}, bbox_to_anchor=(0.5, -0.08), ncol=4)
plt.autoscale()
plt.savefig('Fig/Layer.svg', transparent=True, bbox_inches='tight', format='svg')
