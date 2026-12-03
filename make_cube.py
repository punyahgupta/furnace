import trimesh

cube = trimesh.creation.box(extents=(2, 2, 2))
print("Triangles:", len(cube.faces))
print("Vertices:", len(cube.vertices))
cube.export("cube.stl")

box = trimesh.creation.box(extents=(2, 4, 6))
box.export("box.stl")