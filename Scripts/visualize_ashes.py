import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Directories
PROCESSED_DIR = "data/processed/"
FIGURES_DIR = "data/figures/"
os.makedirs(FIGURES_DIR, exist_ok=True)

# Load team margin stats
margin_stats = pd.read_csv(os.path.join(PROCESSED_DIR, "team_margin_stats.csv"))

# Bar plot: Average Margin per Team by Margin Type
plt.figure(figsize=(10,6))
sns.barplot(
    data=margin_stats,
    x="winner",               # Use 'winner' instead of 'team_name'
    y="average_margin",
    hue="margin_type",
    palette="Set2"
)
plt.title("Average Margin per Team by Type")
plt.ylabel("Average Margin")
plt.xlabel("Team")
plt.tight_layout()
plt.savefig(os.path.join(FIGURES_DIR, "average_margin_per_team.png"))
plt.close()

