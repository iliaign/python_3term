from matplotlib import pyplot as plt
import numpy as np


def read_points(filename: str) -> np.ndarray:
    with open(filename) as file:
        count = int(file.readline())
        points = [tuple(map(float, file.readline().split())) for _ in range(count)]

    return np.array(points)


def save_points(points: np.ndarray, data_file: str) -> None:
    fig, axis = plt.subplots(figsize=(8, 6))
    axis.scatter(points[:, 0], points[:, 1], s=40, edgecolors="black")
    axis.margins(0.1)
    axis.set_aspect("equal", adjustable="box")
    axis.set_xlabel("X")
    axis.set_ylabel("Y")
    axis.set_title(data_file)
    axis.grid(True, alpha=0.3)
    plt.savefig(data_file.replace(".dat", ".png"), bbox_inches="tight")
    plt.close(fig)


for number in range(1, 6):
    data_file = f"{number:03}.dat"
    save_points(read_points(data_file), data_file)
