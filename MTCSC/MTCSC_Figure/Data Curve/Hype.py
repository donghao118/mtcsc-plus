import pandas as pd
import matplotlib.pyplot as plt

xls = pd.ExcelFile('Result.xlsx')
df_Margin = xls.parse('Margin')
df_T = xls.parse('T')
df_Reg = xls.parse('Reg')
df_Ratio = xls.parse('Ratio')
xls.close()

fig, axes = plt.subplots(2, 8, figsize=(32, 8))
metric_map = {'R10': 'Recall@10(%)', 'R20': 'Recall@20(%)', 'N10': 'NDCG@10(%)', 'N20': 'NDCG@20(%)'}

for idx, metric in enumerate(["R10", "N10"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Margin[df_Margin['Data'] == data_name]
        axes[0][idx].plot(data['Margin'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[0][idx].tick_params(axis='both', labelsize=14)
    axes[0][idx].set_xlabel('m', fontdict={'family': 'Arial', 'size': 22})
    axes[0][idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})
for idx, metric in enumerate(["R20", "N20"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Margin[df_Margin['Data'] == data_name]
        axes[1][idx].plot(data['Margin'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[1][idx].tick_params(axis='both', labelsize=14)
    axes[1][idx].set_xlabel('m', fontdict={'family': 'Arial', 'size': 22})
    axes[1][idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})

for idx, metric in enumerate(["R10", "N10"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_T[df_T['Data'] == data_name]
        axes[0][2+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[0][2+idx].set_xticks([1, 2, 3, 4, 5], ['0.05', '0.1', '0.20', '0.50', '1.00'])
    axes[0][2+idx].tick_params(axis='both', labelsize=14)
    axes[0][2+idx].set_xlabel(r'$\tau$', fontdict={'family': 'Arial', 'size': 22})
    axes[0][2+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})
for idx, metric in enumerate(["R20", "N20"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_T[df_T['Data'] == data_name]
        axes[1][2+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[1][2+idx].set_xticks([1, 2, 3, 4, 5], ['0.05', '0.1', '0.20', '0.50', '1.00'])
    axes[1][2+idx].tick_params(axis='both', labelsize=14)
    axes[1][2+idx].set_xlabel(r'$\tau$', fontdict={'family': 'Arial', 'size': 22})
    axes[1][2+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})

for idx, metric in enumerate(["R10", "N10"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Reg[df_Reg['Data'] == data_name]
        axes[0][4+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[0][4+idx].set_xticks([1, 2, 3, 4, 5], ['0.001', '0.005', '0.010', '0.050', '0.100'])
    axes[0][4+idx].tick_params(axis='both', labelsize=14)
    axes[0][4+idx].set_xlabel(r'$\alpha$', fontdict={'family': 'Arial', 'size': 22})
    axes[0][4+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})
for idx, metric in enumerate(["R20", "N20"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Reg[df_Reg['Data'] == data_name]
        axes[1][4+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[1][4+idx].set_xticks([1, 2, 3, 4, 5], ['0.001', '0.005', '0.010', '0.050', '0.100'])
    axes[1][4+idx].tick_params(axis='both', labelsize=14)
    axes[1][4+idx].set_xlabel(r'$\alpha$', fontdict={'family': 'Arial', 'size': 22})
    axes[1][4+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})

for idx, metric in enumerate(["R10", "N10"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Ratio[df_Ratio['Data'] == data_name]
        axes[0][6+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[0][6+idx].set_xticks([1, 2, 3, 4, 5], ['0.00', '0.05', '0.10', '0.15', '0.20'])
    axes[0][6+idx].tick_params(axis='both', labelsize=14)
    axes[0][6+idx].set_xlabel('r', fontdict={'family': 'Arial', 'size': 22})
    axes[0][6+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})
for idx, metric in enumerate(["R20", "N20"]):
    for idx1, data_name in enumerate(["Amazon-CD", "Amazon-Book", "Yelp"]):
        data = df_Ratio[df_Ratio['Data'] == data_name]
        axes[1][6+idx].plot(data['X'], data[metric] * 100, marker='o', label=f'{data_name}')
    axes[1][6+idx].set_xticks([1, 2, 3, 4, 5], ['0.00', '0.05', '0.10', '0.15', '0.20'])
    axes[1][6+idx].tick_params(axis='both', labelsize=14)
    axes[1][6+idx].set_xlabel('r', fontdict={'family': 'Arial', 'size': 22})
    axes[1][6+idx].set_ylabel(metric_map[metric], fontdict={'family': 'Arial', 'size': 22})

handles, _ = axes[0][0].get_legend_handles_labels()
plt.tight_layout()
fig.legend(handles=handles, loc='lower center', prop={'family': 'Arial', 'size': 22}, bbox_to_anchor=(0.5, -0.08), ncol=3)
plt.autoscale()
plt.savefig('Fig/Hype.svg', transparent=True, bbox_inches='tight', format='svg')
