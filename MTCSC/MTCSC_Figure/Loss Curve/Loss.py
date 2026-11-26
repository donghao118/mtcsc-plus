import re
import matplotlib.pyplot as plt


def get_data_hgcf(model_name, data_name, max_epoch):
    # Read the log file
    with open('log/{}-{}.txt'.format(model_name, data_name), 'r') as file:
        log_data = file.read()

    # Define regular expressions to extract information
    train_pattern = re.compile(r'Train:\s*(\d+)\s+([\d.]+)')
    test_pattern = re.compile(r'Test:\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)')

    # Initialize lists to store data
    train_losses = []
    test_results = []

    # Extract information from the log data
    train_matches = train_pattern.findall(log_data)
    test_matches = test_pattern.findall(log_data)

    # Process train data
    for match in train_matches:
        epoch, loss = map(float, match)
        epoch = int(epoch)
        if epoch in need_epoch:
            train_losses.append((epoch, loss))
        if 0 < max_epoch <= epoch:
            break

    # Process test data
    for match in test_matches:
        epoch, r10, r20, n10, n20 = map(float, match)
        epoch = int(epoch) - 1
        if epoch in need_epoch:
            test_results.append((epoch, r10, r20, n10, n20))
        if 0 < max_epoch <= epoch:
            break

    # Extract data for plotting
    epochs_train, losses = zip(*train_losses)
    epochs_test, r10, r20, n10, n20 = zip(*test_results)
    assert epochs_train == epochs_test
    return epochs_train, losses, r10, r20, n10, n20


def get_data(model_name, data_name, max_epoch):
    # Read the log file
    with open('log/{}-{}.txt'.format(model_name, data_name), 'r') as file:
        log_data = file.read()

    # Define regular expressions to extract information
    train_pattern = re.compile(r'Train:\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)')
    test_pattern = re.compile(r'Test:\s*(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)')

    # Initialize lists to store data
    train_losses = []
    test_results = []

    # Extract information from the log data
    train_matches = train_pattern.findall(log_data)
    test_matches = test_pattern.findall(log_data)

    # Process train data
    for match in train_matches:
        epoch, loss, loss_margin, loss_other = map(float, match)
        epoch = int(epoch)
        if epoch in need_epoch:
            train_losses.append((epoch, loss_margin))
        if 0 < max_epoch <= epoch:
            break

    # Process test data
    for match in test_matches:
        epoch, r10, r20, n10, n20 = map(float, match)
        epoch = int(epoch) - 1
        if epoch in need_epoch:
            test_results.append((epoch, r10, r20, n10, n20))
        if 0 < max_epoch <= epoch:
            break

    # Extract data for plotting
    epochs_train, losses = zip(*train_losses)
    epochs_test, r10, r20, n10, n20 = zip(*test_results)
    assert epochs_train == epochs_test
    return epochs_train, losses, r10, r20, n10, n20


model_names = ['HyperCL', 'HGCF']
data_names = ['Amazon-CD', 'Amazon-Book', 'Yelp']
max_epoch = 100
need_epoch = [1]
need_epoch.extend([i for i in range(5, 101, 5)])
handles = []

fig, axes = plt.subplots(1, 3, figsize=(15, 5))

for idx, data_name in enumerate(data_names):
    for i, model_name in enumerate(model_names):
        if model_name != 'HGCF':
            epoch, loss, r10, r20, n10, n20 = get_data(model_name, data_name, max_epoch)
        else:
            epoch, loss, r10, r20, n10, n20 = get_data_hgcf(model_name, data_name, max_epoch)
        axes[idx].plot(epoch, loss, label='{}'.format(model_name), linestyle='-', marker='o', markersize=8, linewidth=2,
                       zorder=3 - i)
    axes[idx].set_xticks([1, 20, 40, 60, 80, 100])
    axes[idx].tick_params(axis='both', labelsize=16)
    axes[idx].set_title(data_name, fontdict={'family': 'Arial', 'size': 22})
    axes[idx].set_xlabel('Epoch', fontdict={'family': 'Arial', 'size': 22})
    axes[idx].set_ylabel('Loss', fontdict={'family': 'Arial', 'size': 22})

    ax = axes[idx].twinx()
    for i, model_name in enumerate(model_names):
        if model_name != 'HGCF':
            epoch, loss, r10, r20, n10, n20 = get_data(model_name, data_name, max_epoch)
        else:
            epoch, loss, r10, r20, n10, n20 = get_data_hgcf(model_name, data_name, max_epoch)
        ax.plot(epoch, r20, label='{}'.format(model_name), linestyle='-', marker='^', markersize=8, linewidth=2,
                zorder=6 - i)
    ax.tick_params(axis='both', labelsize=16)
    ax.set_ylabel('Recall@20', fontdict={'family': 'Arial', 'size': 22})

    lines, labels = axes[idx].get_legend_handles_labels()
    lines2, labels2 = ax.get_legend_handles_labels()
    handles = lines + lines2

plt.tight_layout()
fig.legend(handles=handles, labels=['HyperCL Loss', 'w/o CL Loss', 'HyperCL Recall@20', 'w/o CL Recall@20'],
           loc='lower center',
           prop={'family': 'Arial', 'size': 22}, bbox_to_anchor=(0.5, -0.12), ncol=4)
plt.autoscale()
plt.savefig('fig/Loss.svg', transparent=False, bbox_inches='tight', format='svg')
