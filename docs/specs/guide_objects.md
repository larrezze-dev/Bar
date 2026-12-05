# Guide objects — functional spec (clean-room summary)

Source (RSTAB 9 online manual, summarised in our own words):
[Guide Objects](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003348) ·
[Coordinate Systems](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003347) ·
[Object Snaps](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003349) ·
[Clipping Planes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003350) ·
[Clipping Boxes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003351) ·
[Sections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006243) ·
[Point Clouds](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006242) ·
[Object Selections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003352) ·
[Groups of Object Selections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006041) ·
[Layers](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006234) ·
[Layer Groups](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006241) ·
[Dimensions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003353) ·
[Notes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003354) ·
[Guidelines](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003431) ·
[Building Grids](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003355) ·
[Visual Objects](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003428) ·
[Background Layers](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003429) ·
[Textures](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006040)

General: guide objects never enter the analysis. They support input (snapping, planes, grids), understanding (dimensions, notes) and evaluation (clipping, sections, selections). All are listed in the data navigator under "Guide Objects" and most carry an `active` flag.

## Coordinate systems (user-defined, UVW)
- Default and undeletable: "Global XYZ".
- Definition types (enum): `OffsetXYZ` (translated origin, axes parallel to global), `ThreePoints` (origin, point on +U axis, point in +UW plane), `TwoPointsAndAngle` (two points + rotation angle about that axis), `PointAndThreeAngles` (origin + three rotation angles about global axes; rotation sequence matters).
- Validation: the three points must not be collinear.
- Axes are named U, V, W; work planes UV, VW, UW become available when the CS is current.
- Independent of member local axes.
- Current CS is chosen from a combo in the CAD status toolbar; most dialogs (move, rotate, dimension, clipping...) take a CS reference plus a "new CS" shortcut.

## Object snaps
- An object-snap configuration has check boxes for snap types. Default ("Standard") profile: nodes, centres, grid points on.
- Snap types:
  - Nodes (free nodes and member end nodes)
  - Centres/centroids (member midpoint)
  - Intersections (crossing members without common node)
  - Perpendicular (foot of perpendicular onto a member)
  - Extension (on the infinite line of a member that was briefly hovered)
  - Parallel (end point making the new member parallel to a hovered reference member)
  - Tangent, circle quadrants (irrelevant for a frame program; RFEM legacy)
  - Parts: n equal divisions of a member, shown as fraction at cursor
  - Distance: absolute or relative distance d from member start and end
  - Snappable points only: forbid free placement in the work plane
  - Guideline intersections, background-layer line intersections, building-grid intersections
  - Contour section points: corners/edges/offsets on the rendered section outline near definition nodes (requires section rendering)
- Status toolbar: global toggles for grid snap and object snap plus one toggle per snap type (absolute and relative distance are separate toggles).
- Snap sensitivity (pixel radius) is a display setting shared by all snap kinds.

## Clipping planes
- Three predefined planes parallel to XY, YZ, XZ, toggled from the toolbar.
- Definition types: same four as coordinate systems (offset parallel to a CS plane — with "parallel to" plane choice; 3 points; 2 points + angle; point + 3 angles). Refers to a chosen CS.
- Origin = centre of the drawn plane frame (spans symmetrically).
- Options: invert side; manipulation step (translation) and rotation step used when dragging with Ctrl held.
- Interactive: drag corner grips to move/rotate.
- Effect: one side becomes transparent (or fully hidden if the display option "show clipped areas" is off).
- On/off via navigator context menu or toolbar.

## Clipping boxes
- Cuboid in a chosen CS: centre point + three half/full dimensions applied symmetrically; alternatively two picked corner points (asymmetric).
- Objects outside are cut off; on/off from navigator.

## Sections (display sections, not result sections)
- `active` flag; only one section active at a time.
- Section type: `Plane` | `Box`.
- Definition type: parallel to a plane of a CS (centre auto-placed at model centre in that plane), or by points/angles/vectors (first point = centre).
- Parallel-to: plane of global or user CS.
- Direction: positive/negative side relative to plane (or box base plane).
- Model display enum: `Intersection` (only objects lying exactly in the plane), `ClippedBySection` (objects on the chosen side / inside the box; default for box), `FullModel`. Non-included objects always drawn transparent.
- Offset from reference plane; editable by grips. Box grips: corners change height, edge centres change in-plane size.
- Also used to produce plan/detail views for drawings/printout.

## Point clouds
- Seed points for wind-simulation streamline display (relevant only to a CFD add-on).
- Types: 3D box random, 3D box regular, rectangle, segment, sphere, circle.
- Parameters: total point count, or counts per direction for regular box/rectangle; centre point; dimensions (box sides symmetric about centre, or radius); optional "specific direction" orientation.
- Results: streamline direction from seed: downstream / upstream / both; animation as strips or particles.

## Object selections (OS) and groups (GOS)
- OS = saved rule-based selection. Object categories: basic objects, types for basic objects, imperfections, load wizards, loads, guide objects.
- Rule rows: definition type (object kind / property), definition (property), condition `Equals` | `NotEquals`, template object (value taken from a reference object, pickable), connector `and` | `or` to next row.
- Statistics tab lists matched objects (live evaluation).
- Uses: as visibilities (others transparent or hidden), as selection source in dialogs (e.g. structure modifications), for editing/evaluation.
- GOS: named list of OSs (assign/unassign lists); usable in visibilities.

## Layers and layer groups
- Layer table columns: No., Name, Current (exactly one), Visible, Locked, Colour (auto-assigned, editable), line type (solid, dotted, dashed...), line thickness (1–20), assigned object types (icons, click opens edit), comment.
- Any model or guide object can be on a layer; new objects go to the current layer.
- Locked layer: objects cannot be selected/moved/deleted.
- Manager actions: new/rename/delete group, delete all groups, new layer, set current, delete layer/all, show all, hide all, lock all, unlock all, table->graphic selection sync and graphic->table sync, invisible objects transparent vs hidden, render in layer colours.
- Toolbar: current-layer combo (assign selection to layer by picking), show/hide, lock/unlock, jump to layer in manager.
- Display option "colour rendered objects by layer".
- Layer groups: hierarchical (sub-groups); a layer may belong to several groups; assigning to a subgroup implies membership in parent; drag-and-drop assignment; manager table filtered by selected group.

## Dimensions
- Types: `Linear` (chain through two or more nodes/points), `Angular` (three nodes or two members), `Slope` (inclination of member vs plane; member, direction, position at start/end), `Elevation` (level of a node).
- Display style (symbols, font) per type in a shared display-properties dialog with preview.
- Optional symbol text; rich text with HTML-like entities and `<sub>`/`<sup>`.
- Linear parameters: CS; reference = true length or projection on a global direction; plane (first/second plane of the CS) where the line is drawn; dimension line offset Δ (graphical pick); optional offset relative to global axes.
- Position tab: ordered reference list (type node/point + number), editable without recreating.
- Custom text position: vertical/horizontal enums.
- Associative: updates with geometry changes. `active` flag per dimension; global show/hide; units/symbol display options.
- Result dimensions: when enabled, linear dimensions show deformation along the dimensioned span as relative deflection (max deformation minus interpolated deformation of the reference nodes).

## Notes
- Text + reference object (node, member, point, ...; enum list) + number.
- Member reference: distance from member start, absolute/relative, with reference length/plane.
- Offset: plane enum (`XYZ` with ΔX, ΔY, ΔZ, or single global plane); rotation angle β of text.
- Option: also show the object comment. Style: arrow symbol + font.
- Placement: click object, optional second click for offset; note lies in current work plane. Drag arrow = move whole note; drag text = move text only.

## Guidelines
- Construction lines in a work plane; intersections are snap points.
- Fields: name (auto, overridable), active, CS, work-plane orientation (XY/YZ/XZ or UV/VW/UW), work-plane offset (signed).
- Types: parallel to X/Y/Z (offset), parallel to U/V/W, by 2 points, by point + angle α, polar (circle of radius r around centre).
- Options: lock position (not selectable, not an obstacle); "glue nodes" (nodes on the guideline move with it).
- Label type: none (default), numbers, letters, names, user-defined.
- Graphical placement with preview; Ctrl-drag copies; move/copy only within original work plane; lock/unlock all from context menus.

## Building grids
- Preset grid types (four) plus user-defined.
- Grid line coordinates per axis as space-separated list, strictly monotone; shorthand `n*d` = n further lines at spacing d.
- Labels per axis auto-generated (e.g. numbers / letters), editable.
- Origin: existing node, new node, coordinates or pick.
- Options: lock in graphics, include in zoom-all, show points, show lines, show labels, show dimensions, specific grid.
- Line start/end: line extension per axis; label on/off per axis per end.
- Specific grid: grid type `Cartesian` | `Inclined` (inclination angles about X, Y, Z) | `Cylindrical` (rotation about Z: radii + angles) | `Spherical` (two rotations); CS; rotation type `ThreeAngles` | `DirectedToNode` | `ParallelToTwoNodes` | `ParallelToMemberCS`.
- In UVW CS, UV is the base plane, W the normal.

## Visual objects
- Imported 3D props (people, cars, trees) for scale: formats 3DS, STL, OBJ.
- Fields: file, CS, rotation sequence + angles, insert point (location on bounding box mapped to origin: centre, corners, face centres...), origin point, uniform scale or non-uniform (per axis), relative/absolute scale input.

## Background layers
- DXF file used as a transparent tracing sheet (not converted to model objects, unlike DXF import).
- Fields: file, CS, rotation sequence, insert point on the drawing extents (optionally picked in preview), origin point, DXF length unit (auto from file or override), uniform/non-uniform scale (relative/absolute).
- When active (shown grey) and the background-layer snap is on, line intersections are snap targets.

## Textures
- Texture = albedo JPG (mandatory) + optional metalness, roughness (sliders) and normal map.
- Assigned to a material (material option "user-defined texture"); can be picked from an object.
- Visible only in photorealistic rendering mode ("colours by material & display properties").

## Implementation notes for Bar
- P1-05 (coordinate systems as model objects), P3-05 (snaps), P3-10 (work planes, building grids, guidelines, dimensions, notes, layers, clipping box/plane), P3-04 (visibilities with object selections), P11-05 (point clouds, textures, rendering).
- Gaps vs TASKLIST: rule-based object selections & groups; display sections (plane/box); layer groups; visual objects (3DS/STL/OBJ props); DXF background layers; result-dimension (relative deflection) display.
- Store guide objects in the same object store (P1-02) so undo/redo, layers and numbering are uniform; mark them `analysis_relevant=false`.
- Object-selection rule engine should be shared with visibilities, dialogs (structure modifications P6-08) and scripting filters.
- Open questions: exact list of the four preset building grids; full enum of insert points; how dimension associativity behaves when a reference node is deleted (probably dimension deleted or invalid).
