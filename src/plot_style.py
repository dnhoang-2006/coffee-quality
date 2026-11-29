import matplotlib.pyplot as plt


def apply_style():
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update({"figure.figsize": (10, 5.6), "font.size": 13, "axes.titlesize": 15,
                         "axes.labelsize": 13, "savefig.dpi": 200, "savefig.bbox": "tight"})
