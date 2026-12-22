import matplotlib.pyplot as plt

sizes = [10, 1000, 100000]

linear = {
    "Stack search": [0.00000017, 0.00000447, 0.00052116],
    "Queue search": [0.00000037, 0.00001937, 0.00253123],
    "List add to end": [0.00000211, 0.00001407, 0.00250088],
}

constant = {
    "Stack push": [0.00000013, 0.00000006, 0.00000010],
    "Stack pop": [0.00000018, 0.00000008, 0.00000009],
    "Queue enqueue": [0.00000021, 0.000000015, 0.00000098],
    "Queue dequeue": [0.00000017, 0.00000011, 0.000000023],
    "List add to front": [0.00000018, 0.00000014, 0.00000023],
    "List remove first": [0.00000012, 0.00000016, 0.00000021],
}

colors = ["red", "blue", "green", "orange", "purple", "brown"]


def make_chart(data, title, filename, predict):
    plt.figure(figsize=(8, 5))
    for color, (name, times) in zip(colors, data.items()):
        plt.plot(sizes, times, marker="o", color=color, label=name + " (measured)")
        plt.plot(sizes, predict(times), linestyle="--", color=color, label=name + " (predicted)")
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("Number of items")
    plt.ylabel("Seconds per action")
    plt.title(title)
    plt.legend(fontsize=7)
    plt.tight_layout()
    plt.savefig(filename)
    plt.show()


# Predicted O(n): start from the 1,000 item result and scale with size
make_chart(linear, "O(n) actions: predicted vs measured", "linear_chart.png",
           lambda t: [t[1] * n / 1000 for n in sizes])

# Predicted O(1): hold the 1,000 item result flat
make_chart(constant, "O(1) actions: predicted vs measured", "constant_chart.png",
           lambda t: [t[1]] * 3)
    