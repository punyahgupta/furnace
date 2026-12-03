import trimesh

filename = input("STL file to inspect: ")
mesh = trimesh.load_mesh(filename)
print("Vertices: ", len(mesh.vertices))
print("Faces: ", len(mesh.faces))
print("Bounds: ", (mesh.bounds))
print("Extents: ", (mesh.extents))
print("Watertight: ", mesh.is_watertight)