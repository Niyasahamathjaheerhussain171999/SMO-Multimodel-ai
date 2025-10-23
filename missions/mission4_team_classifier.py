
import cv2
import numpy as np
from sklearn.cluster import KMeans
from collections import Counter
from ultralytics import YOLO
import torch
import os
import csv

print("--- Mission 4: Smart Team Classifier Started ---")

# --- 1. SETUP ---
video_path = 'football_clip_hq.mp4' # Use your high-quality, continuous video
model_path = 'best.pt'
output_roster_path = 'team_roster.csv'

device_to_use = 0 if torch.cuda.is_available() else 'cpu'
print(f"Using device: {torch.cuda.get_device_name(0) if device_to_use == 0 else 'CPU'}")

yolo_model = YOLO(model_path)

# --- 2. Learn Team Colors ---
print("\nLearning team colors from video sample...")
cap = cv2.VideoCapture(video_path)
jersey_crops = []
frame_count = 0
while cap.isOpened() and frame_count < 500: # Sample first 500 frames
    success, frame = cap.read()
    if not success:
        break
    if frame_count % 10 == 0: # Process every 10th frame to be faster
        results = yolo_model.predict(frame, device=device_to_use, classes=[0, 2], verbose=False) # 0=player, 2=goalkeeper
        for box in results[0].boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            torso_y1 = y1 + int((y2 - y1) * 0.2)
            torso_y2 = y1 + int((y2 - y1) * 0.6)
            torso_crop = frame[torso_y1:torso_y2, x1:x2]
            if torso_crop.size > 0:
                jersey_crops.append(torso_crop)
    frame_count += 1
cap.release()
print(f"Collected {len(jersey_crops)} jersey samples.")

if not jersey_crops:
    print("Error: No players found in the first 500 frames. Cannot determine team colors.")
    exit()

all_pixels = np.concatenate([img.reshape(-1, 3) for img in jersey_crops])
kmeans = KMeans(n_clusters=2, n_init='auto', random_state=42).fit(all_pixels)
team_colors = kmeans.cluster_centers_.astype(int)
print(f"Learned Team Colors (RGB): Team 1={team_colors[0]}, Team 2={team_colors[1]}")

# --- 3. Assign Teams and Build Roster ---
print("\nProcessing full video to assign teams...")
def get_team_name(player_color, team_colors):
    distances = np.linalg.norm(team_colors - player_color, axis=1)
    return f"Team {distances.argmin() + 1}"

cap = cv2.VideoCapture(video_path)
player_team_guesses = {}
while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break
    results = yolo_model.track(frame, persist=True, device=device_to_use, classes=[0, 2], verbose=False)
    if results[0].boxes.id is not None:
        track_ids = results[0].boxes.id.cpu().numpy().astype(int)
        boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
        for box, track_id in zip(boxes, track_ids):
            x1, y1, x2, y2 = box
            torso_y1 = y1 + int((y2 - y1) * 0.2)
            torso_y2 = y1 + int((y2 - y1) * 0.6)
            player_crop = frame[torso_y1:torso_y2, x1:x2]
            if player_crop.size > 0:
                dominant_color = np.mean(player_crop.reshape(-1, 3), axis=0)
                team_name = get_team_name(dominant_color, team_colors)
                if track_id not in player_team_guesses:
                    player_team_guesses[track_id] = []
                player_team_guesses[track_id].append(team_name)
cap.release()

# --- 4. Finalize Roster with Majority Vote ---
print("\nFinalizing roster with a majority vote...")
final_roster = {}
for track_id, guesses in player_team_guesses.items():
    if guesses:
        final_roster[track_id] = Counter(guesses).most_common(1)[0][0]

# --- 5. SAVE THE ROSTER ---
print(f"Saving final roster to {output_roster_path}...")
with open(output_roster_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['track_id', 'team_name'])
    for track_id, team_name in sorted(final_roster.items()):
        writer.writerow([track_id, team_name])

print("--- Mission 4: Team Classifier Complete! ---")
