
import torch
from ultralytics import YOLO
import cv2
import pandas as pd
import numpy as np
import os
import csv

print("--- Mission 4: Pass Detector Started ---")

# --- 1. SETUP ---
# Input files from your previous work
player_data_path = 'final_analysis_results.csv'
video_path = 'football_clip_hq.mp4'
# Output file for this mission
output_events_path = 'pass_events.csv'

# Check if required files exist
if not os.path.exists(player_data_path) or not os.path.exists(video_path):
    print(f"Error: Make sure '{player_data_path}' and '{video_path}' are present.")
    exit()

device_to_use = 0 if torch.cuda.is_available() else 'cpu'
print(f"Using device: {torch.cuda.get_device_name(0) if device_to_use == 0 else 'CPU'}")

yolo_model = YOLO('best.pt')

# --- 2. Load and Prepare Data ---
print(f"Loading player analysis data from {player_data_path}...")
player_data = pd.read_csv(player_data_path)

# --- 3. Process Video to Detect Passes ---
print("Starting video processing to detect passes...")
cap = cv2.VideoCapture(video_path)
frame_number = 0
current_possessor_id = None
pass_events = []

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = yolo_model.predict(frame, device=device_to_use, verbose=False)
    
    ball_location = None
    ball_class_id = [k for k, v in yolo_model.names.items() if v == 'ball'][0]
    for box in results[0].boxes:
        if int(box.cls) == ball_class_id:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            ball_location = np.array([(x1 + x2) // 2, (y1 + y2) // 2])
            break

    if ball_location is not None:
        players_in_frame = player_data[player_data['frame'] == frame_number]
        
        if not players_in_frame.empty:
            distances = np.linalg.norm(players_in_frame[['x', 'y']].values - ball_location, axis=1)
            closest_player_index = distances.argmin()
            player_in_possession = players_in_frame.iloc[closest_player_index]
            new_possessor_id = int(player_in_possession['track_id'])

            # --- PASS DETECTION LOGIC ---
            if current_possessor_id is not None and new_possessor_id != current_possessor_id:
                # Possession has changed. Let's see if it was a pass.
                passer_info = player_data[player_data['track_id'] == current_possessor_id].iloc[0]
                receiver_info = player_in_possession

                # Check if they are on the same team
                if passer_info['team_name'] == receiver_info['team_name']:
                    # It's a pass between teammates!
                    passer_coords = passer_info[['x', 'y']].values
                    receiver_coords = receiver_info[['x', 'y']].values
                    pass_distance = np.linalg.norm(passer_coords - receiver_coords)
                    
                    # Classify pass distance (example threshold: 150 pixels)
                    pass_type = "long" if pass_distance > 150 else "short"
                    
                    print(f"PASS DETECTED at Frame {frame_number}: From Player {current_possessor_id} to {new_possessor_id} ({pass_type})")
                    
                    # Log the event
                    pass_events.append([frame_number, 'pass', current_possessor_id, new_possessor_id, pass_type])

            current_possessor_id = new_possessor_id
        
    frame_number += 1

cap.release()

# --- 4. Save Final Pass Events ---
print(f"\nSaving pass events to {output_events_path}...")
with open(output_events_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['frame', 'event_type', 'passer_id', 'receiver_id', 'classification'])
    writer.writerows(pass_events)

print("--- Pass Detection Complete! ---")
