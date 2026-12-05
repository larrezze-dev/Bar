# Modeling tools — functional spec (clean-room summary)

Source (RSTAB 9 online manual, summarised in our own words):
[Modeling Tools](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003437) ·
[Move and Copy](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003438) ·
[Rotate](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003439) ·
[Mirror](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003440) ·
[Scale](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003441) ·
[Chamfer](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003444) ·
[Project](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003442) ·
[Generating Parallel Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003443) ·
[Divide Member](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003445) ·
[Connect Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003468) ·
[Connect Skew Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006248) ·
[Merge Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003616) ·
[Extend/Trim Member](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003618) ·
[Chamfers and Fillets](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003469) ·
[Generate Bracing in Cells](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/005235)

General: tools operate on the current selection of model, load or guide objects (except where noted). Entry points: Edit > Manipulation, Tools > Modify Members / Generate Model, main toolbar and CAD toolbar.

## Shared "transform" framework (move/copy, rotate, mirror, scale, chamfer, project)
- `create_copy` (bool). Off = transform in place. On = create copies; `number_of_steps` n (mirror/chamfer/project: single copy).
- `coordinate_system` (global or user CS) — vectors/axes/planes interpreted in it.
- Points can be typed or picked (two-point pick for vectors).
- `total` flag (multi-copy): the given spacing/angle is either per step or for original→last copy (then divided by n).
- Numbering & Options tab (copy mode only):
  - Per object type optional numbering increment: new no. = original no. + k·increment (step k). Without it, next free numbers consecutively.
  - `different_step_spacing` / `different_step_rotations`: per-step table of spacings/angles (needs n ≥ 2).
  - `step_links`: create members joining each original node to its copy; properties from a template member.
  - `copy_including_loading`: copy loads of all load cases (default: only loads that are selected/current LC).
  - `connect_members_if_overlap`: merge copies with existing members where they overlap vs. keep separate.
- Drag-and-drop in the view = move; with Ctrl = copy.

## Move/Copy
- Direction mode: `DisplacementVector` (dx, dy, dz in CS; pickable by two points) | `ParallelToAxis` (axis + spacing).
- `spacing` field shows/edits vector length.

## Rotate
- Rotation angle Φ (sign convention: right-hand/clockwise when looking along axis — verify).
- Axis mode: `PointAndParallelAxis` (axis X/Y/Z of CS + point P) | `TwoPoints` (P1, P2).
- Extra options: `rotate_local_coordinate_systems` (rotate member local axes along vs. re-derive by default rules — relevant for vertical members); `adjust_nodal_loads` (globally-directed nodal loads defined by components are rotated with the copy; otherwise keep global direction).
- Step rotations table and step links as in framework.

## Mirror
- Plane mode: `PointAndParallelPlane` (plane XY/YZ/XZ of CS + point) | `ThreePoints`.
- Copy = single mirrored copy; numbering/step links as framework. Mirroring must handle member orientation (start/end) and local axes consistently.

## Scale
- Scale factor k: distance of each point from reference is multiplied by k.
- Mode: `Point` (uniform about P in all three axes) | `DirectionAndPoint` (only one coordinate scaled, about P) | `TwoPoints` (direction P1→P2, arbitrary).
- Copies with n steps supported.

## Chamfer (shear-rotate)
- Rotates objects about an axis but changes only one coordinate; other two kept (e.g. change roof pitch: Z changes, XY constant; member lengths follow).
- Angle α in degrees or percent (linked fields).
- Mode: `AxisAndDirection` (about axis of CS, adjust coordinate in direction, point P on axis) | `PerpendicularThreePoints` (P1,P2 axis; P3 defines plane & direction).
- Single copy option.
- Geometry: for point p, d = distance from axis measured in the in-plane direction orthogonal to both axis and adjusted direction; new coordinate = old + d·tan α.

## Project
- Projects selected objects onto a target plane.
- Projection direction: `InDirection` (along an axis of CS) | `PerpendicularToTargetPlane`.
- Target plane: `ParallelToPlane` (+ point P) | `ParallelToRotatedPlane` (plane, rotate about one of its axes by Φ, point P) | `ThreePoints`.
- Optional copy.

## Parallel members (offset)
- Can be used with preselection or pick-after mode.
- Offset distance; offset direction = ± local member axis (y or z); extra rotation β about member x for directions not in local xz/yz plane.
- Options (partly unfinished in the reference product): connect copies to originals; copy member loads of all LCs.

## Divide member
- Context menu or CAD toolbar.
- `DivideByIntermediateNodes`: n intermediate nodes → n+1 equal segments.
- `DivideByDistance`: distance from start or end, absolute or relative (four linked fields); reference length = true length or projection in direction of CS axis / projection in a CS plane; member direction shown.
- Option `create_on_member_nodes_without_dividing` (default off): place "node on member" nodes and keep the member whole (avoids member sets for design).
- Option individual numbering: first number for new nodes / new members, ascending.
- Apply vs OK: Apply performs the division; pressing OK afterwards divides again (avoid double application).

## Connect members
- Program option "auto connect members" (default on): when a new member crosses existing ones, connection is via "on member" nodes (members not split). Toggle in View menu and context menu (turn off for crossing diagonals in tension bracing).
- Tool "Connect": window-select a region (partial capture is enough); crossing members are split at standard nodes (creates new members).

## Connect skew members (couplings)
- For spatially separated members (e.g. rafters over purlins after CAD import): creates coupling members between them.
- Interaction: pick first member, then second (preview); lock first to connect many to one.
- Direction: `Shortest` (common perpendicular) | `ParallelToX/Y/Z` | `UserDefined` vector.
- End conditions: `FixedFixed` | `FixedHinged` | `HingedHinged`.
- Options: create standard nodes (split) instead of on-member nodes (default on-member); snap to existing nodes on members.

## Merge members
- For a node with exactly two connected members: "delete node and merge connected members" (context menu or Tools menu) — delete node, replace two members by one.
- If not collinear, a new straight member between outer nodes is created; originals lost. Plain Delete removes node and attached members.
- Open question: which member's properties survive (assume first/lower number).

## Extend/Trim member
- Modes: `Length` (set total length) | `Offset` (Δ per side, negative trims) | `ToNextMember` (nearest member intersecting the member's line) | `ToSelectedMember` (to perpendicular on chosen member, at given distance along it) | `ToPoint` | `ToSelectedNode`.
- Side: `Both` (length symmetric about centre / Δ both sides / to next members on both ends) | `Start` | `End`.
- ToPoint/ToNode extend within the plane spanned by member and target.

## Chamfers and fillets (corners)
- No preselection; pick two members (order swappable, list clearable), preview.
- Angled corner (chamfer): `BothEdges` (trim L1 on first, L2 on second) | `EdgeAndAngle` (L1 + angle α). Works for members that only intersect in their extensions.
- Round corner (fillet): radius r; arc approximated by n straight segments (option divide arc).
- Options: cut members (remove protruding parts beyond the new corner); delete corner node.

## Generate bracing in cells
- Cell = planar quadrilateral bounded by four corner nodes and members on all sides.
- Inputs: template member (section, member type) for diagonals; list of cells picked graphically (program marks recognised cells with a cross).
- Output: diagonal members (crossed X per cell, per illustration) in each selected cell. Only fully enclosed cells recognised.

## Implementation notes for Bar
- P3-06 covers move/copy/rotate/mirror/scale/divide/connect/arrays; all copy options (numbering increments, step tables, step links, copy-with-loads, overlap connection) belong there.
- P1-03 command layer: each tool = one macro command (undo as unit).
- P1-05/P1-06: "node on member" type is needed by divide and connect.
- Gaps: chamfer (shear-rotate), project, parallel member offset, connect skew members (couplings), merge members, extend/trim, chamfer/fillet corners, bracing-in-cells generator.
- Open questions: bracing pattern variants (single diagonal direction vs X); exact rotation sign convention; behaviour of loads on divided/merged members (expected: loads redistributed to new members).
