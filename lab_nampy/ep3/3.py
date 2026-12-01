import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

START_FILE = "data.txt"
GIF_FILE   = "result.gif"
C          = 0.1
N_STEPS    = 256
FPS        = 25
INTERVAL_MS = 40
YLIM       = (0, 10)


def load_initial_state(path: str) -> np.ndarray:
    return np.loadtxt(path)


def build_operator(n: int) -> np.ndarray:
    I = np.eye(n)
    return I - np.roll(I, 1, axis=1)


def simulate(u0: np.ndarray, c: float, steps: int) -> np.ndarray:
    A = build_operator(len(u0))
    history = np.empty((steps, len(u0)))
    history[0] = u0
    for k in range(1, steps):
        history[k] = history[k - 1] - c * A @ history[k - 1]
    return history


def make_animation(history: np.ndarray, save_path: str):
    fig, ax = plt.subplots()
    (line,) = ax.plot(history[0])
    ax.set_ylim(*YLIM)
    ax.grid()
    title = ax.set_title("n = 0")

    def update(i):
        line.set_ydata(history[i])
        title.set_text(f"n = {i}")
        return line, title

    anim = FuncAnimation(fig, update, frames=len(history), interval=INTERVAL_MS)
    anim.save(save_path, writer=PillowWriter(fps=FPS))
    plt.close(fig)


def main():
    u = load_initial_state(START_FILE)
    history = simulate(u, C, N_STEPS)
    make_animation(history, GIF_FILE)


if __name__ == "__main__":
    main()