import pandas as pd
import matplotlib.pyplot as plt

student_info = pd.read_excel("students_info.xlsx")
ejudge_results = pd.read_html("results_ejudge.html")[0]

missing_logins = student_info["login"].isna().sum()
student_info = student_info.dropna(subset=["login"])
merged_students = student_info.merge(ejudge_results, left_on="login", right_on="User")

avg_by_faculty = merged_students.groupby("group_faculty")["Solved"].mean()
avg_by_informatics = merged_students.groupby("group_out")["Solved"].mean()

fig, axes = plt.subplots(nrows=2, ncols=1, figsize=(9, 7))
for i, averages in enumerate([avg_by_faculty, avg_by_informatics]):
    axes[i].bar(averages.index.astype(str), averages.values)
    axes[i].set_title(
        ["Average solved per faculty group", "Average solved per informatics group"][i]
    )
    axes[i].set_ylabel("Average solved")
    axes[i].grid(True, axis="y")
    axes[i].set_axisbelow(True)
plt.subplots_adjust(hspace=0.8)
plt.show()

advanced_students = merged_students[(merged_students["G"] > 10) | (merged_students["H"] > 10)]
print("\nStudents with G > 10 or H > 10:")
print(advanced_students[["login", "group_faculty", "group_out", "G", "H"]].to_string(index=False))

print("\nNumber of students per group pair:")
print(advanced_students.groupby(["group_faculty", "group_out"]).size())
print("Total:", len(advanced_students))

print("\nEmpty rows in xlsx:", missing_logins)
print("Logins only in ejudge:", (~ejudge_results["User"].isin(student_info["login"])).sum())