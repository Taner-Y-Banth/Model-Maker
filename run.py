#!/usr/bin/env python3
"""
Main pipeline runner for Model Maker
"""
import sys
from pathlib import Path

# Add project to path
sys.path.insert(0, str(Path(__file__).parent))

# Import modules
from data.input.main import extract_frames
from src.gaussian.main import generate_gaussian_splat


def run_pipeline(video_path):
    """Run the full pipeline: video -> frames -> Gaussian"""
    video_path = Path(video_path)
    
    if not video_path.exists():
        print(f"Error: Video file not found: {video_path}")
        return
    
    print("=" * 60)
    print("MODEL MAKER PIPELINE")
    print("=" * 60)
    
    # Step 1: Extract frames
    print("\n[1/2] Extracting frames from video...")
    frames, frames_dir = extract_frames(video_path)
    
    # Step 2: Generate Gaussian splat
    print("\n[2/2] Generating Gaussian splat...")
    pcd, output_path = generate_gaussian_splat(frames_dir)
    
    print("\n" + "=" * 60)
    print("PIPELINE COMPLETE!")
    print("=" * 60)
    print(f"Output: {output_path}")
    print(f"Point cloud: {len(pcd.points)} points")
    
    return pcd, output_path


if __name__ == "__main__":
    # Look for video in input folder
    input_folder = Path("data/input")
    video_files = list(input_folder.glob("*.mp4")) + list(input_folder.glob("*.mov"))
    
    if video_files:
        video_path = video_files[0]
        print(f"Found video: {video_path}")
        run_pipeline(video_path)
    else:
        print("No video files found in data/input/")
        print("Please place a .mp4 or .mov file in data/input/")
