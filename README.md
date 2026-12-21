# CT Component Add-ons for Blender 3.6

![Blender_3D-v3.6](docs/UI_Reference_Images/blender_3d-v3.6.png)

A collection of 17 modular Blender add-ons for animation, armatures, collision utilities, image and material workflows, mesh editing, rigging, terrain processing, transforms, UV management, vertex groups, and viewport navigation. The collision component now includes the integrated Simple Collider Lite feature.

> **Target version:** Blender 3.6.0  
> **Component versions:** vary by component; CT Collision Tools is 1.1.0  
> **Package:** 17 component add-ons + 1 shared Python package

## Contents

- [Features](#features)
- [Download](#download)
- [Installation](#installation)
- [Finding the tools in Blender](#finding-the-tools-in-blender)
- [Documentation](#documentation)
- [Important safety notes](#important-safety-notes)
- [Compatibility and verification status](#compatibility-and-verification-status)
- [Package layout](#package-layout)
- [License](#license)

## Features

| Add-on | Main capabilities |
|---|---|
| **CT Animation Tools** | Timeline marker utilities, bone keyframe maintenance, NLA track ordering, and repeated local-rotation animation. |
| **CT Armature Tools** | Armature creation and conversion helpers, tread-mesh generation, bone-roll adjustment, bone transforms, and paired-bone operations. |
| **CT Collision Tools** | Random object-retention, bounding-box overlap resolution, and Simple Collider Lite for primitive/convex-decomposition collider creation and collider management. |
| **CT Image Manager Tools** | Batch image processing, image splitting, shared-image creation, terrain-material generation, and loaded-image management. |
| **CT Materials Tools** | Material creation and sharing, material-slot management, object selection by material state, and blended-material generation and cleanup. |
| **CT Mesh Tools** | Mesh repair and analysis utilities, UV helper meshes, naming, splitting and alignment, object utilities, activity boundaries, and curve-based geometry. |
| **CT Motion Trail Tools** | Interactive viewport motion trails for animated location, rotation, and scale, including path styling and keyframe controls. |
| **CT Properties Tools** | Mesh tags, custom-property search and replacement, indexing, metadata summaries, asset reports, coordinate transforms, naming, and export helpers. |
| **CT Replacement Tools** | Origin alignment and height-based model replacement using collections, with linked or duplicated replacement modes. |
| **CT Rigging Tools** | Rig-name conversion, controller/deform-bone mapping, constraint generation and influence controls, pole toggles, and IK or Damped Track helpers. |
| **CT System Tools** | Add-on enablement, memory and temporary-cache maintenance, collection/camera helpers, and object metadata display/export. |
| **CT Terrain Export Tools** | glTF export for selected terrain meshes, with embedded or separate textures and object- or collection-based workflows. |
| **CT Terrain Splitter Tools** | Terrain splitting along X, Y, and Z divisions, with coordinate labels and collection generation for tile workflows. |
| **CT Transforms Tools** | Randomized object transform offsets, safe mesh-data transform application, and local forward-axis remapping while preserving visible placement. |
| **CT UV Manager Tools** | UV-layer management, smart and grid unwrap helpers, UV-grid replacement, and scene-wide UV-map filtering and selection. |
| **CT Vertex Groups Tools** | Vertex-group naming, synchronization and cleanup, plus weight limiting and normalization helpers. |
| **CT Viewport Navigation Tools** | Unreal-style RMB mouse-look and keyboard flight navigation, with configurable movement keys, speed, acceleration, crosshair, and viewport HUD. |

## Download

Download the latest package from the repository's **Releases** page, or use the package included in this repository:

- **[Blender 3.6 add-on bundle](packages/ct_component_addons_blender36.zip)** — the install bundle containing all 17 component ZIP files and `ct_tools_shared.zip`.
- **[CT Collision Tools component ZIP](packages/ct_collision_tools.zip)** — updated component with Simple Collider Lite integrated.
- **[Complete English manual](docs/CT_Addons_Complete_English_Manual.pdf)** — overview and all 17 component guides in one PDF.
- **[Installation and overview guide](docs/00_CT_Addons_Installation_and_Overview.pdf)** — standalone installation and safety guide.
- **[Individual component manuals](docs/Individual_PDFs/)** — one PDF per add-on.

## Installation

The downloaded bundle is an **outer ZIP**. It contains individual add-on ZIP files plus a shared Python package. Do not install the outer ZIP directly in Blender.

### 1. Extract the bundle

`ct_component_addons_blender36`. You should see files similar to:

```text
ct_component_addons_blender36/
├── ct_animation_tools.zip
├── ct_armature_tools.zip
├── ct_collision_tools.zip
├── ct_image_manager_tools.zip
├── ct_materials_tools.zip
├── ct_mesh_tools.zip
├── ct_motion_trail_tools.zip
├── ct_properties_tools.zip
├── ct_replacement_tools.zip
├── ct_rigging_tools.zip
├── ct_system_tools.zip
├── ct_terrain_export_tools.zip
├── ct_terrain_splitter_tools.zip
├── ct_tools_shared.zip
├── ct_transforms_tools.zip
├── ct_uv_manager_tools.zip
├── ct_vertex_groups_tools.zip
└── ct_viewport_navigation_tools.zip
```

### 2. Install the shared package

Thirteen components import `ct_tools_shared`. Install this package before enabling those components:

1. Extract `ct_tools_shared.zip`.
2. Copy the resulting **`ct_tools_shared`** folder into Blender 3.6's user `scripts/addons` directory.
3. Confirm that the folder contains `__init__.py` directly, for example:

   ```text
   .../scripts/addons/ct_tools_shared/__init__.py
   ```

Do **not** install `ct_tools_shared.zip` as a normal user-facing add-on. It is an importable support package used by the components.

Components requiring `ct_tools_shared`:

- CT Animation Tools
- CT Armature Tools
- CT Collision Tools
- CT Image Manager Tools
- CT Materials Tools
- CT Mesh Tools
- CT Properties Tools
- CT Replacement Tools
- CT Rigging Tools
- CT System Tools
- CT Terrain Splitter Tools
- CT Transforms Tools
- CT UV Manager Tools

The following four components do not import `ct_tools_shared` in their package entry points:

- CT Motion Trail Tools
- CT Terrain Export Tools
- CT Vertex Groups Tools
- CT Viewport Navigation Tools

### 3. Install each component you want to use

For each component ZIP:

1. Open Blender 3.6.
2. Go to **Edit → Preferences → Add-ons**.
3. Choose **Install from Disk** (or the equivalent install control in the Add-ons preferences).
4. Select the individual file, for example `ct_mesh_tools.zip`.
5. Enable the installed add-on in the Add-ons list.
6. Repeat for each component you need.

Install only the components you intend to use. The shared package is not a substitute for the individual component ZIPs.

### 4. Restart Blender

Restart Blender after placing or updating `ct_tools_shared`, especially if an add-on reports an import error. If upgrading, remove or replace old copies so Blender does not load a stale duplicate.

## Finding the tools in Blender

1. Move the pointer over the **3D Viewport**.
2. Press **N** to open the Sidebar.
3. Select the **Custom** tab.
4. Open the panel for the installed CT component.

Some operators may require a particular object type, selection, mode, saved project, or scene setup. Refer to the matching component manual before running them.

**Viewport Navigation:** In the `Custom` tab, open `CT Viewport Navigation`. Hold RMB and move the mouse to look around; use WASD or the arrow keys to move, Q/E to move down/up, Shift/Ctrl to adjust movement pace, and the mouse wheel to change speed. Release RMB to stop. The optional Shift + Accent Grave shortcut toggles navigation.

**Simple Collider Lite:** It is part of **CT Collision Tools** (not a separate add-on). In the `Custom` tab, open `Simple Collider Lite` to create Box, Sphere, Cylinder, Capsule, Convex Hull, Mesh, or Auto Convex Decomposition colliders. Configure Per Object or Entire Selection scope, alignment, modifiers, parenting, output collection, and Unreal/Unity/Godot/Custom naming. The panel also provides Select, Show/Hide, Passive Rigid Body, To Mesh, and Delete Generated Colliders actions.

For engine-backed Auto Convex Decomposition, the component bundles V-HACD and CoACD Windows x64 wheels. After CT Collision Tools is enabled, the feature automatically copies them to the per-user Blender cache, installs them, and validates the Python API. The supplied V-HACD wheel requires CPython 3.10; the CoACD abi3 wheel requires Python 3.9 or newer. Other operating systems/architectures require matching wheels. Blender-native output modes (Single Convex Hull, Remesh + Decimate, Voxel Remesh + Decimate, and Planar + Decimate) bypass the external decomposition runtime.

**Upgrade note:** Disable and remove a separately installed `Simple Collider Lite 1.0.19` before enabling this integrated version. The standalone and integrated copies share Blender class and Scene-property identifiers and must not be active together.

## Documentation

The manuals are written in English and contain feature summaries, panel references, operation notes, and quick-start guidance.

| Document | Link |
|---|---|
| Complete English manual | [PDF](docs/CT_Addons_Complete_English_Manual.pdf) |
| Installation and overview | [PDF](docs/00_CT_Addons_Installation_and_Overview.pdf) |
| Animation Tools | [PDF](docs/Individual_PDFs/01_ct_animation_tools_manual.pdf) |
| Armature Tools | [PDF](docs/Individual_PDFs/02_ct_armature_tools_manual.pdf) |
| Collision Tools (including Simple Collider Lite) | [PDF](docs/Individual_PDFs/03_ct_collision_tools_manual.pdf) |
| Image Manager Tools | [PDF](docs/Individual_PDFs/04_ct_image_manager_tools_manual.pdf) |
| Materials Tools | [PDF](docs/Individual_PDFs/05_ct_materials_tools_manual.pdf) |
| Mesh Tools | [PDF](docs/Individual_PDFs/06_ct_mesh_tools_manual.pdf) |
| Motion Trail Tools | [PDF](docs/Individual_PDFs/07_ct_motion_trail_tools_manual.pdf) |
| Properties Tools | [PDF](docs/Individual_PDFs/08_ct_properties_tools_manual.pdf) |
| Replacement Tools | [PDF](docs/Individual_PDFs/09_ct_replacement_tools_manual.pdf) |
| Rigging Tools | [PDF](docs/Individual_PDFs/10_ct_rigging_tools_manual.pdf) |
| System Tools | [PDF](docs/Individual_PDFs/11_ct_system_tools_manual.pdf) |
| Terrain Export Tools | [PDF](docs/Individual_PDFs/12_ct_terrain_export_tools_manual.pdf) |
| Terrain Splitter Tools | [PDF](docs/Individual_PDFs/13_ct_terrain_splitter_tools_manual.pdf) |
| Transforms Tools | [PDF](docs/Individual_PDFs/14_ct_transforms_tools_manual.pdf) |
| UV Manager Tools | [PDF](docs/Individual_PDFs/15_ct_uv_manager_tools_manual.pdf) |
| Vertex Groups Tools | [PDF](docs/Individual_PDFs/16_ct_vertex_groups_tools_manual.pdf) |
| Viewport Navigation Tools | [PDF](docs/Individual_PDFs/17_ct_viewport_navigation_tools_manual.pdf) |

### UI reference example

The following image is a **source-based UI schematic**, reconstructed from the add-on panel code. It is not a live screenshot from Blender. All CT panels, including Viewport Navigation, use the shared **Custom** sidebar tab.

![CT Viewport Navigation panel reference schematic](docs/UI_Reference_Images/ct_viewport_navigation_tools_ui_reference.png)

### CT Collision Tools UI reference

The collision panel reference includes the original collision utilities and the integrated Simple Collider Lite section. This is a source-derived UI schematic, not a live Blender screenshot.

![CT Collision Tools and Simple Collider Lite panel schematic](docs/UI_Reference_Images/ct_collision_tools_ui_reference.png)

## Important safety notes

> Save a backup copy of your `.blend` project before using cleanup, deletion, replacement, export, or batch file/path operations. Test unfamiliar operations on a disposable copy first.

- **CT Collision Tools:** the random-retention operation removes selected mesh objects according to its keep ratio; it is not a polygon decimator. Collision Resolution moves objects based on overlapping bounding boxes. Simple Collider Lite creates generated collider objects; its Delete Generated Colliders control removes those tagged colliders. Save a backup before destructive use.
- **CT System Tools:** the `DELETE_ALL` action removes scene objects and purges orphan datablocks. The cache-cleanup action recursively removes Blender-prefixed folders under the operating-system temporary directory. Review the target and back up important data before using these controls.
- **CT Materials Tools:** project-wide blended-material cleanup and unused-material deletion may remove material datablocks.
- **CT Terrain Export Tools:** the next export operation removes the module's previous export temporary folder. Copy or move completed exports to a permanent location before starting another export.
- **CT Image Manager Tools:** `CRWL_IMG` requires the `.blend` file to be saved and changes external image paths to a `textures` folder. Optional image features may use Pillow, NumPy, or OpenCV when available.
- **CT System Tools launcher:** the component archive contains `RHCC.exe` under its `license` directory. The launcher starts this external Windows executable; run it only in an environment where you trust the file.

## Compatibility and verification status

- The add-on metadata in the supplied components targets **Blender 3.6.0**. Other Blender versions have not been established as supported by this package.
- The component Python sources were statically checked for syntax, and the ZIP contents were checked for archive integrity. The invalid `SHIELD` UI icon found in the Transforms component was changed to `LOCKED`. The Viewport Navigation component was checked for Python syntax and archive integrity. Simple Collider Lite is integrated into CT Collision Tools; its registration cleanup is ownership-aware, the wheel files are bundled with verified SHA-256 hashes, and its panel uses the shared Custom tab.
- **Blender runtime testing has not been completed.** This package has not been fully exercised inside a live Blender 3.6 session; successful installation, registration, UI drawing, and feature behavior should be verified in Blender with representative projects.
- The UI reference images in the manuals and this README are source-derived schematics, not real Blender screenshots.

Please report reproducible issues with the Blender version, the component name, the steps taken, and the complete error text.

## Package layout

```text
repository-root/
├── README.md
├── packages/
│   ├── ct_component_addons_blender36.zip
│   ├── ct_collision_tools.zip
│   └── ct_component_addons_blender36/
│       ├── ct_animation_tools.zip
│       ├── ...
│       └── ct_viewport_navigation_tools.zip
└── docs/
    ├── 00_CT_Addons_Installation_and_Overview.pdf
    ├── CT_Addons_Complete_English_Manual.pdf
    ├── Individual_PDFs/
    └── UI_Reference_Images/
```

Inside `ct_collision_tools.zip`, Simple Collider Lite is stored as `ct_collision_tools/features/builtin/simple_collider_lite/`, including its bundled `wheels/` directory and third-party license notices. It is registered as part of CT Collision Tools and appears in the same `Custom` sidebar tab.

## License

The supplied **CT System Tools** component contains a `CCL.txt` notice identifying the license as **Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 International (CC BY-NC-ND 4.0)** and attributing the work to Kim Seong-geun. See the license text distributed inside `ct_system_tools.zip` and the [official license](https://creativecommons.org/licenses/by-nc-nd/4.0/).

The supplied CT Viewport Navigation Tools component includes a separate GPL-3.0-or-later LICENSE file. Preserve it when redistributing that component.

The integrated Simple Collider Lite source metadata declares GPL-3.0-or-later; its license text is included inside the CT Collision Tools package. The bundled CoACD and vhacdx Python wheel packages include their MIT license texts, and the V-HACD implementation retains its BSD 3-Clause notice. See the license and notice files inside the nested `simple_collider_lite` feature folder.

The supplied bundle does not establish one clearly stated, package-wide license for all 17 components. Do not assume that the CT System Tools notice automatically applies to every other component. Obtain clarification from the project maintainer before modifying, relicensing, or commercially redistributing components.
