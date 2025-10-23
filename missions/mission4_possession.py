
import torch
from ultralytics import YOLO
import cv2
import pandas as pd
import numpy as np
import os
import sys # <-- FIX 1: Import the 'sys' library

print("--- Mission 4: Ball Possession Started ---")

# --- 1. Setup ---
csv_path = 'tracking_results_upgraded.csv'
video_path = 'football_clip_hq.mp4'

if not os.path.exists(csv_path) or not os.path.exists(video_path):
    print(f"Error: Make sure '{csv_path}' and '{video_path}' are in the same folder.")
    sys.exit() # <-- FIX 2: Use sys.exit() instead of exit()

device_to_use = 0 if torch.cuda.is_available() else 'cpu'
print(f"Using device: {torch.cuda.get_device_name(0) if device_to_use == 0 else 'CPU'}")

yolo_model = YOLO('best.pt')

# --- 2. Load Player Tracking Data ---
print(f"Loading player tracking data from {csv_path}...")
player_data = pd.read_csv(csv_path)

# --- 3. Process the Video ---
print("Starting video processing to track ball possession...")
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("Error: Could not open video.")
    sys.exit() # <-- FIX 3: Use sys.exit() here as well

frame_number = 0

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
            ball_location = ((x1 + x2) // 2, (y1 + y2) // 2)
            break

    if ball_location:
        players_in_frame = player_data[player_data['frame'] == frame_number]
        
        if not players_in_frame.empty:
            distances = np.linalg.norm(
                players_in_frame[['x', 'y']].values - np.array(ball_location), axis=1
            )
            closest_player_index = distances.argmin()
            player_in_possession = players_in_frame.iloc[closest_player_index]
            possessing_track_id = int(player_in_possession['track_id'])
            
            print(f"Frame {frame_number}: Ball at {ball_location}. Player with possession is track_id: {possessing_track_id}.")
        
    frame_number += 1

cap.release()
print("\n--- Mission 4 Complete! ---")
