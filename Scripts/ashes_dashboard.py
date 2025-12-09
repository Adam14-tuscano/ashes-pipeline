import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Directories
PROCESSED_DIR = "data/processed/"

# Load data
matches = pd.read_csv(PROCESSED_DIR + "matches.csv")
teams = pd.read_csv(PROCESSED_DIR + "teams.csv")
team_perf = pd.read_csv(PROCESSED_DIR + "team_performance.csv")
season_perf = pd.read_csv(PROCESSED_DIR + "team_performance_by_season.csv")
margin_stats = pd.read_csv(PROCESSED_DIR + "team_margin_stats.csv")

st.title("Ashes Cricket Analytics Dashboard 🏏")

# ----------------- Team Wins -----------------
st.header("Total Wins per Team")
fig, ax = plt.subplots()
sns.barplot(data=team_perf, x="team_name", y="wins", palette="viridis", ax=ax)
st.pyplot(fig)

# ----------------- Season Wins -----------------
st.header("Wins per Team by Season")
fig, ax = plt.subplots(figsize=(12,6))
for team in season_perf['team_name'].unique():
    team_data = season_perf[season_perf['team_name'] == team]
    ax.plot(team_data['season'], team_data['wins'], marker='o', label=team)
ax.set_ylabel("Wins")
ax.set_xlabel("Season")
ax.set_xticklabels(season_perf['season'], rotation=45)
ax.legend()
st.pyplot(fig)

# ----------------- Average Margin -----------------
st.header("Average Margin per Team by Type")
fig, ax = plt.subplots()
sns.barplot(data=margin_stats, x="winner", y="average_margin", hue="margin_type", palette="Set2", ax=ax)
ax.set_ylabel("Average Margin")
ax.set_xlabel("Team")
st.pyplot(fig)
