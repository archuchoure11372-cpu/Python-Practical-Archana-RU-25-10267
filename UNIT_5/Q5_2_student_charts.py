# Name: Archana Choure
# Roll No: RU-25-10267
# Unit: 5
# Question: 5.2

import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                    # window nahi kholega, seedha file save karega
import matplotlib.pyplot as plt

BASE = os.path.dirname(os.path.abspath(__file__))
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---------- STEP 1: 24 STUDENTS KA DATAFRAME ----------
np.random.seed(7)
names = [f"Student_{i:02d}" for i in range(1, 25)]
marks = np.random.randint(35, 100, size=(24, 5))
df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Name", names)

# ---------- STEP 2: TOTAL, PERCENTAGE, GRADE ----------
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5


def get_grade(p):
    if p >= 90:
        return "A"
    elif p >= 75:
        return "B"
    elif p >= 60:
        return "C"
    elif p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(get_grade)

subject_avg = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).dropna()

print(df.to_string(index=False))
print("\nSubject averages:\n", subject_avg.round(2))
print("\nGrade distribution:\n", grade_counts)

# ---------- CHART (a): BAR CHART ----------
fig, ax = plt.subplots(figsize=(9, 6))
colors = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
bars = ax.bar(subjects, subject_avg.values, color=colors, edgecolor="black")
for bar, val in zip(bars, subject_avg.values):
    ax.text(bar.get_x() + bar.get_width() / 2, val + 0.8, f"{val:.1f}",
            ha="center", fontweight="bold")                    # value labels
ax.set_title("Average Marks per Subject", fontsize=15, fontweight="bold")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(bars, subjects, title="Subjects")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "bar_chart.png"), dpi=300)
plt.close(fig)

# ---------- CHART (b): PIE CHART ----------
fig, ax = plt.subplots(figsize=(8, 8))
explode = [0.0] * len(grade_counts)
explode[grade_counts.values.argmax()] = 0.12                   # sabse bada slice bahar
pie_colors = ["#2ca02c", "#1f77b4", "#ff7f0e", "#9467bd", "#d62728"][:len(grade_counts)]
ax.pie(grade_counts.values, labels=grade_counts.index, autopct="%1.1f%%",
       startangle=90, explode=explode, colors=pie_colors, shadow=True)
ax.set_title("Grade Distribution", fontsize=15, fontweight="bold")
ax.legend(grade_counts.index, title="Grades", loc="best")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "pie_chart.png"), dpi=300)
plt.close(fig)

# ---------- CHART (c): HISTOGRAM ----------
fig, ax = plt.subplots(figsize=(9, 6))
ax.hist(df["Percentage"], bins=8, color="#4C72B0", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--",
           label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=15, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "histogram.png"), dpi=300)
plt.close(fig)

print("\nCharts saved in Unit_5: bar_chart.png, pie_chart.png, histogram.png")