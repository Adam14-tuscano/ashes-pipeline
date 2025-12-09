import pandas as pd
import os
import re

# --- Directories ---
RAW_DIR = "data/raw/"
PROCESSED_DIR = "data/processed/"
os.makedirs(PROCESSED_DIR, exist_ok=True)

# --- Step 1: Load raw data ---
file = "Ashes Match Data 1884-2019 - Sheet1.csv"
df = pd.read_csv(os.path.join(RAW_DIR, file))

# --- Standardize column names ---
df.columns = [col.strip().replace(' ', '_').lower() for col in df.columns]

# --- Step 2: Extract match start date ---
def extract_start_date(date_str):
    if pd.isna(date_str):
        return None
    match = re.search(r'([A-Za-z]+) (\d+)-?\d*, (\d{4})', date_str)
    if match:
        month, day, year = match.groups()
        return f"{month} {day}, {year}"
    return None

df['match_start_date'] = df['match_date'].apply(extract_start_date)
df['match_start_date'] = pd.to_datetime(df['match_start_date'], errors='coerce')

# --- Step 3: Save cleaned matches ---
matches_file = os.path.join(PROCESSED_DIR, "matches.csv")
df.to_csv(matches_file, index=False)
print(f"Matches table saved: {matches_file}")

# --- Step 4: Create Teams Table ---
teams = pd.Series(pd.concat([df['team_1'], df['team_2']]).unique(), name='team_name')
teams = teams.to_frame().sort_values('team_name').reset_index(drop=True)
teams_file = os.path.join(PROCESSED_DIR, "teams.csv")
teams.to_csv(teams_file, index=False)
print(f"Teams table saved: {teams_file}")

# --- Step 5: Team Performance ---
won_matches = df[df['winner'] != 'drawn']
team_wins = won_matches.groupby('winner').size().reset_index(name='wins')
team_wins = team_wins.rename(columns={'winner': 'team_name'})
team_performance = teams.merge(team_wins, on='team_name', how='left').fillna(0)
team_performance['wins'] = team_performance['wins'].astype(int)
team_perf_file = os.path.join(PROCESSED_DIR, "team_performance.csv")
team_performance.to_csv(team_perf_file, index=False)
print(f"Team performance table saved: {team_perf_file}")

# --- Step 6: Season-wise Performance ---
df['season'] = df['season'].astype(str)
season_perf = won_matches.groupby(['season', 'winner']).size().reset_index(name='wins')
season_perf = season_perf.rename(columns={'winner': 'team_name'})
all_seasons = df['season'].unique()
season_team_grid = pd.MultiIndex.from_product([all_seasons, teams['team_name']], names=['season', 'team_name'])
season_perf = season_perf.set_index(['season', 'team_name']).reindex(season_team_grid, fill_value=0).reset_index()
season_perf_file = os.path.join(PROCESSED_DIR, "team_performance_by_season.csv")
season_perf.to_csv(season_perf_file, index=False)
print(f"Season-wise team performance saved: {season_perf_file}")

# --- Step 7: Margin Analysis ---
# Extract numeric margin
def parse_margin(margin):
    if pd.isna(margin):
        return None, None
    if "wicket" in margin:
        num = int(re.search(r'\d+', margin).group())
        return 'wickets', num
    elif "run" in margin:
        num = int(re.search(r'\d+', margin).group())
        return 'runs', num
    else:
        return None, None

df[['margin_type', 'margin_value']] = df['margin'].apply(lambda x: pd.Series(parse_margin(x)))
margin_stats = df[df['margin_value'].notna()].groupby(['winner', 'margin_type']).agg(
    total_wins=('margin_value', 'count'),
    average_margin=('margin_value', 'mean'),
    max_margin=('margin_value', 'max')
).reset_index()
margin_stats_file = os.path.join(PROCESSED_DIR, "team_margin_stats.csv")
margin_stats.to_csv(margin_stats_file, index=False)
print(f"Team margin statistics saved: {margin_stats_file}")

# --- Step 8: Top Wins Per Season ---
top_wins_per_season = season_perf.loc[season_perf.groupby('season')['wins'].idxmax()].reset_index(drop=True)
top_wins_file = os.path.join(PROCESSED_DIR, "top_wins_per_season.csv")
top_wins_per_season.to_csv(top_wins_file, index=False)
print(f"Top wins per season saved: {top_wins_file}")
