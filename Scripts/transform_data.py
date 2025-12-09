import pandas as pd
import os

PROCESSED_DIR = "data/processed/"

# Load cleaned matches CSV
df = pd.read_csv(os.path.join(PROCESSED_DIR, "matches_with_dates.csv"))

# --- Create Teams Table ---
teams = pd.Series(pd.concat([df['team_1'], df['team_2']]).unique(), name='team_name')
teams = teams.to_frame().sort_values('team_name').reset_index(drop=True)

teams.to_csv(os.path.join(PROCESSED_DIR, "teams.csv"), index=False)
print("Teams table created:")
print(teams)

# --- Create Team Performance Table ---
# Only consider matches with a winner
won_matches = df[df['winner'] != 'drawn']

# Count wins per team
team_wins = won_matches.groupby('winner').size().reset_index(name='wins')
team_wins = team_wins.rename(columns={'winner': 'team_name'})

# Merge with teams to include teams with 0 wins
team_performance = teams.merge(team_wins, on='team_name', how='left').fillna(0)
team_performance['wins'] = team_performance['wins'].astype(int)

team_performance.to_csv(os.path.join(PROCESSED_DIR, "team_performance.csv"), index=False)
print("\nTeam performance table created:")
print(team_performance)




