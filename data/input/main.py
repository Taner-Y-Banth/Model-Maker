"""
INPUT - Extract frames from video
"""
import cv2
import numpy as np
from pathlib import Path


def extract_frames(video_path, output_dir="data/input/frames", max_frames=3600):
    """Extract frames from video file (default: 3600 frames = 1 min @ 60fps)"""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise ValueError(f"Cannot open video: {video_path}")
    
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    interval = max(1, total_frames // max_frames)
    
    frames = []
    frame_idx = 0
    saved_count = 0
    
    print(f"Processing video: {video_path}")
    print(f"Total frames: {total_frames}, extracting every {interval} frames")
    
    while cap.isOpened() and saved_count < max_frames:
        ret, frame = cap.read()
        if not ret:
            break
            
        if frame_idx % interval == 0:
            frame_path = output_dir / f"frame_{saved_count:04d}.jpg"
            cv2.imwrite(str(frame_path), frame)
            frames.append(frame)
            saved_count += 1
            
        frame_idx += 1
    
    cap.release()
    print(f"Extracted {saved_count} frames to {output_dir}")
    
    return frames, output_dir


if __name__ == "__main__":
    # Example: process first video found in input folder
    input_folder = Path("data/input")
    video_files = list(input_folder.glob("*.mp4")) + list(input_folder.glob("*.mov"))
    
    if video_files:
        video_path = video_files[0]
        frames, frame_dir = extract_frames(video_path)
        print(f"Ready for Gaussian generation from {len(frames)} frames")
    else:
        print("No video files found in data/input/")
