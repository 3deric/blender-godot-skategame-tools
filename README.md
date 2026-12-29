# Blender Godot Skategame

Blender tools for my Godot Skateboarding game. 

Will mainly be used to prepare the export of levels.

## Setup Export
Iterates through all meshes of the active collection.
Creates a new export collection or deletes and recreates it if it already exists.
Requires the following attributes per point:
- mesh
- pipe
- wall
- floor
- rail
- rail_pipe

It generates meshes with the following naming scheme

```
Halfpipe_mesh
Halfpipe_floor_colonly
Halfpipe_wall_colonly
Halfpipe_rail_01
Halfpipe_rail_02
...
```

For each rail a seperate mesh is getting created for the export.

