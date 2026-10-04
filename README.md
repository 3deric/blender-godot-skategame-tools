# Blender Godot Skategame

Blender tools for my Godot Skateboarding game. 

Will mainly be used to prepare the export of levels.

## Setup Export
Iterates through all meshes of the active collection.
Creates a new export collection or deletes and recreates it if it already exists.
Requires the following vertex groups:
- mesh
- pipe
- wall
- floor
- rails

For each rail a seperate mesh is getting created for the export.

