import bpy
from ..functions import *


class OBJECT_OT_prepare_export_collection(bpy.types.Operator):
    '''Prepare all objects in the active collection for export'''
    bl_idname = 'object.prepare_export_collection'
    bl_label = 'Prepare Collection for Export'
    bl_options = {'REGISTER', 'UNDO'}
    
    COL_EXPORT     = 'export'
    COL_TEMP       = 'temp'
    GRP_RAILS      = 'rails'
    GRP_RAILS_PIPE = 'rails_pipe'
    GRP_FLOOR      = 'floor'
    GRP_WALL       = 'wall'
    GRP_PIPE       = 'pipe'
    GRP_MESH       = 'mesh'

    SFX_MESH       = 'mesh'
    SFX_RAILS      = 'rail'
    SFX_RAILS_PIPE = 'rail_pipe'
    SFX_WALL       = 'wall_colonly'
    SFX_FLOOR      = 'floor_colonly'
    SFX_PIPE       = 'pipe_colonly'

    def execute(self, context):
        col = context.collection
        col_export = reset_collection(self.COL_EXPORT)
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
            # duplicate the object, move it to the temporary collection and apply all modifiers
            # check if there are rails, mesh, wall, floor or pipe attributes on the meshes
            # generate a new mesh for each rail, the mesh, wall, floor and pipe attributes
            print(f'exporting {obj.name}')
            get_obj_rails(temp_obj, self.GRP_RAILS, output_name= src_name, output_suffix = self.SFX_RAILS, col_export= col_export)
            get_obj_rails(temp_obj, self.GRP_RAILS_PIPE, output_name= src_name, output_suffix = self.SFX_RAILS_PIPE, col_export= col_export)
            get_obj_mesh(temp_obj, self.GRP_MESH, output_name= src_name, output_suffix= self.SFX_MESH, col_export = col_export)
            get_obj_mesh(temp_obj, self.GRP_WALL, output_name= src_name, output_suffix= self.SFX_WALL, col_export = col_export)
            get_obj_mesh(temp_obj, self.GRP_FLOOR, output_name= src_name, output_suffix= self.SFX_FLOOR, col_export = col_export)
            get_obj_mesh(temp_obj, self.GRP_PIPE, output_name= src_name, output_suffix= self.SFX_PIPE, col_export = col_export)
        
        return {'FINISHED'}