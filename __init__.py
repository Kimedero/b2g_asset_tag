bl_info = {
    "name": "Asset Tag",
    "author": "Kimedero",
    "version": (0, 0, 1),
    "blender": (3, 0, 0),
    # "location": "View3D > Sidebar > My Tab 2",
    "description": "A pipeline to tag meshes before export into Godot",
    "category": "3D View",
}

import bpy

# The Set Mesh Asset Tag button
class WM_OT_set_mesh_asset_tag(bpy.types.Operator):
    bl_idname = "wm.set_mesh_asset_tag"
    bl_label = "Set Mesh Asset Tag"

    def execute(self, context):
        scene = context.scene
        mesh_type = scene.asset_type

        selected_objects = bpy.context.selected_objects

        if mesh_type == 'NONE':
            process_mesh_reset(selected_objects, scene)
        elif mesh_type == 'BUILDING':
            process_building(selected_objects, scene)
        elif mesh_type == 'WALL':
            process_wall(selected_objects, scene)
        elif mesh_type == 'ROAD':
            process_road(selected_objects, scene)
        elif mesh_type == 'CUSTOM':
            process_custom(selected_objects, scene)

        return {'FINISHED'}


class VIEW3D_PT_asset_tag_main_panel(bpy.types.Panel):
    bl_label = "Asset Tag Main Panel"
    bl_idname = "VIEW3D_PT_asset_tag_main_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Asset Tag"

    def draw(self, context):
        layout = self.layout
        scene = context.scene

        layout.prop(scene, "asset_type", text="Body type:")        
    
        layout.separator()

        if scene.asset_type == 'CUSTOM':
            layout.prop(scene, "custom_string")

            layout.separator()

        layout.operator("wm.set_mesh_asset_tag")

        layout.separator()


def process_mesh_reset(selected_objects, scene):
    for obj in selected_objects:
        delete_all_custom_properties(obj)

        print(f"Mesh reset for '{obj.name}'! - {scene.asset_type}")


def process_building(selected_objects, scene):
    for obj in selected_objects:
        delete_all_custom_properties(obj)

        if obj.type == 'MESH':
            create_custom_property(obj, "is_building", True)

        print(f"Processing '{obj.name}' as building! -> {scene.asset_type}")


def process_wall(selected_objects, scene):
    for obj in selected_objects:
        delete_all_custom_properties(obj)

        if obj.type == 'MESH':
            create_custom_property(obj, "is_wall", True)

        print(f"Processing '{obj.name}' as wall! -> {scene.asset_type}")


def process_road(selected_objects, scene):
    for obj in selected_objects:
        delete_all_custom_properties(obj)

        if obj.type == 'MESH':
            create_custom_property(obj, "is_road", True)

        print(f"Processing '{obj.name}' as road body! -> {scene.asset_type}")


def process_custom(selected_objects, scene):
    for obj in selected_objects:
        delete_all_custom_properties(obj)

        if obj.type == 'MESH':
            create_custom_property(obj, "is_custom", True)
            
            custom_string = scene.custom_string
            create_custom_property(obj, "custom_string", custom_string)

        print(f"Processing '{obj.name}' as area 3d! -> {scene.asset_type}")


# creating a new custom property for a selected object
def create_custom_property(object, property_name, property_value):
    object[property_name] = property_value


def delete_all_custom_properties(object):
    for key in list(object.keys()):
        del object[key]


def register_properties():
    # we create a new property in scenes
    bpy.types.Scene.asset_type = bpy.props.EnumProperty(
        items=[
            ('NONE', "None", ""),
            (None),
            ('BUILDING', "Building", ""),
            ('WALL', "Wall", ""),
            ('ROAD', "Road", ""),
            (None),
            ('CUSTOM', "Custom", ""),
        ],
        name="Asset Type",
        description="Select the type of asset for the selected mesh",
        default='CUSTOM',
    )

    # Custom properties and toggles
    bpy.types.Scene.custom_string = bpy.props.StringProperty(
        name="CustomString",
        default="",
    )
    
    


def unregister_properties():
    props = [
        "asset_type",
        "custom_string"
    ]
    for p in props:
        delattr(bpy.types.Scene, p)


classes = (
    WM_OT_set_mesh_asset_tag,
    VIEW3D_PT_asset_tag_main_panel,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    register_properties()


def unregister():
    unregister_properties()
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
