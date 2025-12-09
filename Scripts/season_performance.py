import pandas as pd
import os

PROCESSED_DIR = "data/processed/"

# Load cleaned matches CSV
df = pd.read_csv(os.path.join(PROCESSED_DIR, "matches.csv"))

# Standardize season column (some have 1884/85 format)
df['season'] = df['season'].astype(str)

# Only consider matches with a winner
won_matches = df[df['winner'] != 'drawn']

# Count wins per season per team
season_perf = won_matches.groupby(['season', 'winner']).size().reset_index(name='wins')
season_perf = season_perf.rename(columns={'winner': 'team_name'})

# Ensure all teams appear for each season (fill 0 wins)
teams = pd.read_csv(os.path.join(PROCESSED_DIR, "teams.csv"))
all_seasons = df['season'].unique()

season_team_grid = pd.MultiIndex.from_product([all_seasons, teams['team_name']], names=['season', 'team_name'])
season_perf = season_perf.set_index(['season', 'team_name']).reindex(season_team_grid, fill_value=0).reset_index()

# Save season-wise performance
season_perf_file = os.path.join(PROCESSED_DIR, "team_performance_by_season.csv")
season_perf.to_csv(season_perf_file, index=False)

print(f"Season-wise team performance saved: {season_perf_file}")
print(season_perf.head(10))
