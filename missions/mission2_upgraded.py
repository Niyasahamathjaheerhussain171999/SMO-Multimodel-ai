
import torch
from ultralytics import YOLO
import cv2
import easyocr
import csv
import yt_dlp
import os

print("--- Mission 2 (Upgraded) Started ---")

# --- 1. Setup ---
device_to_use = 0 if torch.cuda.is_available() else 'cpu'
print(f"Using device: {torch.cuda.get_device_name(0) if device_to_use == 0 else 'CPU'}")

# --- FIX: Define both the URL and the local file path ---
video_url = 'https://youtu.be/F39fpq0rF9U?si=0uQxXP85L90ff37U'
video_path = 'football_clip_hq.mp4' # The name of the file we will save locally
output_csv_path = 'tracking_results_upgraded.csv'
model_path = 'best.pt'

# --- FIX: Added the video download block ---
if not os.path.exists(video_path):
    print(f"\nDownloading video from {video_url}...")
    ydl_opts = {'format': 'best[ext=mp4]', 'outtmpl': video_path, 'quiet': True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([video_url])
        print(f"Video saved as {video_path}")
    except Exception as e:
        print(f"Error downloading video: {e}")
        exit()
else:
    print(f"Video '{video_path}' already exists. Skipping download.")

# --- Load Models ---
print("\nLoading AI Models...")
yolo_model = YOLO(model_path)
ocr_reader = easyocr.Reader(['en'])
print("Models loaded successfully.")

# --- 2. Video Processing ---
# This part now correctly opens the local video file
cap = cv2.VideoCapture(video_path)
if not cap.isOpened():
    print("Error: Could not open video.")
    exit()

all_results = []
frame_number = 0
print("\nStarting video processing with custom model...")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        break

    results = yolo_model.track(frame, persist=True, device=device_to_use, verbose=False)

    if results[0].boxes.id is not None:
        boxes = results[0].boxes.xyxy.cpu().numpy().astype(int)
        track_ids = results[0].boxes.id.cpu().numpy().astype(int)
        class_ids = results[0].boxes.cls.cpu().numpy().astype(int)

        for box, track_id, cls_id in zip(boxes, track_ids, class_ids):
            class_name = yolo_model.names[cls_id]

            if class_name == 'player' or class_name == 'goalkeeper':
                x1, y1, x2, y2 = box
                player_crop = frame[y1:y2, x1:x2]
                
                ocr_results = ocr_reader.readtext(player_crop, detail=0)
                jersey_guess = ""
                for text in ocr_results:
                    if text.isdigit() and len(text) <= 2:
                        jersey_guess = text
                        break

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2
                all_results.append([frame_number, track_id, jersey_guess, class_name, center_x, center_y])
    
    frame_number += 1

cap.release()

# --- 3. Save Results ---
print("\nVideo processing complete. Saving upgraded results to CSV...")
with open(output_csv_path, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['frame', 'track_id', 'jersey_guess', 'role', 'x', 'y'])
    writer.writerows(all_results)

print(f"Mission 2 Upgraded Complete! Data saved to {output_csv_path}")
