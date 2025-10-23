
import pandas as pd
import os

print("--- Mission 5: Coach's Summary Started ---")

# --- 1. SETUP ---
# Input files from your previous missions
events_path = 'pass_events.csv'
roster_path = 'team_roster.csv'

# Check if required files exist
if not os.path.exists(events_path) or not os.path.exists(roster_path):
    print(f"Error: Make sure '{events_path}' and '{roster_path}' are present.")
    exit()

# --- 2. Load and Merge Data ---
print("Loading and merging data...")
events_df = pd.read_csv(events_path)
roster_df = pd.read_csv(roster_path)

# --- 3. Aggregate the Stats ---
print("Aggregating player pass statistics...")
# We group by the passer's ID and the pass classification (short/long)
pass_counts = events_df.groupby(['passer_id', 'classification']).size().reset_index(name='count')

# --- 4. Generate the Final Summary ---
print("\n--- COACH'S RESULT ---")
print("Player Pass Summary:")

# Get a list of all unique player IDs that made a pass
unique_passers = pass_counts['passer_id'].unique()

for player_id in sorted(unique_passers):
    # Get the team name for the current player from the roster
    team_name_info = roster_df[roster_df['track_id'] == player_id]
    team_name = team_name_info['team_name'].iloc[0] if not team_name_info.empty else "Unknown Team"

    # Get the stats for this specific player
    player_stats = pass_counts[pass_counts['passer_id'] == player_id]
    
    # Find the count for short and long passes
    short_passes = player_stats[player_stats['classification'] == 'short']['count'].sum()
    long_passes = player_stats[player_stats['classification'] == 'long']['count'].sum()
    
    print(f"- Player #{player_id} ({team_name}): Short Passes - {short_passes}, Long Passes - {long_passes}")

print("\n--- Mission 5 Complete! ---")
