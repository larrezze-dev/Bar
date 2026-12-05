# Imperfections — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Imperfections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003328)
- [Imperfection Cases](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003364)
- [Local Imperfections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003365)
- [Member Imperfections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003367)
- [Member Set Imperfections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003368)

## Object model
- Two object kinds: **Imperfection Case** (container + global settings) and **Local Imperfection** children (member imperfection, member set imperfection) belonging to an imperfection case.
- Imperfections are NOT load cases (change vs. RSTAB 8). They are a separate category, assigned to load cases / load combinations.
- Tables: one "Imperfections" table group holding imperfection cases together with their local imperfections.
- Imperfections may act either as equivalent geometry (pre-deformed nodes) or as equivalent loads.

## Imperfection case
### Base tab — imperfection type (enum)
- **Local imperfections** — represented by equivalent loads; sway and bow effects depend on member axial force. Requires child member / member-set imperfections. (A local imperfection can only be created if at least one case of this type exists.)
- **Equivalent loads from load case** — the imperfection is the loading of a chosen load case (e.g. stabilising loads independent of axial force). That LC should have action category *None* so it is not combined on its own. Pick existing LC or create a new one.
- **Initial sway imperfection via table** — story-by-story inclination table producing a geometric node displacement.
- **Structural deformation** — shape taken from the deformation of a LC or CO (source type: load case | load combination), scaled to a given sag.
- **Buckling mode** — shape from a stability (eigen-buckling) analysis; only when Structure Stability add-on active. Source type: LC | CO, or automatic determination for all assigned LC/CO.
- **Dynamic mode shape** — shape from modal analysis; only with Modal Analysis add-on. Source type: load case only. Mode number selectable or "Automatic".
- **Group of imperfection cases** — combine several imperfection cases with factors and an operator.

### Base tab — options
- `Consider for generated load combinations` / "Assign to all load combinations without assigned imperfection case" — default ON. Imperfection case is then used for every generated CO not otherwise covered by the manual assignment.
- Behaviour example: case assigned to LC "Wind"; all COs containing that LC get it automatically. COs without wind only get it if the "assign to all unassigned" option is on.

### Equivalent loads from load case tab
- Field: load case (select or create).
- Rule: loads of that LC are added as imperfection loads in the target LC/CO.

### Initial sway via table tab
- Table rows: story ordinate (must be strictly ascending) + inclination(s) per row. Rows can be added.
- Options:
  - Coordinate system: global XYZ (default) or user-defined.
  - Story direction: which axis is the "height" ordinate (allows non-vertical stories).
  - Imperfection direction: `XY` (default; inclinations for X and Y both entered) or a single axis.
  - Display toggle: inclination as reciprocal "1/n" (default on) vs. decimal.
- Behaviour: the program derives a geometric displacement from the story inclinations and applies it to nodes located in each story range (nodes of a story band displaced according to cumulative inclination). Exact interpolation between ordinates → verify with oracle.

### Structural deformation tab
- Imperfection shape from: LC or CO (select/create).
- Reference location: node whose displacement is the reference for scaling; default = location of maximum displacement; can pick another node graphically.
- Coordinate system: global or user-defined.
- Scaling direction (enum): global/user axes (X, Y, Z presumably, plus negatives?) and `S` / `-S` (total spatial displacement, for e.g. spherical shapes).
- Imperfection sag: maximum geometric displacement; all node displacements scaled so the reference location reaches this value.

### Buckling mode tab
- Source **from LC/CO**: choose LC/CO with a stability analysis, then mode number; reference location, coordinate system, scaling direction (incl. S/-S), sag — same as structural deformation.
- Source **automatic imperfection**:
  - Number of mode shapes to analyse (n).
  - For each assigned LC/CO, sub-load-cases / sub-combinations are generated: 2 per mode (positive and negative scaling). Example: LC1 with n=2 → LC1.1 … LC1.4. Sub-cases are analysed like normal LC/CO (uses LC "Sub No." field).
  - Definition type: `Relative` (enter max sag directly; sag related to the virtual buckling length of the object with maximum amplitude in the mode) or per-standard, e.g. `EN 1993-1-1` (sag derived from buckling curve).
  - EN 1993-1-1 parameters: cross-section check method `Elastic` | `Plastic` (selects the e0 values); precamber for members without buckling curve (manual value); precamber for surfaces/solids (manual value; not relevant for RSTAB members).

### Dynamic mode shape tab
- Source LC (modal analysis), mode number or `Automatic`, then sag settings as for buckling mode.

### Group of imperfection cases tab
- Table rows: imperfection case + factor + operator `and` (act simultaneously) | `or` (mutually exclusive alternatives).
- Use case: global sway + local bow at the same time.

### Assignment tab
- Assign LCs (and COs) to the imperfection case; only assigned objects (or auto-assigned unassigned COs) use it.
- With combination wizard active, every CO containing an assigned LC inherits the imperfection case.
- Directional matching: e.g. imperfection-in-X assigned to wind-in-X LCs, imperfection-in-Y to wind-in-Y.
- For unassigned COs (e.g. no wind), each imperfection case is applied separately: the generator emits duplicate COs with identical superposition but different imperfection case (one CO per imperfection case).

## Member imperfection (local)
### Categories
- Imperfection type (enum):
  - `Initial sway` — member inclination φ.
  - `Initial bow` — initial deflection e0 (midspan precamber).
  - `Initial bow and criterion` — bow activated depending on a criterion (see activity criterion).
  - To apply sway AND bow on one member: define two imperfections and assign both.
- Definition type (enum; parameters adapt):
  - `Relative` (sway as 1/n or bow as L/n),
  - `Absolute` (sway as offset, bow as e0 length),
  - `EN 1993-1-1` (standard-based; reduction factors per EN 1993-1-1 5.3.2),
  - `ANSI/AISC 360-16 | Gravity load` (notional loads per AISC C2.2b),
  - other standard variants per inventory (verify enum via proto).
- EN 1993-1-1 sway parameters: basic inclination φ0, height h for αh, number of columns m for αm (computed reduction factors and resulting φ). Bow: buckling curve → e0/L table (elastic/plastic); unknown buckling curve → curve d (most unfavourable).
- AISC parameters: notional load coefficient (e.g. 0.002 = 1/500) relative to gravity load. Verify fields.
- Coordinate system: `Local xyz` (input axes) | `Principal xuv`.
- Imperfection direction: local y, z (or u, v); possibly negative directions (verify enum).
- Activity criterion (for "bow and criterion"): `Always`; `EN 1993-1-1 slenderness criterion` (bow required when slenderness exceeds the code limit, cf. EN 1993-1-1 5.3.2(6)); `User-defined member coefficient`.

### Representation in analysis
- Converted to equivalent loads. Sway: horizontal force pair from axial force × φ. Bow: a distributed transverse load (8·N·e0/L²) plus end reactions, "represented by a normal-force-dependent distribution on internal member nodes".
- Load direction behaviour: linear and second-order analysis → direction stays fixed along the original member axis; large-deformation analysis → follows the deformed member ("true to shape").

### Options
- `Reference to list of members` — off: imperfection applied to each member separately; on: the assigned members are treated as one chain (one sway/bow over the total length) without needing a member set.
- `Imperfection over total length of member` — default on. Off: enter distances A (start) and B (end) of imperfection region, measured from member start; relative/absolute toggle.
- `Refer distance to the member end` — only effective when not over total length; A/B measured from member end.

## Member set imperfection
- Same dialog and options as member imperfection, applied along the member set (total set length).
- Alternative: member imperfection with "Reference to list of members".

## Implementation notes for Bar
- Tasks: **P6-06** (imperfections, all types), P8-01 (buckling mode source), P8-03 (dynamic mode source), P5-01/P5-05 (LC "consider imperfection", CO assignment, duplicate CO generation), P1-02 (object store for two new object types).
- Equivalent-load conversion should be a pure function (member geometry, N from previous iteration/LC, parameters) → member/nodal loads; unit-testable.
- Geometric types (table sway, structural deformation, buckling, mode) produce a modified node coordinate set per LC/CO; implement as "initial geometry offset" layer, not by mutating the model.
- Automatic buckling imperfection requires sub-LC/sub-CO generation infrastructure (LC "Sub No.").
- Open questions for RSTAB API oracle:
  - Exact enum lists (imperfection_case type, member_imperfection definition types incl. other standards: CSA, GB, SIA?, directions incl. negative).
  - EN 1993 sway: does RSTAB compute m and h automatically? Sign convention of the equivalent-load sway pair.
  - Bow equivalent load: exact distribution (parabolic vs. uniform 8Ne0/L²) and whether N is taken from the first-order solution or iteratively.
  - Story table: interpolation of displacement between ordinates and treatment of nodes below the first ordinate.
  - Scaling direction enum values and how `S` is evaluated (vector norm?).
  - How duplicate COs per imperfection case are numbered/named by the wizard.
