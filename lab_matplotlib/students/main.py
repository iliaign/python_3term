import csv
from collections import defaultdict

from matplotlib import pyplot as plt


scores_by_teacher = defaultdict(list)
scores_by_group = defaultdict(list)

with open("students.csv", newline="") as file:
    reader = csv.reader(file, delimiter=";")
    for teacher, group, grade in reader:
        scores_by_teacher[teacher].append(int(grade))
        scores_by_group[group].append(int(grade))

grades = list(range(3, 11))


def draw_distribution(axis, scores, title, x_label):
    names = sorted(scores)
    bottom = [0] * len(names)

    for grade in grades:
        counts = [scores[name].count(grade) for name in names]
        axis.bar(names, counts, bottom=bottom, label=str(grade))
        bottom = [old + new for old, new in zip(bottom, counts)]

    axis.set_title(title)
    axis.set_xlabel(x_label)
    axis.set_ylabel("Количество студентов")
    axis.grid(axis="y", alpha=0.3)


figure, axes = plt.subplots(1, 2, figsize=(14, 6), sharey=True)
draw_distribution(axes[0], scores_by_teacher, "Распределение оценок по преподавателям", "Преподаватель")
draw_distribution(axes[1], scores_by_group, "Распределение оценок по группам", "Группа")
axes[1].legend(title="Оценка", bbox_to_anchor=(1.02, 1), loc="upper left")
figure.tight_layout()
figure.savefig("grades_distribution.png", bbox_inches="tight")

average_by_teacher = {
    teacher: sum(scores) / len(scores) for teacher, scores in scores_by_teacher.items()
}
average_by_group = {
    group: sum(scores) / len(scores) for group, scores in scores_by_group.items()
}

easiest_teacher = max(average_by_teacher, key=average_by_teacher.get)
strictest_teacher = min(average_by_teacher, key=average_by_teacher.get)
weakest_group = min(average_by_group, key=average_by_group.get)

print(f"Самый халявный преподаватель: {easiest_teacher} ({average_by_teacher[easiest_teacher]:.2f})")
print(f"Самый нехалявный преподаватель: {strictest_teacher} ({average_by_teacher[strictest_teacher]:.2f})")
print(f"Самая раздолбайская группа: {weakest_group} ({average_by_group[weakest_group]:.2f})")
