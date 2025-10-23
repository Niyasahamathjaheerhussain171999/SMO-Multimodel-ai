
import cv2
import numpy as np
from sklearn.cluster import KMeans
from collections import Counter
from ultralytics import YOLO
import torch
import os
import csv

print("--- Mission 4: Integrated Analysis Started ---")

# --- 1. SETUP ---
video_path = 'football_clip_hq.mp4'
model_path = 'best.pt'
output_csv_path = 'final_analysis_results.csv'

device_to_use = 0 if torch.cuda.is_available() else 'cpu'
print(f"Using device: {torch.cuda.get_device_name(0) if device_to_use == 0 else 'CPU'}")

yolo_model = YOLO(model_path)

# --- 2. Learn Team Colors (from team_classifier script) ---
print("\nLearning team colors from video sample...")
cap = cv2.VideoCapture(video_path)
jersey_crops = []
frame_count = 0
while cap.isOpened() and frame_count < 500:
    success, frame = cap.read()
    if not success:
        break
    if frame_count % 10 == 0:
        results = yolo_model.predict(frame, device=device_to_use, classes=[0, 2], verbose=False) # 0=player, 2=goalkeeper
        for box in results[0].boxes:
            x1, y1, x2, y2 = box.xyxy[0].cpu().numpy().astype(int)
            torso_y1 = y1 + int((y2 - y1) * 0.2); torso_y2 = y1 + int((y2 - y1) * 0.6)
            torso_crop = frame[torso_y1:torso_y2, x1:x2]
            if torso_crop.size > 0:
                jersey_crops.append(torso_crop)
    frame_count += 1
cap.release()

if not jersey_crops:
    print("Error: No players found to learn team colors.")
    exit()

all_pixels = np.concatenate([img.reshape(-1, 3) for img in jersey_crops])
kmeans = KMeans(n_clusters=2, n_init='auto', random_state=42).fit(all_pixels)
team_colors = kmeans.cluster_centers_.astype(int)
print(f"Learned Team Colors (RGB): Team 1={team_colors[0]}, Team 2={team_colors[1]}")

def get_team_name(player_color, team_colors):
    distances = np.linalg.norm(team_colors - player_color, axis=1)
    return f"Team {distances.argmin() + 1}"

# --- 3. Process Full Video for Tracking and Team Assignment ---
print("\nProcessing full video to generate final analysis...")
cap = cv2.VideoCapture(video_path)
frame_number = 0
all_results = []

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = yolo_model.track(frame, persist=True, device=device_to_use, classes=[0, 2], verbose=False)

    if results[0].boxes.id is not None:
        track_ids = results[0].boxes.id.cpu().numpy().astype(int)
        boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
        class_ids = results[0].boxes.cls.cpu().numpy().astype(int)

        for box, track_id, cls_id in zip(boxes, track_ids, class_ids):
            class_name = yolo_model.names[cls_id] # role is 'player' or 'goalkeeper'

            x1, y1, x2, y2 = box
            torso_y1 = y1 + int((y2 - y1) * 0.2); torso_y2 = y1 + int((y2 - y1) * 0.6)
            player_crop = frame[torso_y1:torso_y2, x1:x2]

            team_name = "Unknown"
            if player_crop.size > 0:
                dominant_color = np.mean(player_crop.reshape(-1, 3), axis=0)
                team_name = get_team_name(dominant_color, team_colors)

            center_x = (x1 + x2) // 2
            center_y = (y1 + y2) // 2
            all_results.append([frame_number, track_id, team_name, class_name, center_x, center_y])
    frame_number += 1
cap.release()

# --- 4. Save Final Results ---
print(f"\nSaving final results to {output_csv_path}...")
with open(output_csv_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['frame', 'track_id', 'team_name', 'role', 'x', 'y'])
    writer.writerows(all_results)

print("--- Integrated Analysis Complete! ---")
