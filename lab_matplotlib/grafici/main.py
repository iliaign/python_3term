from matplotlib import pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter


with open("data.dat") as file:
    lines = file.readlines()

frames = []
for line_number in range(0, len(lines), 2):
    x = list(map(float, lines[line_number].split()))
    y = list(map(float, lines[line_number + 1].split()))
    frames.append((x, y))

x_min = min(min(x) for x, y in frames)
x_max = max(max(x) for x, y in frames)
y_min = min(min(y) for x, y in frames)
y_max = max(max(y) for x, y in frames)

x_margin = (x_max - x_min) * 0.05
y_margin = (y_max - y_min) * 0.05

figure, axis = plt.subplots(figsize=(9, 6))
axis.set_xlim(x_min - x_margin, x_max + x_margin)
axis.set_ylim(y_min - y_margin, y_max + y_margin)
axis.set_xlabel("X")
axis.set_ylabel("Y")
axis.minorticks_on()
axis.grid(which="major", alpha=0.6)
axis.grid(which="minor", alpha=0.2)

line, = axis.plot([], [], marker="o", markersize=3)


def draw_frame(frame_number):
    x, y = frames[frame_number]
    line.set_data(x, y)
    axis.set_title(f"Кадр {frame_number + 1} из {len(frames)}")
    return line,


animation = FuncAnimation(
    figure,
    draw_frame,
    frames=len(frames),
    interval=400,
    repeat=True,
)
animation.save("process.gif", writer=PillowWriter(fps=2))
