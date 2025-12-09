Ashes Cricket Data Pipeline
Project Overview

This project is a complete data pipeline for analyzing Ashes cricket matches between Australia and England. It extracts, transforms, and visualizes historical match data, providing insights into team performance over seasons.

The project includes:

Data extraction: Reading match data.

Data transformation: Cleaning and organizing into structured tables.

Analytics: Calculating team performance metrics and seasonal statistics.

Visualization: Generating charts to explore team wins and margins.

Dashboard: Interactive Streamlit app to explore results visually.

Project Structure
ashes pipline/
│
├─ data/
│   ├─ raw/                # Original raw match data files
│   └─ processed/          # Transformed CSVs for analysis
│       ├─ matches.csv
│       ├─ teams.csv
│       ├─ team_performance.csv
│       ├─ team_performance_by_season.csv
│       ├─ team_margin_stats.csv
│       └─ top_wins_per_season.csv
│
├─ scripts/
│   ├─ transform_data.py           # Create Teams & Team Performance tables
│   ├─ season_performance.py       # Season-wise performance calculation
│   ├─ full_pipeline.py            # Runs all data transformations
│   ├─ full_pipeline_analytics.py  # Adds analytics and advanced stats
│   ├─ visualize_ashes.py          # Generates charts and figures
│   └─ ashes_dashboard.py          # Streamlit interactive dashboard
│
├─ figures/                        # Optional folder for charts/images
├─ README.md
└─ requirements.txt

Data Pipeline Steps

Transform Data

python scripts/transform_data.py


Creates teams and team_performance tables.

Calculate Season-wise Performance

python scripts/season_performance.py


Creates team_performance_by_season.csv.

Run Full Pipeline

python scripts/full_pipeline.py


Combines all transformations and saves processed CSVs.

Full Pipeline with Analytics

python scripts/full_pipeline_analytics.py


Adds advanced analytics like team margin statistics and top wins per season.

Generate Visualizations

python scripts/visualize_ashes.py


Generates charts for wins, season-wise performance, and margins.

Run Interactive Dashboard

python -m streamlit run scripts/ashes_dashboard.py


Opens a Streamlit dashboard to explore the Ashes data interactively.

Key Tables & Outputs
Table	Description
matches.csv	All historical matches with teams, winner, margin, date, and venue.
teams.csv	List of teams (Australia & England).
team_performance.csv	Total wins per team.
team_performance_by_season.csv	Wins per team per season.
team_margin_stats.csv	Average and max winning margins per team.
top_wins_per_season.csv	Teams with the most wins in each season.
Visualizations

Total wins per team.

Season-wise team performance.

Team margin statistics.

Charts are saved in the figures/ folder by visualize_ashes.py.

Requirements

Install the required Python packages:

pip install -r requirements.txt


Key packages used:

pandas

numpy

seaborn

matplotlib

streamlit

How to Run

Run the full pipeline:

python scripts/full_pipeline_analytics.py


Generate visualizations:

python scripts/visualize_ashes.py


Launch the interactive dashboard:

python -m streamlit run scripts/ashes_dashboard.py

Pipeline Diagram

Shows the flow from raw data → processed tables → analytics → visualizations → dashboard.

Author

Adam Tuscano







🏏 Ashes Cricket Analysis Pipeline






Overview

This project analyzes historical Ashes cricket matches (Australia vs England) using a complete data pipeline.
From raw match data to interactive dashboards, you can explore team performances, season-wise wins, and match statistics.

Pipeline
Raw Match Data
      │
      ▼
Transform Data (transform_data.py)
      │
      ▼
Full Pipeline (full_pipeline.py)
      │
      ▼
Analytics (full_pipeline_analytics.py / season_performance.py)
      │
      ▼
Visualizations (visualize_ashes.py)
      │
      ▼
Interactive Dashboard (ashes_dashboard.py)

Features

Compute overall team performance and season-wise wins.

Calculate team margin statistics and top wins per season.

Generate visualizations using Matplotlib & Seaborn.

Launch an interactive Streamlit dashboard to explore the data dynamically.

Installation

Clone the repository and install dependencies:

git clone <your-repo-url>
cd ashes-pipeline
pip install -r requirements.txt

Usage

Run the full data pipeline:

python scripts/full_pipeline.py
python scripts/full_pipeline_analytics.py


Generate visualizations:

python scripts/visualize_ashes.py


Launch interactive dashboard:

python -m streamlit run scripts/ashes_dashboard.py

Folder Structure
ashes-pipeline/
│
├─ data/
│   ├─ raw/                # Raw match data
│   └─ processed/          # Processed CSVs
│
├─ scripts/
│   ├─ transform_data.py
│   ├─ full_pipeline.py
│   ├─ full_pipeline_analytics.py
│   ├─ season_performance.py
│   ├─ visualize_ashes.py
│   └─ ashes_dashboard.py
│
└─ README.md