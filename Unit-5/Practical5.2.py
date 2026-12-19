# Question: 5.2 - Multi-Chart Student Performance Report
# Gunjan_Rokade_10537

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
 
np.random.seed(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25
df = pd.DataFrame(np.random.randint(30, 100, size=(n, 5)), columns=subjects)
df.insert(0, "Student", [f"S{i:02d}" for i in range(1, n + 1)])
 
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / 5
 
 
def grade(p):
    if p >= 80: return "A"
    if p >= 70: return "B"
    if p >= 60: return "C"
    if p >= 50: return "D"
    return "F"
 
 
df["Grade"] = df["Percentage"].apply(grade)
avg = df[subjects].mean()
print(df.head())
print("\nSubject averages:\n", avg.round(2))
print("\nGrade counts:\n", df["Grade"].value_counts())
 
# ---- (a) Bar chart ----
colors = ["#e74c3c", "#3498db", "#2ecc71", "#f39c12", "#9b59b6"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(subjects, avg.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.5,
            f"{b.get_height():.1f}", ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subjects")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend()
fig.savefig("bar_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)
 
# ---- (b) Pie chart ----
counts = df["Grade"].value_counts()
explode = [0.1] + [0] * (len(counts) - 1)          # explode the top slice
fig, ax = plt.subplots(figsize=(6, 6))
ax.pie(counts.values, labels=counts.index, autopct="%1.1f%%", explode=explode,
       shadow=True, startangle=90, colors=plt.cm.Set3.colors)
ax.set_title("Grade Distribution")
ax.legend(counts.index, title="Grades", loc="best")
fig.savefig("pie_chart.png", dpi=300, bbox_inches="tight")
plt.close(fig)
 
# ---- (c) Histogram ----
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label="Mean")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend()
fig.savefig("histogram.png", dpi=300, bbox_inches="tight")
plt.close(fig)
 
print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
