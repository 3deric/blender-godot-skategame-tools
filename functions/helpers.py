import bpy
import bmesh

def apply_modifiers(obj):
    with bpy.context.temp_override(object = obj):
        for modifier in obj.modifiers:
            print(f'applied modifier {modifier.name} on {obj.name}')
            try:
                bpy.ops.object.modifier_apply(modifier=modifier.name)
            except:
                break

def get_objs_from_col(col):
    objs = []
    objs.extend([obj for obj in col.objects if obj.type == 'MESH'])
    for child_col in col.children:
        objs.extend(get_objs_from_col(child_col))
    return objs

def vertex_overlap(vert1, vert2, threshold=0.001):
    distance = (vert1.co - vert2.co).length
    return distance < threshold

def get_closed(obj):
    if obj and obj.type == 'MESH':
        mesh = obj.data
        vertices = mesh.vertices

        if len(vertices) >= 2:
            first_vert = vertices[0]
            last_vert = vertices[-1]

            return vertex_overlap(first_vert, last_vert)
    return False

def get_obj_rails(obj, attribute_name, output_name, output_suffix, col_export):
    if obj.type != 'MESH':
        raise ValueError('Object must be a mesh')

    attr = obj.data.attributes.get(attribute_name)
    if not attr:
        return

    new_obj = obj.copy()
    new_obj.data = obj.data.copy()

    if col_export:
        col_export.objects.link(new_obj)

    attr = new_obj.data.attributes[attribute_name]

    bm = bmesh.new()
    bm.from_mesh(new_obj.data)
    bm.verts.ensure_lookup_table()

    bmesh.ops.delete(
        bm,
        geom=[v for v in bm.verts if not attr.data[v.index].value],
        context='VERTS'
    )

    bm.to_mesh(new_obj.data)
    bm.free()

    new_obj.select_set(True)
    bpy.context.view_layer.objects.active = new_obj
    bpy.ops.mesh.separate(type='LOOSE')

    for i, obj in enumerate(bpy.context.selected_objects, 1):
        obj.name = f'{output_name}_{output_suffix}_{i:02d}' + ('_Closed' if get_closed(obj) else '')

    bpy.ops.object.select_all(action='DESELECT')

def get_obj_mesh(obj, attribute_name, output_name, output_suffix, col_export):
    if obj.type != 'MESH':
        raise ValueError('Object must be a mesh')

    attr = obj.data.attributes.get(attribute_name)
    if not attr:
        return

    new_obj = obj.copy()
    new_obj.data = obj.data.copy()

    if col_export:
        col_export.objects.link(new_obj)

    attr = new_obj.data.attributes[attribute_name]

    bm = bmesh.new()
    bm.from_mesh(new_obj.data)
    bm.verts.ensure_lookup_table()

    bmesh.ops.delete(
        bm,
        geom=[v for v in bm.verts if not attr.data[v.index].value],
        context='VERTS'
    )

    bm.to_mesh(new_obj.data)
    bm.free()

    new_obj.name = f'{output_name}_{output_suffix}'

def reset_collection(col_name):
    col = bpy.data.collections.get(col_name)

    if col:
        # Delete all objects in the collection
        objects_to_delete = [obj for obj in col.objects]
        for obj_to_delete in objects_to_delete:
            bpy.data.objects.remove(obj_to_delete, do_unlink=True)

        bpy.data.collections.remove(col)

    col = bpy.data.collections.new(col_name)
    bpy.context.scene.collection.children.link(col)
    return col

def debug_obj(obj, attribute_name, src_name):
    if obj.type != 'MESH':
        raise ValueError('Object must be a mesh')
    attr = obj.data.attributes.get(attribute_name)
    if not attr:
        return
    print(f'{src_name} has attribute {attribute_name}')