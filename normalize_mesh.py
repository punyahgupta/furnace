import trimesh
import numpy as np

def print_layer(grid: np.ndarray, z_index: int) -> None: 
    


filename = input("STL file to normalize: ")
mesh = trimesh.load_mesh(filename)

print("Bounds: ", (mesh.bounds))

translation = mesh.bounds[0] * -1
mesh.apply_translation(translation)
print("Bounds: ", (mesh.bounds))
print("Extents: ", mesh.extents)

voxels = mesh.voxelized(pitch=1.0)
print("Grid dimensions:", voxels.matrix.shape)
print("Surface cells:", voxels.filled_count)

print("Voxel matrix [1,1,1] before filling: ", voxels.matrix[1,1,1])
voxels.fill()
print("Cells after filling the interior:", voxels.filled_count)
print("Voxel pitch: ", voxels.pitch)
print("Voxel translation: ", voxels.translation)
print("Voxel bounds: ", voxels.bounds)
print("Voxel matrix [1,1,1] after filling: ", voxels.matrix[1,1,1])

index_arr = np.array([[0,0,0],[1,1,1]])
print("Points of indices [0,0,0] and [1,1,1]: ", voxels.indices_to_points(index_arr))
