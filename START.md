# 🎯 Model Maker - Ultra Simple Structure

## What You Have

**2 main folders. 5 files. That's it.**

```
data/
  input/        → main.py (capture video/images)
  output/       → main.py (export results)
src/
  gaussian/     → main.py (generate Gaussians)
  segmentation/ → main.py (segment objects)
  unifier/      → main.py (combine & manipulate)
```

## Your Workflow

1. **data/input/** - Record the space
2. **src/gaussian/** - Render it as Gaussians
3. **src/segmentation/** - Find the objects
4. **src/unifier/** - Combine and manipulate
5. **data/output/** - Save the result

## Start Coding

```bash
# Activate environment
source .venv/bin/activate

# Open any file and start
code data/input/main.py
code src/gaussian/main.py
code src/segmentation/main.py
code src/unifier/main.py
code data/output/main.py
```

## Dependencies Already Installed

- PyTorch
- Open3D
- OpenCV
- Transformers
- NumPy
- Trimesh

## That's It

Clean separation: **data/** for I/O, **src/** for processing.

**Start with `data/input/main.py` and work your way through.**
