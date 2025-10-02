# Model Maker

3D model generation using Gaussian Splatting.

## Structure

```
data/
  input/        → Capture video/images
  output/       → Export results
src/
  gaussian/     → Generate Gaussian splats
  segmentation/ → Segment objects
  unifier/      → Combine & manipulate
```

## Setup

```bash
source .venv/bin/activate
```

## Quick Start

```bash
# 1. Place video in data/input/
cp your_video.mp4 data/input/

# 2. Run pipeline
python run.py

# Output will be in data/gaussian_output/
```

## Individual Steps

```bash
python data/input/main.py        # Extract frames
python src/gaussian/main.py      # Generate Gaussian
python src/segmentation/main.py  # Segment objects
python src/unifier/main.py       # Combine & manipulate
python data/output/main.py       # Export results
```

## Dependencies

Already installed in `.venv/`
- PyTorch
- Open3D
- OpenCV
- Transformers

Done.
