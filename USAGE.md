# How to Use

## Step 1: Add Your Video

Place a video file in `data/input/`:
```bash
cp /path/to/your/video.mp4 data/input/
```

## Step 2: Run the Pipeline

```bash
source .venv/bin/activate
python run.py
```

This will:
1. Extract frames from your video → `data/input/frames/`
2. Generate Gaussian splat → `data/gaussian_output/gaussian_splat.ply`
3. Create preview mesh → `data/gaussian_output/mesh.ply`

## Step 3: View Results

The pipeline will automatically open a 3D viewer showing your Gaussian splat.

You can also open the files in:
- MeshLab
- CloudCompare
- Blender

## Output Files

- `data/input/frames/` - Extracted video frames
- `data/gaussian_output/gaussian_splat.ply` - Point cloud representation
- `data/gaussian_output/mesh.ply` - Mesh for easier viewing

## What It Does

1. **Extract Frames**: Samples frames from your video
2. **Create Point Cloud**: Builds 3D points from frame data
3. **Generate Gaussian**: Creates a Gaussian splat representation
4. **Save Output**: Exports as PLY files

Simple and ready to go!
