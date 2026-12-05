# Loads — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003331)
- [Nodal Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003383)
- [Member Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003385)
- [Member Set Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003390)
- [Imposed Nodal Deformations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003398)

## General
- Every load belongs to exactly one load case (selected in dialog). Loads are characteristic values.
- Load kinds in RSTAB: nodal loads, member loads, member set loads, imposed nodal deformations (+ wizard-generated loads, see [load_wizards.md](load_wizards.md)).
- Sign: positive moment = clockwise looking along the positive axis (right-hand rule).
- `Display on opposite side` option on nodal and member loads — display only.

## Nodal load
- Assigned to list of nodes.
- Load type (enum): `Force` | `Moment` | `Components` (Fx, Fy, Fz, Mx, My, Mz together) | `Mass` (for dynamics; static effect only if SA "Active mass").
- Coordinate system: global XYZ or user-defined (axes U, V, W).
- Load direction: X, Y, Z (global) or U, V, W (user CS). For Components: all components.
- Parameters: magnitude (force, moment or mass; for mass possibly mass per direction and rotational inertia — verify).
- Options (each adds a tab):
  - `Specific direction` — direction type enum: rotated about X/Y/Z by angles; directed to a node; parallel to two nodes; parallel to a member (verify full enum incl. "parallel to CS of member").
  - `Force eccentricity` — offsets ex, ey, ez in global (or user CS) axes; produces additional moments F × e. Eccentricity is fixed in global space under second-order/large deformation (does not rotate with the node).
  - `Shifted display` — graphical offset + arrow size only, no mechanical effect.
  - `Import support reaction` — load value linked to reaction of another model in the same project (different model ID):
    - Model name; loading = LC or CO of source model (not RC/DS — no envelopes); results computed in background if missing; changes in source propagate.
    - Source node (supported); direction: global component; with Components load type, `All` directions available.
    - Can be disconnected ("separate dependent model").

## Member load
- Assigned to list of members.
### Load type (enum) and meaning
| Load type | Meaning / sign |
|---|---|
| Force | concentrated or distributed force |
| Moment | concentrated or distributed moment |
| Mass | distributed mass over length (dynamics; static only with Active mass) |
| Temperature | Tt (top) and Tb (bottom); uniform if equal, gradient otherwise |
| Temperature change | ΔT between top and bottom plus constant Tc; positive = top warmer |
| Axial strain | ε, positive = elongation |
| Axial displacement | imposed Δl |
| Precamber | imposed curvature κ |
| Initial prestress | prestress force before analysis (positive = tension), acts like an imposed strain |
| Displacement | imposed displacement Δ (influence lines) at a location |
| Rotation | imposed rotation φ (influence lines) |
| Pipe content – full | weight of full pipe content (density × inner area) |
| Pipe content – partial | weight of partially filled pipe (filling height) |
| Pipe internal pressure | uniform internal pressure p (with optional Bourdon effect in SA) |
| Rotary motion | centrifugal load from mass and angular velocity ω (and angular acceleration?) about an axis |
| End prestress | target member force after analysis, found iteratively (positive = tension) |
| Coating – contour | weight of layer of given thickness and density along section outline (ice, paint) |
| Coating – polygon | weight of material enclosing the section in a user polygon (fire cladding) |

### Load distribution (enum; availability depends on load type)
- Uniform; Uniform total (verify); Concentrated – 1 (P at A); Concentrated – n×P (n equal loads with spacing); Concentrated – 2×P (two loads at A/B); Concentrated – 2 (P1 at A, P2 at B); Concentrated – varying (table); Trapezoidal (p1 at A, p2 at B); Tapered (p1 start to p2 end over region); Parabolic (p1, p2, p3); Varying (table of x, p); Varying trapezoidal (verify). Exact enum to be read from proto.
- Distances A, B: relative/absolute toggle; measured from member start, or from member end with `Refer distance to the member end` (only when not over total length).
- Trapezoidal: `Load over total length of member` toggle.
- Varying: table of positions x (relative/absolute) with load values; linear interpolation between rows.

### Coordinate system and direction
- Coordinate system: `Local xyz` | `Principal xuv` | `Global XYZ` | user-defined.
- Direction: local x, y, z; principal x, u, v; global X, Y, Z with `true length` or `projected length` variants (XL/XP, YL/YP, ZL/ZP style); user U, V, W.
- Projected: intensity per unit projected length (snow-type); true: per unit member length (weight-type).
- All member loads are direction-fixed during nonlinear analysis (do not follow member rotation), whether local or global.

### Options
- `Reference to list of members` — load parameters (A, B, trapezoid) applied over the concatenated length of all listed members instead of each member individually.
- `Refer distance to the member end`.
- `Load over total length of member`.
- `Eccentricity` (force only) → Force Eccentricity tab:
  - Reference points: 9 points of section bounding rectangle (centre + 8 edge/corner points: top/bottom/left/right combinations) relative to centroid; or `Center of gravity` / `Shear center` with manual offsets ey, ez at member start.
  - `Offset on member end different than on member start` → linear eccentricity variation along length.
  - Eccentricity fixed under second-order/large deformation (does not rotate).
  - Effect: torsional moment and/or bending moments from offset loads.
- `Display on opposite side`.

## Member set load
- Same dialog as member load, assigned to member sets.
- Distances for concentrated/varying loads measured from start node of the first member of the set (along the set's total length).

## Imposed nodal deformation
- Assigned to nodes; only effective in directions where the node is supported (fixed or spring?) in that direction.
- Imposed displacement: components uX, uY, uZ (parallel to global axes; arbitrary direction via components). If the support has a specific (rotated) direction: uX', uY', uZ' in support axes.
- Imposed rotation: φX', φY', φZ' about the support axes; positive clockwise about positive axis.

## Implementation notes for Bar
- Tasks: **P2-04** (member loads incl. temperature, strain, prestress, displacement/rotation, pipe pressure, rotary motion), **P2-05** (nodal loads, imposed nodal deformations, self-weight), **P5-06** (member set loads), P5-12 (import support reactions), P8-03 (masses), P6-01/P6-02 (direction-fixed loads under nonlinear analysis).
- Gaps vs TASKLIST: end prestress (iterative), coating contour/polygon (needs section outline/perimeter), pipe content full/partial, precamber, axial displacement, nodal load specific direction, force eccentricity (nodal and member, incl. shear centre reference), shifted display, reference to list of members.
- Equivalent nodal loads: implement fixed-end force library per distribution for exact internal forces along members (P2-06).
- Open questions for RSTAB API oracle:
  - Full enums: member load type, load distribution, load direction (incl. projected variants), nodal load specific direction types.
  - Temperature load: uses section height for gradient (ΔT/h), which height for asymmetric sections; thermal expansion coefficient from material.
  - Imposed displacement on spring supports: applied or ignored?
  - Rotary motion parameters (axis definition by two nodes? angular acceleration?).
  - End prestress iteration tolerance and interaction with nonlinear analysis.
  - Coating weights: perimeter definition for contour (outer only?).
