############################################################################
#   CC-BY-NC-ND-4.0 | © 2025 김성근(Kim, Seong-geun). All rights reserved.  #
############################################################################

bl_info = {
    "name": "WHL Package Manager",
    "author": "김성근(Kim Seong-geun)",
    "version": (1, 0, 0),
    "blender": (2, 80, 0),
    "description": "24.10.08 - 26.05.30",
    "location": "Blender > Edit > Blender Preferences > User Category",
    "category": "User",
}

import bpy # type: ignore
import subprocess
import sys
import os

addon_name = "wheels_package_manager"

class WHLPackageManager(bpy.types.Operator):
    """Manage .whl Packages"""
    bl_idname = "system.whl_package_manager"
    bl_label = "WHL Package Manager"
    bl_options = {'REGISTER', 'UNDO'}

    filepath: bpy.props.StringProperty(subtype='FILE_PATH') # type: ignore
    # Blender versions use different property names for the file-browser folder:
    # `directory` in older releases and `dirpath` in newer releases.
    directory: bpy.props.StringProperty(subtype='DIR_PATH', options={'HIDDEN'}) # type: ignore
    dirpath: bpy.props.StringProperty(subtype='DIR_PATH', options={'HIDDEN'}) # type: ignore
    filter_glob: bpy.props.StringProperty(default='*.whl', options={'HIDDEN'}) # type: ignore
    force_reinstall: bpy.props.BoolProperty(name="Force Reinstall", default=False) # type: ignore

    def execute(self, context):
        if self.filepath.lower().endswith('.whl'):
            result = self.install_whl(self.filepath, self.force_reinstall)
            if result:
                self.report({'INFO'}, "Package installed successfully!")
            else:
                self.report({'ERROR'}, "Failed to install the package.")
            return {'FINISHED'}
        else:
            self.report({'ERROR'}, "Invalid file type. Please select a .whl file.")
            return {'CANCELLED'}

    def install_whl(self, filepath, force_reinstall):
        """Install the .whl package using pip with an optional force reinstall."""
        python_executable = sys.executable
        install_command = [python_executable, "-m", "pip", "install", "--force-reinstall", filepath]
        try:
            result = subprocess.run(install_command, check=True, capture_output=True, text=True)
            return True
        except subprocess.CalledProcessError as e:
            pass
            return False

    def invoke(self, context, event):
        # Resolve the add-on's actual installed location. This avoids hard-coding
        # a Blender version folder or a Windows user name, and also supports
        # custom and portable add-on locations.
        addon_directory = os.path.dirname(os.path.realpath(__file__))
        library_directory = os.path.join(addon_directory, "lib")

        if not os.path.isdir(library_directory):
            self.report({'ERROR'}, f"Package library folder not found: {library_directory}")
            return {'CANCELLED'}

        # Pass the same target folder through both Blender file-browser APIs:
        # older Blender releases read `directory`; newer releases read `dirpath`.
        # Set filepath to the folder too (with a trailing separator), rather than
        # clearing it, so the browser cannot fall back to the Documents folder.
        initial_directory = os.path.normpath(library_directory) + os.sep
        self.filepath = initial_directory
        self.directory = initial_directory
        self.dirpath = initial_directory

        context.window_manager.fileselect_add(self)
        return {'RUNNING_MODAL'}

class WHLPackageManagerPreferences(bpy.types.AddonPreferences):
    bl_idname = __name__

    def draw(self, context):
        layout = self.layout
        box = layout.box()
        box.prop(context.window_manager, "force_reinstall", text="Force Reinstall")
        box.operator("system.whl_package_manager", text="Install .whl Package")

classes = (
    WHLPackageManagerPreferences,
    WHLPackageManager
)

def register():
    for cls in classes:
        bpy.utils.register_class(cls)
    bpy.types.WindowManager.force_reinstall = bpy.props.BoolProperty(
            name="Force Reinstall",
            default=True,
            description="Force reinstall the package"
        )

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
    del bpy.types.WindowManager.force_reinstall

if __name__ == "__main__":
    register()
