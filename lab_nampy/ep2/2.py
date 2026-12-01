import numpy as np
import matplotlib.pyplot as plt
import glob
import os

WINDOW = 10
DATA_DIR = "signals"
OUT_DIR = "signals_filtered"


def moving_average_causal(x, window=WINDOW):
    x = np.asarray(x, dtype=np.float64)
    n = x.size
    csum = np.concatenate(([0.0], np.cumsum(x)))

    idx = np.arange(n)
    start = np.maximum(0, idx - window + 1)
    window_sum = csum[idx + 1] - csum[start]
    window_len = idx - start + 1
    return window_sum / window_len


def process_file(path, out_dir):
    data = np.loadtxt(path)
    filtered = moving_average_causal(data, WINDOW)

    fig, axes = plt.subplots(1, 2, figsize=(10, 4))
    axes[0].plot(data, linewidth=0.7)
    axes[0].set_title("Сырой сигнал")
    axes[0].grid(alpha=0.3)

    axes[1].plot(filtered, linewidth=1.2)
    axes[1].set_title("После фильтра")
    axes[1].grid(alpha=0.3)

    fig.suptitle(os.path.basename(path))
    fig.tight_layout()

    name = os.path.splitext(os.path.basename(path))[0]
    out_png = os.path.join(out_dir, name + "_filtered.png")
    fig.savefig(out_png, dpi=120)
    plt.close(fig)
    print(f"{os.path.basename(path)}: N={data.size} -> {out_png}")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    files = sorted(glob.glob(os.path.join(DATA_DIR, "*")))
    files = [p for p in files if os.path.isfile(p)]
    for path in files:
        process_file(path, OUT_DIR)