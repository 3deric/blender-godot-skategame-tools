import bpy
from ..functions import *


class OBJECT_OT_debug_meshes(bpy.types.Operator):
    """Clean up mesh data for export"""
    bl_idname = "object.debug_meshes"
    bl_label = "Debug Meshes"
    bl_options = {'REGISTER', 'UNDO'}

    COL_EXPORT     = 'export'
    COL_TEMP       = 'temp'
    GRP_RAILS      = 'rails'
    GRP_RAILS_PIPE = 'rails_pipe'
    GRP_FLOOR      = 'floor'
    GRP_WALL       = 'wall'
    GRP_PIPE       = 'pipe'
    GRP_MESH       = 'mesh'
        
    def execute(self, context):
        col = context.collection
        #col_export = reset_collection(self.COL_EXPORT)
        col_temp = reset_collection(self.COL_TEMP)
        
        bpy.ops.object.select_all(action='DESELECT')

        if not col:
            self.report({'WARNING'}, 'No active collection selected')
            return {'CANCELLED'}
        
        if col.name == self.COL_EXPORT:
            self.report({'WARNING'}, 'Export collection selected')
            return {'CANCELLED'}

              
        if col.name == self.COL_TEMP:
            self.report({'WARNING'}, 'Temp collection selected')
            return {'CANCELLED'}
        
        objs = get_objs_from_col(col)
        
        if not objs:
            self.report({'WARNING'}, 'No objects found in collection')
            return {'CANCELLED'}
           
        for obj in objs:
            src_name = obj.name
            # loop over all objs in the active collection
            temp_obj = obj.copy()
            temp_obj.data = temp_obj.data.copy()
            if col_temp:
                col_temp.objects.link(temp_obj)
                apply_modifiers(temp_obj)
            else:
                return
            print(f'debugging {obj.name}')
            debug_obj(temp_obj, self.GRP_MESH, src_name)
            debug_obj(temp_obj, self.GRP_FLOOR, src_name)
            debug_obj(temp_obj, self.GRP_WALL, src_name)
            debug_obj(temp_obj, self.GRP_RAILS, src_name)
            debug_obj(temp_obj, self.GRP_RAILS_PIPE, src_name)

        return {'FINISHED'}