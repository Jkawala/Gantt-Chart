import csv
import matplotlib.pyplot as plt

# --------------------------------------------------
# 1. DEFINE THE RESEARCH WORK PACKAGES
# --------------------------------------------------

work_packages = [
    {
        "id": "WP1",
        "task": "Research Design",
        "description": "Finalise research questions and review plan",
        "deliverable": "Research Protocol",
        "start": 1,
        "duration": 1,
        "dependency": None
    },
    {
        "id": "WP2",
        "task": "Literature Search",
        "description": "Search academic databases and identify sources",
        "deliverable": "Initial Source Collection",
        "start": 1,
        "duration": 2,
        "dependency": "WP1"
    },
    {
        "id": "WP3",
        "task": "Screening",
        "description": "Screen and evaluate publications",
        "deliverable": "Selected Literature Set",
        "start": 3,
        "duration": 1,
        "dependency": "WP2"
    },
    {
        "id": "WP4",
        "task": "Evidence Extraction",
        "description": "Extract and organise relevant evidence",
        "deliverable": "Evidence Matrix",
        "start": 3,
        "duration": 2,
        "dependency": "WP3"
    },
    {
        "id": "WP5",
        "task": "Comparative Analysis",
        "description": "Conduct thematic and comparative analysis",
        "deliverable": "Analysis Findings",
        "start": 5,
        "duration": 2,
        "dependency": "WP4"
    },
    {
        "id": "WP6",
        "task": "Evaluation Framework",
        "description": "Develop integrated evaluation framework",
        "deliverable": "Proposed Framework",
        "start": 6,
        "duration": 1,
        "dependency": "WP5"
    },
    {
        "id": "WP7",
        "task": "Report Writing",
        "description": "Write and review research report",
        "deliverable": "Completed Research Report",
        "start": 7,
        "duration": 1,
        "dependency": "WP6"
    },
    {
        "id": "WP8",
        "task": "Final Review",
        "description": "Proofreading and presentation preparation",
        "deliverable": "Final Report and Presentation",
        "start": 8,
        "duration": 1,
        "dependency": "WP7"
    }
]

# --------------------------------------------------
# 2. CREATE THE WORK PACKAGE CSV FILE
# --------------------------------------------------

csv_file = "work_packages.csv"

with open(csv_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "Work Package",
        "Activity",
        "Description",
        "Deliverable",
        "Start Week",
        "Duration",
        "Dependency"
    ])

    for wp in work_packages:
        writer.writerow([
            wp["id"],
            wp["task"],
            wp["description"],
            wp["deliverable"],
            wp["start"],
            wp["duration"],
            wp["dependency"] or "None"
        ])

# --------------------------------------------------
# 3. CREATE THE GANTT CHART
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(12, 6))

colours = [
    "#1f77b4",
    "#ff7f0e",
    "#2ca02c",
    "#d62728",
    "#9467bd",
    "#8c564b",
    "#e377c2",
    "#7f7f7f"
]

for i, wp in enumerate(work_packages):

    ax.barh(
        y=i,
        width=wp["duration"],
        left=wp["start"] - 1,
        height=0.6,
        color=colours[i],
        edgecolor="black"
    )

    ax.text(
        wp["start"] - 1 + (wp["duration"] / 2),
        i,
        wp["id"],
        ha="center",
        va="center",
        color="white",
        fontweight="bold",
        fontsize=9
    )

# --------------------------------------------------
# 4. FORMAT THE CHART
# --------------------------------------------------

ax.set_yticks(range(len(work_packages)))
ax.set_yticklabels([wp["task"] for wp in work_packages])

ax.invert_yaxis()

weeks = range(8)

ax.set_xticks(weeks)
ax.set_xticklabels([f"Week {i}" for i in range(1, 9)])

ax.set_xlim(0, 8)

ax.set_xlabel("Timeline")
ax.set_ylabel("Research Activities")

ax.set_title(
    "Research Project Gantt Chart",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax.grid(
    axis="x",
    linestyle="--",
    alpha=0.4
)

ax.set_axisbelow(True)

plt.tight_layout()

# --------------------------------------------------
# 5. SAVE AND DISPLAY
# --------------------------------------------------

plt.savefig(
    "gantt_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("✓ Gantt chart created successfully.")
print(f"✓ CSV file saved as '{csv_file}'.")