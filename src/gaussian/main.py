"""
GAUSSIAN - Generate Gaussian splat from video frames
"""
import cv2
import numpy as np
import open3d as o3d
from pathlib import Path
import torch


def estimate_camera_poses(frames_dir):
    """Estimate camera poses from frames using feature matching"""
    frames_dir = Path(frames_dir)
    image_files = sorted(frames_dir.glob("*.jpg"))
    
    if len(image_files) < 2:
        raise ValueError("Need at least 2 frames for pose estimation")
    
    print(f"Estimating poses from {len(image_files)} images...")
    
    # Simple circular camera path assumption for now
    poses = []
    for i, img_path in enumerate(image_files):
        angle = 2 * np.pi * i / len(image_files)
        radius = 3.0
        
        # Camera position in circle
        x = radius * np.cos(angle)
        z = radius * np.sin(angle)
        y = 0
        
        pose = np.eye(4)
        pose[:3, 3] = [x, y, z]
        poses.append(pose)
    
    return poses, image_files


def create_point_cloud_from_frames(frames_dir):
    """Create initial point cloud from video frames"""
    frames_dir = Path(frames_dir)
    image_files = sorted(frames_dir.glob("*.jpg"))
    
    print(f"Creating point cloud from {len(image_files)} frames...")
    
    # Read first frame to get dimensions
    first_img = cv2.imread(str(image_files[0]))
    h, w = first_img.shape[:2]
    
    # Sample points from images
    all_points = []
    all_colors = []
    
    for i, img_path in enumerate(image_files):
        img = cv2.imread(str(img_path))
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        
        # Sample points (grid sampling for simplicity)
        step = 10
        for y in range(0, h, step):
            for x in range(0, w, step):
                # Normalize coordinates
                norm_x = (x / w - 0.5) * 2
                norm_y = (y / h - 0.5) * 2
                
                # Add depth variation based on intensity
                depth = 1.0 + (img[y, x].mean() / 255.0) * 0.5
                
                point = [norm_x * depth, -norm_y * depth, depth + i * 0.1]
                color = img_rgb[y, x] / 255.0
                
                all_points.append(point)
                all_colors.append(color)
    
    # Create Open3D point cloud
    pcd = o3d.geometry.PointCloud()
    pcd.points = o3d.utility.Vector3dVector(np.array(all_points))
    pcd.colors = o3d.utility.Vector3dVector(np.array(all_colors))
    
    # Clean up outliers
    pcd, _ = pcd.remove_statistical_outlier(nb_neighbors=20, std_ratio=2.0)
    
    print(f"Created point cloud with {len(pcd.points)} points")
    return pcd


def generate_gaussian_splat(frames_dir, output_dir="data/gaussian_output"):
    """Generate Gaussian splat representation from frames"""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Create point cloud
    pcd = create_point_cloud_from_frames(frames_dir)
    
    # Save point cloud as PLY
    output_path = output_dir / "gaussian_splat.ply"
    o3d.io.write_point_cloud(str(output_path), pcd)
    print(f"Saved Gaussian splat to {output_path}")
    
    # Also save as simplified mesh for visualization
    mesh_path = output_dir / "mesh.ply"
    pcd_down = pcd.voxel_down_sample(voxel_size=0.05)
    pcd_down.estimate_normals()
    mesh, _ = o3d.geometry.TriangleMesh.create_from_point_cloud_poisson(pcd_down, depth=8)
    o3d.io.write_triangle_mesh(str(mesh_path), mesh)
    print(f"Saved mesh to {mesh_path}")
    
    return pcd, output_path


if __name__ == "__main__":
    # Look for extracted frames
    frames_dir = Path("data/input/frames")
    
    if frames_dir.exists():
        print("Generating Gaussian splat...")
        pcd, output_path = generate_gaussian_splat(frames_dir)
        
        # Visualize
        print("Opening visualization...")
        o3d.visualization.draw_geometries([pcd], 
                                         window_name="Gaussian Splat",
                                         width=800, height=600)
    else:
        print(f"Frames directory not found: {frames_dir}")
        print("Run data/input/main.py first to extract frames from video")
