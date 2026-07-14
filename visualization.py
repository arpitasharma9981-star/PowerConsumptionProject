import matplotlib.pyplot as plt
def plot(summary):
    plt.plot(summary.index,summary.values,marker='o')
    plt.title("Hourly Power Load Analysis")
    plt.xlabel("Hour");plt.ylabel("Average Load (kW)")
    plt.grid(True)
    plt.savefig("charts/hourly_load.png")
    plt.show()
