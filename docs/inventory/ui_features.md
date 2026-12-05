# RSTAB 9.16 — UI feature inventory (P0-06)

> Clean-room observation of the RSTAB 9.16.0009 user interface (trial licence, Spanish GUI), written in our
> own words in English. Source: Windows UI Automation tree of the running program + window screenshots.
> No binary analysis. Screenshots live in `reference/ui/` (git-ignored, not redistributed) and are referenced
> by relative path from the repo root.
>
> Captured 2026-12-05 on a throw-away model `BarUIProbe_noSave` (never saved, closed without saving),
> with **all licensable add-ons activated** so that add-on menus/objects become visible.
> Labels are translated from Spanish; where the original wording matters it is given in *italics*.
>
> This is a *feature* inventory (what exists, which options, which defaults), not a UX spec. Bar designs its
> own UI (CLAUDE.md §8). Each section ends with the Bar TASKLIST IDs it feeds.

**Method notes (for whoever repeats this):** REA `observe_native_ui` needs an opened Mach-O target and could
not attach to the Windows process, so the permitted fallback (PowerShell + `System.Windows.Automation`) was
used. Qt5 exposes menus/dialog widgets well; Qt tree views expose only visible rows (no expand pattern) and
some combo popups (table dock) expose no items. Spin-box numeric values are partially missing from dumps.
Scripts used live in the agent scratchpad (not committed); the approach is: expand menus via
`ExpandCollapsePattern`, find Qt popup windows via `EnumWindows` (class `*QWindowPopup*`), open dialogs by
invoking menu items, dump the UIA tree per tab, open each combo via `InvokePattern` and read its list items,
close everything with *Cancel*/posted `Esc`.

---

## 0. Program shell (no model open)

Screenshot: `reference/ui/00_initial.png`

- Menu bar without document: **File** (New, Open, Dlubal Center, Import ›, Exit), **View** (dock toggles,
  customize menus/toolbars, restore defaults), **Options** (display properties [disabled], import/export GUI
  settings, graphic templates, program options), **Help** (manual, system info, TeamViewer quick support,
  open-source libraries, Extranet › my licences / messages / downloads / feature request / bug report).
- Docks: Navigator (left), Tables (bottom), plus optional: Calculation diagram monitor, Control panel,
  Command line, Script manager, Layer manager, Object properties, "Dlubal CALC" (cloud sharing), status bar.
- Top-right: keyword search box (*Alt+Q*) for commands; AI-assistant icon widget.

## 1. Main menu tree (model open)

Screenshot of the main window with a fresh model: `reference/ui/01_newmodel.png`.
`(d)` = disabled in an empty model (needs objects/results), `[✓]`/`[ ]` = toggle state.

### 1.1 File
- New… · Open… · Close
- Save · Save as… · Save as template… · Save as version · Save all
- Send model by e-mail · Share in Dlubal CALC
- Print graphic → printer · → report · → PDF · → 3D PDF · → clipboard · → file · Create resource on drawing sheet
- New detailed report · New short report · Current detailed report · Current short report
- Dlubal Center… · Block manager… · Save as block… · Insert block from block manager… · Insert model as block…
- Base data… (→ §4)
- **Export ›** AutoCAD · BricsCAD · Bentley ISM · DSTV · DXF · glTF · IFC · SAF · SDNF · Tables · VTK · XML · SVG · Preview image
- **Import ›** AutoCAD · BricsCAD · Bentley ISM · DSTV · DXF · IFC · SAF · SDNF · XML
- Exit

### 1.2 Edit
- Undo · Redo · Copy · Paste · Cut
- **Select ›** All · Rhomboid · Ellipse · Circular ring · Lasso (selection shapes, toggles) · Add to selection/new
  selection · In plane… · Free nodes · Related objects
- Edit selection · Locate by number…
- Delete all · **Delete ›** one submenu per object family, each with "all", "all unassigned" and per-type entries.
  Families listed: Basic objects (materials, sections, nodes, members, member sets) · Special objects
  (structure modifications, blocks, nodal releases, rule-based link generators) · Types for nodes (nodal
  supports) · Types for members (member connections, hinges, eccentricities, supports, transverse stiffeners,
  shear panels, rotational restraints, openings, stiffness modifications, nonlinearities, result intermediate
  points, definable stiffnesses, springs, design supports) · Types for special objects (nodal release types) ·
  Reinforcement (concrete durabilities) · Concrete design (effective lengths) · Geotechnical (boreholes) ·
  Steel design (effective lengths, boundary conditions, local section reductions) · Timber design (effective
  lengths, service classes, local section reductions, timber screws) · Aluminium design (effective lengths, local
  section reductions, transverse welds) · Concrete foundations (isolated footings) · Imperfections (imperfection
  cases, local imperfections, member / member-set imperfections) · Digital twins (sensors, sensor value
  definitions, sensor sets) · Building model (storeys) · Load cases & combinations (LCs, actions, design
  situations, construction stages, action combinations, load combinations, result combinations, every analysis
  settings type incl. wind simulation and optimisation, combination wizards, LC relationships) · Load wizards
  (area→member, free line→member, import support reactions, snow, wind, wind profiles, wind roses, wind
  simulations) · Loads (nodal, member, member-set, imposed nodal deformations, additional foundation loads) ·
  Dynamic loads (response spectra, time diagrams, accelerograms) · Design diagrams · Guide objects (coordinate
  systems, object snaps, clipping planes/regions, sections, point clouds, object selections + groups, layers +
  groups, dimensions, notes, guidelines, building grids, visual objects, background layers, textures) · Drawing
  sheets · Detailed reports · Short reports · Reference models (IFC) · Formulas (all / per area / global params)
- **Manipulation ›** Move or copy… · Rotate… · Mirror… · Scale… · Chamfer… · Project…
- Units and decimals… · Model tolerances…
- **Per object family**, a submenu with "Dialog…" (edit selected) and "Table" (jump to table). Same family list
  as Insert (§1.4). Members additionally: Divide member › graphically / n intermediate nodes / distance ·
  Extend/trim member… · Reverse member orientation. Design situations: dialog / table / table "overview".
- Global parameters…

### 1.3 View
- Dock toggles: Navigator [✓] · Table [✓] · Calculation diagram monitor · Control panel · Command line ·
  Script manager · Layer manager · Object properties · Dlubal CALC · Status bar [✓]
- Show imperfections · Show imperfection values · Show loads · Show load values · Show results · Show result values
- Customize menus and toolbars… · Restore menus/toolbars · Restore default layout
- Show all (zoom extents) · Move/zoom/rotate
- **Visibility ›** by selected+related objects · by selected objects · hide selected · by window · by numbering… ·
  previous visibility · inverse visibility · cancel visibility mode
- **Select view ›** default axonometric · user-defined viewpoint · perspective camera [toggle] · view in ±X/±Y/±Z ·
  view in ±U/±V/±W (user coordinate system)
- Viewpoint… · Fly-camera mode · Auto-rotate
- Show numbering · Lock work plane & grid · Disable drag & drop · Auto-connect lines/members [✓]
- **Show model ›** wireframe · solid · transparent [✓]
- **Dimension mode ›** with values [✓] · with units · with reference labels · with symbols · symbols hiding values · hide dimensions

### 1.4 Insert
Every leaf is "Dialog…" unless noted; "graphically" entries are interactive drawing modes.
- **Basic objects ›** Materials · Cross-sections · Nodes › *Standard* (graphically / dialog), *Between two nodes*
  (graphically / dialog), *Between two points* (graphically / dialog), *On member* (dialog) · Members ›
  graphically › single|simple, single|general, single|perpendicular to work plane, single|in work plane,
  continuous|simple, continuous|general — or dialog · Member sets (graphically / dialog)
- **Special objects ›** Structure modifications · Blocks · Nodal releases · Rule-based link generators
- **Types for nodes ›** Nodal supports · Nodal links
- **Types for members ›** Member connections · Member hinges · Member eccentricities · Member supports ·
  Member transverse stiffeners · Member stiffness modifications · Member nonlinearities · Member result
  intermediate points · Member definable stiffnesses · Member springs · Design supports · Member shear panels ·
  Member rotational restraints
- **Types for special objects ›** Nodal release types
- **Reinforcement ›** Concrete durabilities
- **Concrete design ›** Member effective lengths
- **Geotechnical analysis ›** Boreholes
- **Steel design ›** Member effective lengths · Boundary conditions · Member local section reductions
- **Timber design ›** Member effective lengths · Service class · Member local section reductions · Timber screw
- **Aluminium design ›** Member effective lengths · Member local section reductions · Member transverse welds
- **Concrete foundations ›** Isolated footings
- **Imperfections ›** Imperfection cases · Member imperfections · Member-set imperfections
- **Digital twins ›** Sensors · Sensor sets · Sensor value definitions
- **Load cases & combinations ›** Load cases · Actions · Design situations · Construction stages (d) · Action
  combinations (d) · Load combinations · Result combinations (d — enabled by the "Result combinations" option
  in LC&CO base data) · Static analysis settings · Stability analysis settings · Modal analysis settings ·
  Spectral analysis settings · Time-history analysis settings · Pushover analysis settings · Wind simulation
  settings (d, unlicensed) · Optimisation settings · Combination wizards · Relationship between load cases
- **Load wizards ›** Member loads from area load · Member loads from free line load · Import support reactions
  as load (d) · Snow loads · Wind loads · Wind profile (d) · Wind rose (d) · Wind simulation (d)
- **Loads ›** Nodal loads · Member loads · Member-set loads · Additional foundation loads · Imposed nodal deformations
- **Design diagrams** (dialog)
- **Guide objects ›** Coordinate systems · Object snaps · Clipping planes · Clipping regions · Sections · Point
  clouds · Object selections · Object-selection groups · Layers (→ layer manager) · Layer groups (→ layer
  manager) · Dimensions › graphically (linear, angular, slope, height) / dialog · Notes (graphically / dialog) ·
  Guidelines (graphically / dialog) · Building grids · Visual objects · Background layers · Textures
- **Drawing sheets** · **Dynamic loads ›** Response spectra · Accelerograms · Time diagrams
- **Detailed reports** · **Short reports**

### 1.5 Assign
- Types for nodes › Nodal support to nodes… (interactive) · Types for members › Member support to members…

### 1.6 Calculation
- Calculate current load (LC/CO shown in toolbar) · Calculate all · To calculate… (selection dialog, §6) ·
  Calculate dependent sub-models (d)
- **Design add-ons ›** Stress-strain analysis · Concrete design · Steel design · Timber design · Aluminium
  design · Concrete foundations (each starts that add-on's design run; disabled without objects)
- Calculate in the cloud… · Extranet › calculation jobs (mine / company)
- Static / Stability / Modal / Spectral / Time-history / Wind-simulation (d) analysis settings… (jump to dialogs)
- Member divisions for calculation… · Wind-simulation model simplification (d) · Open RWIND (d)
- Optimisation settings…

### 1.7 Results (empty model — most items need results)
- Result table manager…
- Deformations [✓] · Result animation · Results on members · Support reactions
- Result diagrams for selected members… · … for selected member sets…
- Display options › iso-surfaces [✓] / iso-lines / off
- Delete all (results)

### 1.8 Tools
- Work plane, grid/snap, object snap, guidelines… (settings dialog)
- Select work plane › define grid/work-plane origin · XY [✓] · YZ · XZ
- Activate clipping plane › XY · YZ · XZ
- Grid [✓] · Grid spacing ×2 · Grid spacing ÷2
- Connect members · Delete nodes and merge joined members
- **Modify members ›** Extend or trim › by length / by offset / to next member / to selected member / to
  selected node / to point · Chamfer corner · Fillet corner · Connect skewed members · Create parallel members ·
  Divide member › graphically / n intermediate nodes / distance
- **Modify layers ›** hide layer · show all layers · isolate layers · isolate current layer · un-isolate · lock ·
  unlock · snap to layer · set active layer
- **Generate model – members ›** Bracing in cells…
- Round node coordinates…
- Plausibility check… · Delete all unassigned objects · **Model check ›** identical nodes · crossing/unconnected
  members · overlapping members
- Centre of gravity & info of selected objects… · Interactive comments for selected objects
- **Measure ›** distance between 2 nodes · angle between 3 nodes · angle between 2 members
- **Renumber ›** individually · automatically · by swapping numbers
- **Snap ›** grid/snap on [✓] · object snap on [✓] · snap to: nodes [✓], centres [✓], intersections,
  perpendiculars [✓], extensions, parallels, reference lines, member divisions, absolute distance, relative
  distance, only snappable points, building grids [✓], guidelines [✓], background layers [✓], section corners,
  section edge midpoints, section edge divisions, absolute/relative distance on section edges
- Script manager · Terminal
- Create video file…

### 1.9 Options
- Display properties… · Units and decimals… · Model tolerances… · Import/Export GUI settings… · Graphic
  templates… · Program options… · Customize menus and toolbars…

### 1.10 Window / CAD-BIM / Help
- **Window:** New window · Cascade · Tile · Tile horizontal · Tile vertical · 1 window · Main + secondary
  windows · Close all · list of open models
- **CAD-BIM:** Convert to straight member (d) · Convert to curved member (d) · Edit IFC model › (d) · Delete
  all IFC models (d) · Open conversion tables… · SAF settings…
- **Help:** as in §0

### 1.11 Toolbars (groups, top area and bottom bar)
- *Default*: New, Open, Dlubal Center, Block manager, Base data, Save, Print graphic, New detailed report,
  Current detailed report, Undo/Redo, dock toggles (Navigator, Table, Calc diagram monitor, Control panel,
  Command line, Script manager, Layer manager, Object properties, Dlubal CALC).
- *Special selection*: selection shape (rhomboid …), add/new selection.
- *Load cases*: new LC, edit active LC, LC/CO selector with prev/next, filter, show imperfections / imperfection
  values / loads / load values / results / result values, edit active static analysis settings, Calculate all.
- *View*: move-zoom-rotate, show all, default axonometric, user viewpoint, perspective, view ±X/±Y/±Z,
  visibility by selection, display model (wireframe…), dimension mode.
- *Insert*: node (standard …), member drawing modes, quick inserts of supports/hinges/loads.
- *Results*, *Tools*, *Layers* (layer selector), *Grid & snap* (bottom bar: coordinate system combo, work plane,
  clipping planes, grid, ortho mode, specified angles, all snap toggles from §1.8, measure, renumber, extend/
  trim, chamfer/fillet, connect skewed, parallel members, divide member).
- Status bar: progress, coordinate system label (e.g. "SC: XYZ global"), work plane label ("Plane: XY").

**Bar mapping:** P3-01 (shell, docks, command search), P3-03 (views/camera), P3-04 (selection shapes,
visibility modes), P3-05 (drawing modes, snapping), P3-06 (manipulation & member modify tools), P3-10 (work
planes, grids, guidelines, dimensions, notes, layers, clipping), P3-11 (display/model modes), P1-09
(plausibility & model check), P7-06/P7-07 (reports, print graphic), P10-01/02 (import/export formats),
P10-04 (script manager/terminal), P11-01 (blocks), P11-02 (global parameters/formulas), P1-01 (units/decimals).

---

## 2. Navigator

The navigator dock has bottom tabs; with no results only **Data**, **Display** and **Views** exist
(Results and Printout-report tabs appear once results/reports exist — not observed here).

### 2.1 Navigator – Data (empty model, all add-ons on)
Default content generated by RSTAB for a new model is shown in *italics*.
```
RSTAB
└ <model>.rs9
  ├ Basic objects: Materials · Cross-sections · Nodes · Members · Member sets
  ├ Special objects: Structure modifications · Nodal releases · Blocks · Rule-based link generators (*1 – "Rules of 2"*)
  ├ Types for nodes: Nodal supports (*1 hinged-fixed ☑☑☑ ☐☐☑, 2 fixed ☑☑☑ ☑☑☑, 3 roller ☐☐☑ ☐☐☑,
  │                  4 roller in X' ☐☑☑ ☐☐☑, 5 roller in Y' ☑☐☑ ☐☐☑*) · Nodal links
  ├ Types for members: Member connections · Member hinges · Member eccentricities · Member supports ·
  │   Member transverse stiffeners · Member stiffness modifications · Member nonlinearities ·
  │   Member definable stiffnesses · Member result intermediate points · Design supports ·
  │   Member shear panels · Member rotational restraints · Member springs
  ├ Types for special objects: Nodal release types
  ├ Reinforcement: Concrete durabilities (*1 XC1, 2 XC2*)
  ├ Geotechnical analysis: Boreholes
  ├ Imperfections: Imperfection cases · Local imperfections
  ├ Load cases & combinations
  │   ├ Load cases (*LC1 Self-weight*) · Actions (*A1 Permanent*)
  │   ├ Design situations (*DS1 ULS (STR/GEO) persistent & transient – Eq. 6.10; DS2 SLS characteristic –
  │   │   integrity; DS3 SLS characteristic – comfort; DS4 SLS quasi-permanent; DS5 SLS base characteristic;
  │   │   DS6 SLS base frequent; DS7 SLS base quasi-permanent*)  ← EN 1990 + timber group defaults
  │   ├ Action combinations · Load combinations
  │   ├ Static analysis settings (*SA1 geometrically linear; SA2 2nd order P-Δ | Newton-Raphson | 100 | 1;
  │   │   SA3 large deformations | Newton-Raphson | 100 | 1*)   (100 = max iterations, 1 = load increments)
  │   ├ Stability analysis settings (*ST1 #4 linear eigenvalue | shifted inverse power; ST2 #10 …*)
  │   ├ Modal analysis settings (*MOS1 #4 shifted inverse power; MOS2 #10*)
  │   ├ Spectral analysis settings (*SPS1 SRSS | SRSS*)
  │   ├ Time-history analysis settings (*THS1 linear implicit Newmark*)
  │   ├ Pushover analysis settings (*PA1 limit deformation | u_dir 300 mm*)
  │   ├ Optimisation settings (*OS1 min ΣW | particle swarm*)
  │   ├ Combination wizards (*1 load combinations | SA2 second order; 2 load combinations | SA1 linear*)
  │   └ Relationship between load cases
  ├ Load wizards: Member loads from area load · Member loads from free line load · Snow loads · Wind loads
  ├ Loads › per load case (LC1): Nodal loads · Member loads · Member-set loads · Imposed nodal deformations ·
  │   Additional foundation loads
  ├ Design diagrams
  ├ Results: Imperfection cases · Load cases · Design situations · Load combinations
  ├ Guide objects: Coordinate systems (*1 global XYZ*) · Object snaps (*1 standard*) · Clipping planes (*XY, YZ,
  │   XZ through origin*) · Clipping regions · Sections · Point clouds · Object selections · Object-selection
  │   groups · Layers (*1 default base layer*) · Layer groups · Dimensions · Notes · Guidelines · Building grids
  │   (*1 Cartesian, 2 inclined, 3 cylindrical, 4 spherical*) · Visual objects · Background layers · Textures
  ├ Dynamic loads: Response spectra (*RS1 according to standard – EN 1998-1 | CEN | 2013-05*) · Accelerograms ·
  │   Time diagrams
  ├ Digital twins: Sensors · Sensor value definitions · Sensor sets
  ├ Stress-strain analysis: Design situations (DS1…DS7) · Objects to analyse – stresses · Objects to analyse –
  │   stress ranges · Objects to exclude
  ├ Concrete design: Member effective lengths · Design situations · Objects to design · Objects to exclude · Nodes
  ├ Steel design: Member effective lengths · Boundary conditions · Member local section reductions · Design
  │   situations · Objects to design · Objects to exclude
  ├ Timber design: Member effective lengths · Service classes (*1 service class 1*) · Member local section
  │   reductions · Timber screws · Design situations · Objects to design · Objects to exclude
  ├ Aluminium design: Member effective lengths · Member local section reductions · Member transverse welds ·
  │   Design situations · Objects to design · Objects to exclude
  ├ Concrete foundations: Isolated footings · Design situations · Objects to design · Objects to exclude ·
  │   Geotechnical design configurations (*1 default*) · Concrete design configurations (*1 default*)
  ├ Detailed reports · Short reports
  └ Drawing sheets
```
Observations: nodal-support names encode the 6 DOF restraint pattern (ux uy uz | φx φy φz). Analysis settings
names encode their key parameters. Each design add-on holds its own *design situation* list (activation of
design situations per add-on, see §5.8).

### 2.2 Navigator – Display (empty model; only applicable branches are listed by RSTAB)
- **Model** › Reinforcement › member reinforcement › longitudinal (As,−z top provided, As,+z bottom provided, As
  total, descriptions, selection) · stirrups (description ⊥ member, selection) · anchorage (start, end) ·
  Timber design › service class
- **Imperfections** › values (units, IC numbers, IC descriptions) · title info · global imperfections (notional
  loads from LC, initial sway via table, static deformation, buckling mode, dynamic mode shape) · show
  imperfections in LCs/COs
- **Loads** › values (units, LC numbers, LC descriptions) · title info · self-weight
- **Results** (empty without results)
- **Guide objects** › dimensions (auto-generated, add-ons, reference labels) · building grids · clipping plane
  (transparent edge, colour-distinguished cut areas)
- **General** › grid (points, lines, transparent work plane, work-plane axes, handles) · view cube (compass) ·
  cursor coordinate info (units) · axis systems (global XYZ at zero point, user UVW systems, global XYZ at fixed
  point) · north direction · hidden background objects · clipped areas · fly-camera status · terrain ·
  numbering captures
- **Numbering** › reinforcement · timber design › service class
- **Colours of rendered objects by** › material & display properties (photorealistic) · layers · visibilities ·
  consider colours in wireframe
- **Rendering** › model (wireframe, solid, transparent) · loads (empty, transparent fill) · shading (results) ·
  lighting (main light, lights 1–5, dynamic shadows, results › members, show light positions) · reference environment
- **Preselection**

### 2.3 Navigator – Views
- Object selection · Labels · Generated › Building grids

**Bar mapping:** P3-07 (navigator), P3-11 (display tree), P1-02 (typed object store & numbering), P5-01/02
(default LCs/DSs), P6-06 (imperfections), P8-01..07 (default analysis settings), P9-x (add-on input objects),
P3-10 (guide objects). Screens: navigator in `reference/ui/01_newmodel.png`.

---

## 3. Tables dock

Groups (first combo, items read from popup screenshot): **Structure** · **Imperfections** · **Load cases &
combinations** · **Load wizards** · **Loads** · **Parts lists** · **Stress-strain analysis** · **Concrete design** ·
**Steel design** · **Timber design** · **Aluminium design** · **Concrete foundations** (+ result tables after a
calculation; not observed).

Tables per group/category (from the dock's *Go to* menu):
- Structure › Basic objects: Materials · Cross-sections · Nodes · Members · Member sets
- Structure › Special objects: Structure modifications · Nodal releases · Rule-based link generators
- Structure › Types for nodes: Nodal supports · Nodal links
- Structure › Types for members: Member connections · Member hinges · Member eccentricities · Member supports ·
  Member transverse stiffeners · Member stiffness modifications · Member nonlinearities · Member definable
  stiffnesses · Member springs · Member result intermediate points · Design supports · Member shear panels ·
  Member rotational restraints
- Structure › Types for special objects: Nodal release types
- Structure › Reinforcement: Concrete durabilities · Reinforcement | members · Reinforcement | foundations ·
  Reinforcement | foundation meshes
- Structure › Geotechnical: Boreholes · Structure › Digital twins: Sensors · Sensor value definitions · Sensor sets
- Imperfections: Imperfection cases
- Load cases & combinations: Load cases · Actions · Design situations · Design situations | overview · Action
  combinations · Load combinations · Static / Stability / Modal / Spectral / Time-history / Pushover analysis settings
- Load wizards: Member loads from area load · from free line load · Snow loads · Wind loads
- Loads: Nodal loads · Member loads · Member-set loads · Imposed nodal deformations · Additional foundation loads
- Stress-strain analysis › input: Design situations · Objects to analyse – stresses · Objects to exclude –
  stresses · Objects to analyse – stress ranges
- Concrete design › input: Design situations · Objects to design · Objects to exclude · Member effective lengths
- Steel design › input: Design situations · Objects to design · Objects to exclude · Member effective lengths ·
  Boundary conditions · Member local section reductions
- Timber design › input: Design situations · Objects to design · Objects to exclude · Member effective lengths ·
  Service class · Member local section reductions · Screws
- Aluminium design › input: Design situations · Objects to design · Objects to exclude · Member effective
  lengths · Member local section reductions · Member transverse welds
- Concrete foundations › input: Design situations · Objects to design · Objects to exclude · Isolated footings

Table dock menus: **Go to** (previous F2 / next F3 table + the tree above) · **Edit** (cut/copy/paste, copy row,
clear row, insert row, delete row, global parameters, edit formula, delete formulas, go to row) · **Selection**
(delete, add…, multiply…, divide… — bulk arithmetic on selected cells) · **View** (only filled rows, only marked
rows, only selected objects, only non-generated objects, show colour scale [✓], show load progression in colours)
· **Settings** (restore tab order, select objects in graphic [✓], show selected objects in tables [✓], show
formulas, remove invalid references). Toolbar also offers Excel import/export and table print.

Example columns, *Materials* table: No. · Material name · Material type · Material model · E [N/mm²] ·
G [N/mm²] · ν [–] · γ [kN/m³] · ρ [kg/m³] · α [1/°C] · Options · Comment.

**Bar mapping:** P3-08 (data grid tables: filters, bulk arithmetic, formulas, Excel paste), P7-03 (result
tables), P11-02 (formulas in cells), P10-02 (table export).

---
## 4. Base data dialog (*File › Base data…*, also shown on *File › New*)

Screens: `reference/ui/basedata_1_Principal.png` … `basedata_9_Historial.png`. Tabs:

### 4.1 Main
- **Project**: project name (tree combo of projects, *new project* and *Dlubal Center* buttons), project
  description, data folder (read-only path).
- **Comment** (rich line edit with tags, import comment button).
- **Model**: model name (mandatory — OK fails with "input field: model name" error if empty), model description.
- **Type of model** (radio, default **3D**): 3D · 2D | XZ (plane stress/frame) · 2D | XZ | 3D · 2D | XY (plate/grid)
  · 2D | XY | 3D · 1D | X (axial) · 1D | X | 3D. An SVG preview illustrates the choice. ("… | 3D" variants keep
  3D DOFs while restricting geometry to the plane/line.)
- **New model initialisation**: blank (default) · existing model as copy… · template… · block… (+ model/template
  tree combo).
- **Initial building grid**: `--` (default) or one of the predefined grids (e.g. "1 – Cartesian | 1 – global XYZ"),
  new/edit buttons.
- (Hidden/empty groups for "objects to activate" and "model generator" exist.)

### 4.2 Add-ons (activation checkboxes; licence legend: purchased / trial / demo)
- **Analysis add-ons**: Structure Stability · Torsional warping (7th DOF) · *Dynamic analysis*: Modal analysis ·
  Response spectrum analysis · Time-history analysis · Pushover analysis
- **Special-solution add-ons**: Wind simulation (disabled — not licensed) · Model optimisation
- **Standards for classification & wizards**: Combination wizard and classification [✓ default] · Load wizards [✓ default]
- **Design add-ons**: Stress-strain analysis · Concrete design · Steel design · Timber design · Aluminium design ·
  Concrete foundations
- **Add-ons in development** (disabled): Harmonic response analysis · Tower design · Craneway design

Validation observed: activating *Timber design* requires the combination standard group to be "EN 1990 | Timber"
or "EN 1990 | Base + Timber" (error on OK otherwise).

### 4.3 Standards I
Each block = *standard group* combo + *national annex | edition* combo + filter button + "use default" toggle.
Defaults: EN groups with CEN annex.
- **LC classification & combination wizard** — groups: EN 1990 · EN 1990 | Timber · CTE DB-SE · EN 1990 | Road
  bridges · EN 1990 | Cranes · EN 1990 | Geotechnics · EN 1990 | Base + Timber · EN 15512 · DIN 18008 · CEN/TS 19100
  · ASCE 7 · ASCE 7 | Timber · ASCE 7 | Glass · ACI 318 · IBC · CAN/CSA · NBC · NBC | Timber · NBR 8681 · NBR 7190-1 |
  Timber · IS 800 · SIA 260 · SIA 260 | Timber · BS 5950 · GB 55001 | GB 55002 · GB 50009 | GB 50011 · GB 50068 |
  GB 50011 · GB 50007 | GB 50011 · SANS 10160-1 · SANS 10163-1 | Timber · NTC · NTC | Timber · AS/NZS 1170.0 ·
  AS/NZS 1170.0 | Timber · SP 20.13330 · TSC | Steel · TSC. "Additional…" checkbox adds a second standard.
  EN 1990 annexes: CEN 2010-04 (default), UNE, BDS, BS, ČSN, CYS, DIN, DS, ELOT, EVS, I.S., ILNAS, LST, LVS, MS,
  NBN, NEN, NF, NP, NS, ÖNORM, PN, SFS, SIST, SR, SS (2012/2019), STN, TKP, UNI (30 entries, each with edition date).
- **Load wizards** — groups: CTE DB-SE-AE · EN 1991 · ASCE 7 · NBC · SIA 261 · SANS 10160 · NBR 6123 · GB 50009 ·
  IS 875 · AS 1170 · NZS 1170 · SBC 301 · CFE Viento · CIRSOC · NCH 432 · DBN V.1.2-2 · NTC · CR · AzDTN 2.1-1 ·
  AIJ RLB · KBC · TS 498 · SI 414 · KDS 41 · TBC · NBCN · ECP-201 · TCVN 2737 · BNBC · NSCP · MS 1553 · NTE E.020
  · CPCACSV · NSR-10. EN 1991 annexes: 41 (CEN 2015-09 default … UNI 2015-12).
- **Design | standard group** (enabled only when the add-on is active):
  - Concrete design: EN 1992 · ACI 318 · CSA A23.3 · NTC · SP 63.13330 (EN 1992: 35 annexes, CEN 2014-11)
  - Steel design: EN 1993 · AISC 360 · AS 4100 · BS 5950 · CSA S16 · GB 50017 · IS 800 · NBR 8800 · NTC ·
    SANS 10162 · SIA 263 · SP 16.13330 (EN 1993: 36 annexes, CEN 2020-12)
  - Steel design | cold-formed: EN 1993 · AISI S100
  - Timber design: EN 1995 · AS 1720 · CSA O86 · GB 50005 · NBR 7190 · NDS · NTC · SANS 10163 · SIA 265
    (EN 1995: 34 annexes, CEN 2014-05)
  - Geotechnical analysis: EN 1997 · ACI 318 (EN 1997: 34 annexes, CEN 2013-08)
  - Dynamic analysis: EN 1998 · NCSE 02 · AS 1170.4 · ASCE 7 · IBC · ASCE/SEI 41 · AzDTN 2.3-1 · CFE Sismo ·
    CIRSOC 103 · DIN 4149 · DTR-BC 2-48 · GB 50011 · IS 1893 · NBC · NCh 433 · NPR 9998 · NSR-10 · NTC · NTE E.030 ·
    P 100-1 · SANS 10160-4 · SBC 301 · SIA 261 · TBEC (EN 1998: 27 annexes, CEN 2013-05)
  - Aluminium design: EN 1999 · ADM · CSA S157 · GB 50429 (EN 1999: 33 annexes, CEN 2013-12)
- **Activated standards** list (right) with filter by area — lists every document/amendment in force, e.g.
  EN 1990:2002, EN 1990:2002/A1:2005/AC, EN 1991-1-3:2003 (+AC:2009, A1:2015), EN 1991-1-4:2005 (+AC, A1),
  EN 1992-1-1:2004 (+AC:2008, AC:2010, A1:2014), EN 1992-1-2, EN 1998-1:2004 (+AC, A1:2013), EOTA TR060:2017,
  EN 1993-1-1/-1-2/-1-3/-1-4/-1-5/-1-8 with corrigenda/amendments, EN 1995-1-1 … (full exact lists belong to P0-05).

### 4.4 Standards II
- Activated standards (same list) · **Special design | standard group**: Tower design (placeholder group) ·
  Craneway design: EN 1993 / CEN 2009-07 (both disabled — add-ons in development).

### 4.5 Settings and options
- **Model tolerances** [m]: nodes 0.0005 · planes 0.0005 · members 0.0005 · directions 0.0005.
- **Global XYZ axes**: Z downward (default) · Z upward.
- **Local xyz axes**: z downward (default) · z upward · y upward | x · y upward | z.
- **Settings**: gravitational acceleration / mass conversion constant g = 10.00 m/s² (default; list offers 10.00 /
  9.81, editable) with live text "1 kN = 100.0 kg"; North orientation (checkbox + angle φ); start date of the time
  diagram t0 (01.01.2016).
- **Shear centre position**: at centroid (default) · off the centroid.
- **Cost / CO₂ estimation**: currency symbol (€ default, $ …), symbol alignment (after / before value), cost
  adjustment factor 1.000, emission adjustment factor 1.000.
- **Options**: Member representatives · Member-set representatives · Surface cells (disabled) · History
  (disabled) · History of all object activities (disabled) · Activate rule-based link generator (`--` / "1 – Rules
  of 2").

### 4.6 Model parameters / Dependent models / Terrain / History
- **Model parameters**: *Location* table (country, street, postal code, city, latitude [deg], longitude [deg],
  altitude [m]) + map button; *Model parameters* table: model ID (GUID), project ID, client name, company name,
  project name/number/description, model name/number/description, revision number, engineer, checker,
  supervisor, publication standard, design standard; free rows; Excel export/import. Screen:
  `reference/ui/basedata_6_Par_metros_del_modelo.png`.
- **Dependent models**: table of linked sub-models + Excel export.
- **Terrain**: terrain definition `--` / horizontal plane.
- **History**: history data table + Excel export.

Footer buttons: help, units & decimals, open/save base-data templates, database.

**Bar mapping:** P1-04 (model type, axes, gravity, standards, add-on activation, tolerances), P1-01 (units
button), P11-06 (standards breadth — use the lists above as checklist), P11-05 (terrain), P11-04
(representatives), P5-03/P5-04 (combination standard groups), P5-09/P5-10 (load-wizard standards), P8-04
(seismic standards), P9-x (design standards).

---
## 5. "New …" object dialogs

General pattern observed in almost every object dialog:
- Left **List** of existing objects of that type (number + name) with filter combo; the new object appears in
  the list with the next free number (cancelling discards it).
- Header: **No.**, **Name** (auto-generated from parameters unless user-defined — the checkbox next to the name
  switches to a custom name), **Assigned to …** (object numbers, with pick-in-graphic button), **Comment**.
- **Categories** block (type combos) → **Parameters** block (depends on type) → **Options** checkboxes that open
  extra sub-pages ("…" suffix means a further page/tab appears).
- Preview graphic with view buttons (transparent model, axonometric, print graphic).
- Footer: help, units & decimals, defaults (save/load), *OK*, *Cancel*, *Apply*, *Apply & next*.
Screens: `reference/ui/dlg_<object>_<n>_<tab>.png`.

### 5.1 Node — *New node* (tab: Main)
- Node No. (1) · **Node type**: Standard (default) · Between two nodes · Between two points · On member ·
  Reference node No. (`--`).
- **Coordinates**: coordinate system (1 – global XYZ / new…) · **coordinate type**: Cartesian (default) ·
  Cylindrical about X · Cylindrical about Y · Cylindrical about Z · Polar · X, Y, Z [m] = 0.000 (each with pick
  button); toggle for global/relative input.
- **Options**: Support… · Release… · Link to nearby objects… (each adds a sub-page) · Comment.
Bar: P1-05, P3-05.

### 5.2 Member — *New member* (tabs: Main · Cross-section · Stress-strain analysis configuration)
- Member No. · Node No. start / end (`??` until picked) · Geometry type: Straight (curved types only via CAD-BIM).
- **Member type** (default **Beam**): Beam · Rigid · Truss · Truss (N only) · Buckling-restrained brace ·
  Tension member · Compression member · Buckling member · Cable · Joist · Definable stiffness · Coupling
  rigid-rigid · Coupling rigid-hinged · Coupling hinged-rigid · Coupling hinged-hinged · Spring · Damper.
- **Options**: Nodes on member · Connections… (disabled) · Hinges… · Eccentricities… · Support… · Transverse
  stiffeners… · Nonlinearity… · Result intermediate points… · End modifications… · Deactivate for calculation ·
  Cost estimation · CO₂-emission estimation. Preview toggles: show section parts, FE mesh for linear analysis.
- **Cross-section tab**: *Section distribution*: Uniform (default) · Linear · Tapered both sides · Tapered at
  start · Tapered at end · Saddle · Offset both sides · Offset at start · Offset at end · Tapered + offset (both /
  start / end) · Curved · Pitched-cambered beam constant height · Pitched-cambered beam variable height · Fish-belly
  beam · Parabolic … — member length L · **Member rotation**: by angle β (0.00°) or by help node · Section at start
  i (or "create new section") · at end j ("as start") · at internal point k ("as start" / "as end") · material
  (for some member types).
- **Stress-strain tab**: assignment of a stress-strain configuration (`--` / 1 – default / new…).
Bar: P1-06, P2-08 (member types), P4-03 (tapered distributions), P9-12.

### 5.3 Cross-section — *New cross-section* (tab: Main)
- No., Name, Assigned to members.
- **Section type**: Standardised – Steel · Standardised – Timber · Parametric – thin-walled · Parametric – massive I
  · Parametric – massive II · Parametric – bars · Built-up – Steel · Built-up – Timber · Built-up – Composite ·
  **Basic** (default for a blank section = user-entered properties). Material (or "create new material").
- **Section properties (Basic)**: areas A, Ay, Az [cm²]; moments of inertia It, Iy, Iz [cm⁴]; warping Iω [cm⁶];
  principal-axis inclination α (disabled for basic); design wall-thickness reduction factor t_des/t (disabled);
  dimensions b, h [mm] "for non-uniform temperature loads".
- **Options**: Deactivate shear stiffness · Deactivate warping stiffness · Deactivate shear welds (d) · Section
  rotation · Hybrid… (d) · Thin-walled model (d) · US notation for section properties · Cost estimation · CO₂
  estimation · Optimisation (d) · Stress smoothing to avoid singularities (d) · Design wall-thickness reduction (d)
  · Advanced time-dependent concrete properties (d) · FSM symmetry boundary conditions (d). "RSECTION" link
  (external section program).
Bar: P1-07, P4-01..P4-04, P4-06.

### 5.4 Material — *New material* (tabs: Main · Stiffness modification)
- No., Name, Assigned to, Comment. **Material type**: Basic (only option for a user-defined blank material;
  library materials carry types steel/concrete/timber/… — library browser not captured). **Material model**:
  Isotropic | Linear elastic (only licensed model).
- **Options**: User-defined material [✓ fixed] · Time-dependent properties (d) · Temperature-dependent… · Cost
  estimation · CO₂ estimation · Optimisation (d) · User-defined texture…
- **Basic properties**: E [N/mm²] · G [N/mm²] · definition type: E | G | (ν) (default) · E | (G) | ν · E | G | ν ·
  ν [–] · γ [kN/m³] and ρ [kg/m³] · α [1/°C].
- **Stiffness modification tab**: partial factor γM (1.00) · modification type: divisor for E and G (default) /
  multiplier for E and G. Note shown: takes effect only through a *structure modification* assigned to LCs/COs.
Bar: P1-07, P4-05, P6-08.

### 5.5 Nodal support — *New nodal support* (tab: Main)
- Predefined list (1 hinged-fixed, 2 fixed, 3 roller, 4 roller in X', 5 roller in Y'); new = No. 6.
- Coordinate system (global / new) · **Support conditions** per DOF uX, uY, uZ, φX, φY, φZ: checkbox = fixed,
  otherwise spring constant Cu [kN/m] / Cφ [kNm/rad] (0.000 default).
- **Nonlinearity** per DOF (translational): None · Failure if P negative · Failure if P positive · Complete failure
  if P negative · Complete failure if P positive · Partial activity · Diagram · Friction in each of the two other
  directions, in both (PyPz), or in their sum (Py+Pz). Rotational: None · Failure if M neg/pos · Complete failure
  if M neg/pos · Partial activity · Diagram · Stiffness diagram · Scaffolding hinge (φX/φY only).
- **Options**: Specific direction… · Stiffness via fictitious column… · Eccentricities… · Foundations…
Bar: P1-08, P2-02, P6-04, P9-10.

### 5.6 Member hinge — *New member hinge* (tab: Main)
- Default object: "xyz local" with φy, φz released (☐☐☐ ☐☑☑ pattern in the name).
- Coordinate system: local xyz (default) / global / new. Per DOF ux, uy, uz, φx, φy, φz: checkbox = released,
  with spring constant Cu [kN/m], Cφ [kNm/rad].
- **Nonlinearity** (N, Vy, Vz): None · Fixed if negative · Fixed if positive · Partial activity · Diagram · Friction
  (other direction(s), combined, sum) · Plastic | bilinear · Plastic | diagram · Plastic | FEMA 356 rigid ·
  Plastic | FEMA 356 elastic · Scaffolding N | φyφz (N) / Scaffolding diagram (V). Mt: None · fixed neg/pos ·
  partial activity · diagram · stiffness diagram. My/Mz: as Mt + plastic bilinear/diagram/FEMA 356 rigid/elastic ·
  ASCE/SEI 41-17 (table 10-7) RC beam flexure · Scaffolding N | φyφz.
- **Options**: Specific axis direction… (d) · Scissor hinge (d).
Bar: P1-08, P2-02, P6-03, P6-04, P8-07 (FEMA/ASCE 41 plastic hinges for pushover).

### 5.7 Member eccentricity — *New member eccentricity* (tab: Main)
- **Eccentricity type**: Relative to cross-section (default) · Absolute · Relative and absolute.
- **Section alignment**: 3×3 radio grid (top/centre/bottom × left/centre/right), default centre-centre.
- **Options**: Transverse offset from cross-section of another member · Axial offset from adjoining member · Hinge
  position at node (if applicable).
Bar: P1-08, P2-02.

### 5.8 Load cases & combinations dialog (one multi-tab dialog for LC, Action, Design situation, CO)
Top tabs: **Base data · Load cases · Actions · Design situations · Action combinations · Load combinations**
(+ Result combinations when enabled). Each tab has the list on the left and Calculate / Calculate all buttons.

**Base data tab**: "Standards for combination wizard and classification" [✓] · standard group + national annex
(as §4.3) · Additional… · **Options**: Combination wizard [✓] · **Result combinations** [ ] · Parentheses (d) ·
Partial results (d) · Combination names by action category · Generate LCs from construction stages right before
calculation [✓, d] · Automatically assign corresponding load combinations [✓] · Statistics.

**Load case** (Main tab): No. (LC2) + sub-number · name (combo with suggestions) · *To solve* checkbox · **Analysis
type**: Static analysis · Modal analysis · Time-history analysis | accelerogram · Time-history analysis | time
diagrams · Response spectrum analysis · Static analysis settings (SA1/SA2/SA3) · **Action category** (per standard,
EN 1990 shown): Permanent · Permanent/imposed · Prestress · Imposed loads cat. A residential · B offices ·
C congregation · D shopping · E storage · F traffic ≤ 30 kN · G traffic ≤ 160 kN · H roofs · Snow/ice H > 1000 m ·
Snow/ice H ≤ 1000 m · Wind · Temperature (non-fire) · Accidental · Seismic · None · **Self-weight** active +
factors X/Y/Z · Self-weight for concrete foundations · **Load duration** (timber): Permanent · Long · Medium ·
Short · Instantaneous · **Options**: Consider imperfection (+ IC) · Structure modification (+ SM) · Calculate
critical load (Structure Stability add-on, + stability settings) · **Special options**: Consider initial state
from (LC/CO) · Consider construction stage (d) · Import elastic support coefficients from (d) · Consider member
lining (d).

**Action** (tabs Main · Assignment): No., name, active · action category (per standard) · **action type**:
Simultaneously (default) · Alternatively · Differently · assignment of load cases.

**Design situation** (tabs Main · Overview): No. (DS8) · name · active · *Activate for*: Stress-strain · Concrete ·
Steel · Timber · Aluminium design · Concrete foundations · **Design situation type** (EN 1990 + timber group):
ULS (EQU) persistent & transient · ULS (EQU) accidental ψ1,1 / ψ2,1 · ULS (EQU) seismic · ULS (STR/GEO) persistent &
transient Eq. 6.10 (+ variants "– permanent/long/medium/short/instantaneous" for timber load duration) · Eq. 6.10a
& 6.10b · Eq. 6.10a-mod & 6.10b · ULS (STR/GEO) accidental ψ1,1 / ψ2,1 · accidental fire ψ1,1 / ψ2,1 · ULS
(STR/GEO) seismic · Seismic/mass combination ψE,i · ULS (FAT) fatigue · SLS characteristic – integrity · SLS
characteristic – comfort · (SLS quasi-permanent, base characteristic/frequent/quasi-permanent seen in defaults) ·
**Options**: combination wizard to use · Consider inclusive/exclusive load cases (+ relationship) · Different
materials. Overview tab: generated combinations filtered by user-defined / generated / load combinations /
result combinations. "Copy selected design situations" button.

**Load combination** (tabs Main · Assignment · Corresponding CO): generated COs appear automatically (e.g. CO1
1.35·LC1 for DS1, CO2 0.60·LC1, CO3 1.60·LC1 …). Fields: No., sub-No., name (formula), to solve · analysis type
(static) + static analysis settings · design situation · load duration · options (imperfection, structure
modification, critical load) · special options (initial state, construction stage, elastic support
coefficients) · **Assignment** table: factor × LC × action category. "Standard" button.

**Result combinations**: menu entries disabled until *Result combinations* option is enabled in Base data
(not opened in this session).
Bar: P5-01, P5-02, P5-03, P5-05, P6-06, P8-01.

### 5.9 Combination wizard — *New combination wizard* (tabs: Main · Standard options)
- **Generate**: Load combinations (nonlinear analysis) (default) · Result combinations (linear analysis).
- Static analysis type + settings (SA1/SA2/SA3/new…).
- **Options I**: Stability analysis · Consider imperfection cases · Consider initial state · Consider structure
  modification. **Options II**: User-defined action combinations · Favourable permanent actions · Reduce number of
  generated combinations. Result-combination sub-options.
- Standard options tab: standard-specific parameters (EN 1990 + annex).
**Relationship between load cases** (tabs Inclusive LCs · Exclusive LCs): No., name ("Standard"), assigned to
design situations, comment, inclusive/exclusive LC groups.
Bar: P5-03, P5-05.

### 5.10 Static analysis settings — *New static analysis settings* (tabs: Main · Basic settings)
- **Analysis type**: Geometrically linear (default) · Second order (P-Δ) · Large deformations. Iterative method
  for nonlinear analysis (Newton-Raphson for the default 2nd-order/large-deformation settings; combo disabled for
  linear) · max. number of iterations (100) · number of load increments (1).
- **Options I**: Modify standard precision & tolerance settings… · Ignore all nonlinearities.
- **Options II**: Modify loading by multiplier k · Divide results by load factor · Displacements due to "pipe
  internal pressure" member loads (Bourdon effect) · Consider favourable effects due to tension in members · Save
  results of all load increments.
- **Basic settings tab**: Permanent-load ratio (d) · 2nd-order options: refer internal forces to deformed
  structure for Vy/Vz, N, My/Mz · **Mass-to-load conversion**: mass active + factors X/Y/Z.
Bar: P2-xx (linear), P6-01, P6-02.

### 5.11 Stability analysis settings (tabs: Main · Eigenvalue method)
- Number of lowest eigenvalues (4 / 10 in defaults) · **Type**: Eigenvalue method (linear) (default) ·
  Incremental method with eigenvalue analysis (nonlinear) · Incremental method without eigenvalue analysis
  (nonlinear).
- **Options I**: Consider favourable effects due to tension [✓]. **Options II**: Find eigenvectors beyond a
  critical load factor f0 · Calculate without load for instability check via mode shape · Minimum initial
  prestress for cables/membranes ε_min = 0.01 ‰ [✓] · Show local torsional rotations of members if > φx.
- **Eigenvalue method**: Subspace iteration · Shifted inverse power (default) · matrix type: Standard (default) /
  Unit (for checking precision).
Bar: P8-01, P8-02.

### 5.12 Modal analysis settings (tabs: Main · Settings)
- Options: find modes above frequency f [Hz] · **Mass matrix type**: Diagonal · Consistent (default) · Unit ·
  active mass directions X/Y/Z and rotations about X/Y/Z (all ✓).
- **Number of modes**: User-defined (n = 4 / 10 defaults) · Automatically to reach effective modal mass factors ·
  Automatically up to max natural frequency. **Eigen solver**: Subspace iteration · Shifted inverse power (default).
- **Settings tab**: mass conversion: Z components of loads (default) · Z components in gravity direction · full
  loads as masses · Neglect masses: none / at all fixed nodal & line supports / user-defined… (d) · minimum initial
  strain for cables/membranes.
Bar: P8-03.

### 5.13 Spectral analysis settings (tab: Main)
- Modal combination: SRSS (default) · CQC · Absolute sum; CQC damping: constant for all modes (D) / per mode.
- Periodic-response combination rule · Include missing masses (+ rule) · Use equivalent linear combination ·
  Zero-period acceleration: per spectrum ZPA = RS(T=0) / spectral acceleration of last calculated frequency /
  user-defined.
- **Directional components**: SRSS (default) · Weighted sum (100 % / x %) · Absolute sum.
Bar: P8-04.

### 5.14 Time-history analysis settings (tabs: Main · Calculation parameters · Damping)
- **Method**: Linear modal · Linear implicit Newmark (default) · Nonlinear explicit | geometrically linear ·
  Nonlinear explicit | large deformation. Time step: user-defined · divide saved steps by … · t_max = 26.000 s ·
  saved Δt = 0.010 s.
- Calculation parameters: mass conversion (Z components / Z in gravity direction / full loads) · neglect masses
  (at all fixed supports / user-defined / none) · mass matrix Diagonal / Consistent (default) / Unit · active
  directions & rotations.
- **Damping**: Rayleigh (α, β) or computed from Lehr damping of the two dominant modes (frequencies + Lehr ratios).
Bar: P8-05, P8-06.

### 5.15 Pushover analysis settings / Optimisation settings
- Pushover: see §5.23. Default object "PA1 – limit deformation | u_dir 300 mm".
- **Optimisation settings** (tab Main): active · name · number of optimisation mutations · **Target value**: min
  total weight WΣ (default) · min vector displacement |u| · min member deformation · min cost · min CO₂ · min /
  max global parameter · **Optimiser**: all mutations · random mutations · particle swarm (default) · ant colony ·
  mutation percentage (1 … 100 %, default 10) · option: pre-calculate sensitivity coefficients.
Bar: P8-07, P11-03.

### 5.16 Imperfection case — *New imperfection case* (tabs: Main · Assignment)
- No. (IC1), name, active · **Imperfection type**: Local imperfections (default) · Notional loads from a load case
  · Initial sway via table · Static deformation · Buckling mode · Dynamic mode shape · Group of imperfection cases.
- Option: Consider for generated load combinations [✓]. Assignment tab: LCs/COs to assign.
Bar: P6-06.

### 5.17 Member load — *New member load* (tab: Main)
- Load case · Assigned to members · No.
- **Load type**: Force · Moment · Mass · Temperature · Temperature change · Axial strain · Axial displacement ·
  Precamber · Initial prestress · Displacement · Rotation · Pipe content – full · Pipe content – partial · Pipe
  internal pressure · Rotary motion · Lining – contour · Lining – polygon.
- **Load distribution** (Force): Uniform · Uniform – total · Concentrated – 1 · Concentrated – n× · Concentrated –
  2×2 · Concentrated – 2× · Concentrated – varying · Trapezoidal · Tapered · Parabolic · Varying · Varying in Z.
- **Coordinate system**: local xyz · principal xuv · global XYZ · new… · **Direction** (global): XL, YL, ZL (true
  length) · XP, YP, ZP (projected); local: x, y, z.
- Magnitude p [kN/m] (0.000).
- **Options**: Relative to member list · Distance from member end · Load over total member length · Eccentricity…
  · Separate mass components · Import support reaction… · Show on opposite side.
**Member-set load**: same lists (load types, distributions, coordinate systems), referring to member sets.
Bar: P2-04, P5-06, P5-12.

### 5.18 Nodal load / Imposed nodal deformation / Additional foundation load
- **Nodal load**: load case · load type: Force · Moment · Components · Mass · coordinate system (global/new) ·
  direction X/Y/Z · F [kN] · options: specific direction… · force eccentricity… · separate mass components ·
  rotational mass · shifted display… · import support reaction… · show on opposite side.
- **Imposed nodal deformation**: load case · supported nodes · uX', uY', uZ' [mm] · φX', φY', φZ' [rad].
- **Additional foundation load**: load case · type: Surface load · Line load · Point load · coordinate system
  local xyz / global · direction z · magnitude p.
Bar: P2-05, P9-10.

### 5.19 Other types for nodes / members
- **Nodal link**: search method: nearest objects · nearest parallel to X / Y / Z · link to: only the 1 nearest
  object · all nearest · all within search area · defined number · allowed targets: nodes [✓] / members · options:
  exclude objects…, include related objects · connection type: member hinge at link start / end · search radius r
  (1.000 m default name).
- **Member connection**: connection type "Angle-Angle" · create eccentricity automatically [✓].
- **Member support** (continuous elastic support along member): translational ux, uy, uz with spring Cu,x/y/z;
  shear sx, sy, sz with Cs,x/y/z; rotational φx with Cφ,x; nonlinearity per direction: uz → none / failure if
  contact stress negative in z / positive in z / shear panel in z; uy → none / shear panel in y; φx → none /
  rotational restraint about x · option: eccentricity…
- **Member transverse stiffener**: list of stiffeners (type & position table, Excel import/export) → resulting
  warping spring Cω.
- **Member stiffness modification**: type: multiplication factors of partial stiffnesses, weight and mass ·
  factor of total stiffness (k = 1.00, default) · ACI 318-19 Table 6.6.3.1.1(a) concrete · CSA A23.3-19 Table
  10.14.1.2 concrete · AISC 360-22 / 360-16 / 360-10 C2.3 steel · CSA S16-24 / S16-19 O.2.4 steel · CSA S136-16
  C1.1.1.3 · AISI S100-16 C1.1.1.3. Assigned via structure modifications.
- **Member nonlinearity**: Failure under tension (default) · Failure under compression · Failure under tension with
  slippage · Failure under compression with slippage · Slippage · Tearing (failure by tension) · Yielding under
  tension · Failure by compression · Yielding under compression · Failure · Yielding.
- **Member result intermediate points**: uniform distances [✓] with n divisions (default name "3 | relative |
  0.25 | 0.50 | 0.75") · absolute distances · division ordinates table.
- **Member definable stiffness**: GIt, EIy, EIz, EA, GAy, GAz; self-weight parameters γ, A; principal-axis
  rotation α; thermal expansion α_T; dimensions b, h.
- **Member spring**: definition: partial activity (default) / diagram · self-weight definition: mass / mass per
  length / specific weight · axial stiffness · negative & positive zones each: complete · fixed from release
  displacement ux · failure from release force N · yielding from release force N (+ slippage).
- **Member shear panel**: trapezoidal sheeting (default) · bracing · trapezoidal sheeting and bracing · define
  S-prov · sheeting name, fastening each rib / every second rib · panel length ls · beam length (auto) · beam
  spacing s · shear-panel coefficients K1, K2.
- **Member rotational restraint**: continuous (default) · discontinuous · manual · sheet material/name/position
  (positive/negative) · C_D,A method EN 1993-1-3 Table 10.3 · continuous-beam effect: end panel / inner panel ·
  section deformation C_D,B [✓] · E, t, I_eff, rib spacing bR, flange width bT, C100 = 5.20, beam spacing s = 3.0 m,
  load introduction A = 1.0.
Bar: P1-08, P2-08, P6-03, P6-08, P9-01 (shear panels/rotational restraints for LTB), P7-05.

### 5.20 Special objects
- **Structure modification**: name, assigned to LCs/COs · modify stiffnesses (materials, sections, members,
  supports, hinges… via tables) · deactivate objects… · deactivate nonlinearities.
- **Nodal release**: release type (new…) · released objects (members) · generated released nodes · release
  position: original node / released node · deactivate release · define release type per node.
- **Nodal release type**: like member hinge (local/global CS, ux…φz with spring constants and same nonlinearity
  lists incl. scaffolding) + warping w · local axis system: member.
- **Rule-based link generator**: rule set, parameters (default "Rules of 0").
Bar: P6-08, P1-08, P2-02.

### 5.21 Load wizards
- **Member loads from area load** (tabs Main · Geometry · Tolerances): magnitude p · generate in LC · load
  distribution: Uniform · Linear · Varying in X · Varying in Y · Varying in Z · coordinate system: local z / global
  / new · direction XA, YA, ZA (true area) · XP, YP, ZP (projected) · options: ignore new members · smoothed
  concentrated load · consider member eccentricity · consider section distribution · load distribution factors… ·
  geometry: area of application: fully closed plane / void (only on members); remove influence of members /
  members parallel to … · tolerances Δz, Δs: absolute by distance / relative by angle.
- **Member loads from free line load** (tabs Main · Excluded members · Tolerances): magnitude p, nodes defining
  the line, distribution uniform/linear, CS local z / global, direction XL…ZP, same options & tolerances.
- **Snow loads** (tabs Main · Parameters · Load cases · Results · Tolerances): standard EN 1991 | CEN 2015-09 ·
  roof type: Flat/mono-pitch · Duo-pitch · roof corner nodes A, B, C, D · options: partial areas, lock loaded
  objects, load distribution factors.
- **Wind loads** (same tabs): structure definition: Buildings · Canopies · type: vertical walls with flat/mono-pitch
  roof · vertical walls with duo-pitch roof · flat/mono-pitch roof · duo-pitch roof · base nodes I, J, K, L · roof
  nodes A, B, C, D · same options.
(Parameter tabs require geometry and were empty.) Bar: P5-07, P5-08, P5-09, P5-10.

### 5.22 Dynamic loads
- **Response spectrum**: definition: user-defined (period/acceleration table, ΔT generator, Excel I/O, lin/log
  axes) · generate from accelerogram · according to standard (EN 1998-1 | CEN | 2013-05 …).
- **Accelerogram**: user-defined (time/acceleration table per X/Y/Z, Δt, Excel I/O) · from library.
- **Time diagram**: user-defined (time/multiplier table) · function · diagram start: zero / constant · end: zero /
  constant.
Bar: P8-04, P8-05.

### 5.23 Pushover analysis settings (tab: Main)
- Progressive load increase: max. number of load increments · initial load factor k0 = 1.000 · load-factor
  increment Δk = 0.100 · refinement of last increment.
- Stop condition: limit deformation u_dir = 300.0 mm · end of capacity curve: Limit deformation (default) /
  Collapse · automatic selection of top node [✓] or control node No.
- Option: iterative procedure if difference between d_m* and d_t* exceeds ε = 5.00 % [✓] (N2-method target
  displacement iteration).
Bar: P8-07.

### 5.24 Design supports and design diagrams
- **Design support** (support width for design, e.g. shear at supports / deflection reference): type: General ·
  Concrete · Steel · Timber · per local axis z/z' and y/y': active, support width w = 300 mm, support depth d
  (or from member section width/height), support from edge: +z / −z / both, active for deflection design.
- **Design diagram** (tabs Main · Table · Diagram): diagram type: 2D basic · 2D convergence diagram (default) ·
  2D pushover ADRS · 2D group · 2D chained-analysis diagram · 2D polar diagram · source analysis: static ·
  nonlinear stability · pushover · LC/CO · horizontal axis result type (increment/iteration, max deformation) ·
  vertical axis (max deformation u_max / φ_max).
Bar: P7-02, P8-02, P8-07, P9-13.

### 5.25 Design add-on input objects
- **Effective lengths** (steel; concrete and aluminium dialogs identical in structure) (tabs Main · Nodal
  supports & effective lengths): name "Standard" · consider effective lengths for: flexural buckling about y/u
  (major) [✓] · about z/v (minor) [✓] · torsional buckling [✓] · lateral-torsional buckling [✓] · **Mcr
  determination**: eigenvalue method (default) / user-defined · buckling axes: principal y/u & z/v [✓] /
  geometric y, z · option: import from stability analysis · second tab: nodal supports table (intermediate nodes,
  different properties [✓]) and effective-length coefficients (absolute values option).
- **Boundary conditions** (steel, for LTB eigen-analysis) (tabs Main · Nodal supports · Member hinges): definition
  type "2D – 4 degrees of freedom" · coordinate system: member/member-set system · nodal supports and hinge
  releases tables.
- **Member local section reductions** (steel/timber/aluminium): table of reductions (type & position, Excel I/O).
- **Member transverse welds** (aluminium): table of welds (position & type).
- **Concrete durability** (tabs Exposure classes · Concrete cover options): exposure classes for reinforcement:
  no risk (X0) · carbonation XC1 dry or permanently wet (default) · XC2 wet rarely dry · XC3 moderate humidity ·
  XC4 cyclic wet/dry · chlorides (XD) · sea-water chlorides (XS); for concrete: freeze/thaw (XF) · chemical (XA) ·
  abrasion (XM). Cover options: structural class per EN 1992-1-1 4.4.1.2(5) Table 4.3N with modifiers (100-year
  life, slab geometry, special quality control, air entrainment > 4 %) or user-defined; durability reductions
  Δc_dur,st (stainless) and Δc_dur,add (additional protection) per 4.4.1.2(7)/(8); deviation tolerance Δc_dev per
  4.4.1.3 (+ uneven surfaces 4.4.1.3(4)).
- **Timber service class**: 1 dry · 2 humid · 3 very humid.
- **Timber screw** (reinforcement at design supports): type fully threaded screw · root/outer diameter, screw
  and thread length · material: fy, fu, E · reference density, characteristic withdrawal strength · placement
  limits (min spacing, min edge distance in d).
- **Isolated footing** (tabs Main · Geometry · Reinforcement · Concrete cover · Plate reinforcement · Soil
  properties · Geotechnical configuration · Concrete configuration): footing type: plain footing · unreinforced
  footing · bucket foundation smooth/rough walls · pocket (chalice) foundation smooth/rough walls · stepped footing
  · unreinforced stepped footing · reinforcement material (B500S(A) default) and type (mesh + bars / mesh / bars)
  · cover via durability objects per face · soil: backfill layers (regions A/B), drained/undrained, definition
  single-layered / multi-layered / borehole · design configurations.
- **Borehole**: position X, Y, Z · ground level · soil layers table · groundwater (ordinate, groundwater level).
Bar: P9-01..P9-07, P9-10, P9-04 (durability/cover), P9-06 (service class).

### 5.26 Guide objects (sample)
- **Coordinate system**: types: offset XYZ · 3 points (default for new) · 2 points + 1 angle · 1 point + 3 angles
  (origin, point on +U, point in +UW plane).
- **Building grid**: types Cartesian / inclined / cylindrical / spherical (defaults exist); grid-line coordinates
  per axis as absolute distance or spacing, labels (A…, 1…, a…), origin X0/Y0/Z0 (or at node), line start/end
  extensions, options: lock in graphic, include in "show whole model", grid points, grid lines, labels,
  dimensions, specific grid…
Bar: P3-10, P1-05.

### 5.27 Not opened / disabled in an empty model
Member set (needs members), member / member-set imperfections (need members), timber effective lengths (menu
timing failure — same structure as steel), construction stages and action combinations (disabled: no
construction-stage add-on / option), wind simulation, wind profile/rose, import support reactions wizard,
material & section **library browsers**, steel/concrete/timber design *configurations* (ULS/SLS/fire settings
per add-on), result dialogs.

---

## 6. Calculation

- **Analysis types available** (as LC/CO analysis types and settings objects): static (geometrically linear,
  2nd-order P-Δ, large deformations; Newton-Raphson etc.), structure stability (linear eigenvalue, incremental
  with/without eigenvalue), modal, response spectrum, time history (linear modal, linear implicit Newmark,
  nonlinear explicit linear/large-deformation), pushover, optimisation; design add-ons run separately
  (*Calculation › Design add-ons*).
- **To calculate…** dialog (tab "Load cases / load combinations / add-ons"): two lists *Not calculated* ↔
  *Selected for calculation* with filter combo (all, user-defined, generated, LCs, DSs, COs, by analysis type, by
  static settings, by action category, by design situation). Screen `reference/ui/dlg_calc_tocalc_1_*.png`.
- **Member divisions for calculation** (tab General): number of divisions for result diagrams = 10 · for special
  member types (cable, elastic foundation, haunch, nonlinearity, torsional warping, pile) = 10 · for max/min
  determination = 10 · activate member divisions for 2nd-order/large-deformation, stability, dynamics,
  imperfections, initial deformation from other LC/CO [✓]. Screen `reference/ui/dlg_calc_member_div_1_General.png`.
- Cloud calculation, Extranet calculation jobs, Calculate dependent sub-models (model hierarchy).
- Settings dialogs for each analysis type: see §5.10–§5.15, §5.23.
Bar: P2-06 (divisions), P3-12 (calc UI, selection), P6-01/02, P8-01..P8-07, P11-03.

## 7. Units, tolerances, program options

- **Units and decimals** dialog: category tree — Materials · Cross-sections · Model · Loads · Imperfections ·
  Results · Dimensions · Aluminium objects · Timber objects · Static analysis · Stability analysis · Construction
  stages · Dynamic analysis · Stress-strain analysis · Aluminium design · Concrete design · Concrete
  reinforcement · Steel design · Steel objects · Timber design · Concrete foundations · RSECTION; per quantity: unit
  + decimals (editable grid, not dumped). Bar: P1-01.
- *Edit › Model tolerances* opens Base data › Settings & options (§4.5).
- **Program options** (tabs Options · Settings; screen `reference/ui/dlg_program_options_1_Opciones.png`):
  3D graphics (multisampling, animated view changes, simple view manipulation) · Selection (navigator↔graphic sync,
  background add-on selection, preselect related, blur effect, select members/sets related to representatives) ·
  Work plane & grid (same grid in all windows, grid preview outside work plane) · Connect members (copy properties
  to created members, auto-connect) · Display (structural object position info, small numbers exponential, full
  section/material description, warning for cancelled dialog input, min/max symbols in tables, whole model in 3D
  preview) · Save (auto-save to backup [periodically prompts "select data to save": input data / results / reports,
  preview, save as version, as copy, comment], save after calculation) · Misc (reload last models, delete unused
  nodes on import, load last saved basic objects into new model, validate objects on selection, auto-generate
  representatives, dynamic "Display" navigator, object-properties tool for creation templates) · Diagnostic data ·
  API and web service. Bar: P3-01, P1-10 (auto-save/backup/versions).

---

## 8. Coverage summary and gaps

Covered: complete main menu (no-document and document states), table-dock menus and table catalogue,
toolbar groups, navigator Data/Display/Views trees, Base data (all 9 tabs incl. full standard-group and
national-annex lists), ~60 object/settings/wizard dialogs with tabs, options and combo lists.

Not reached in pass 1 (and why) — **pass 2 (2026-12-05) closed most of these, see §10 and
`docs/inventory/design_config.md`, `docs/inventory/content.md` §3/§4/§7**:
- **Navigator Results / Printout report tabs, Results menu content, result dialogs and result tables** — require
  a calculated model; building one through chained UI dialogs was out of scope for this pass. → §10.
- Material / section **library browsers** and the section-type sub-dialogs (parametric, built-up). → content.md.
- **Design add-on configuration dialogs** (ULS/SLS/fire configurations, design situations per add-on, design
  run/results windows). → design_config.md.
- Display-navigator content for non-empty models (RSTAB only lists applicable branches).
- Some numeric spin-box defaults (UIA limitation) — names of default objects encode most of them.
- Table-dock group/category combos do not expose items to UIA (captured via *Go to* menu instead).

## 9. Bar TASKLIST mapping (quick index)

| Section | TASKLIST IDs |
|---|---|
| §0–1 shell, menus, toolbars | P3-01, P3-03, P3-04, P3-05, P3-06, P3-10, P3-11, P1-09, P7-06, P7-07, P10-01, P10-02, P10-04, P11-01, P11-02 |
| §2 navigator | P3-07, P3-11, P1-02 |
| §3 tables | P3-08, P7-03, P10-02 |
| §4 base data | P1-04, P1-01, P11-04, P11-05, P11-06, P5-03, P5-04, P5-09, P5-10, P8-04, P9-x |
| §5.1–5.7 structure objects | P1-05, P1-06, P1-07, P1-08, P2-02, P2-08, P4-01..06, P6-03, P6-04 |
| §5.8–5.9 LC/CO/DS/RC, wizard | P5-01, P5-02, P5-03, P5-05 |
| §5.10–5.15, 5.23 analysis settings | P6-01, P6-02, P8-01..P8-07, P11-03 |
| §5.16 imperfections | P6-06 |
| §5.17–5.18 loads | P2-04, P2-05, P5-06, P5-12, P9-10 |
| §5.19–5.20 member types / special objects | P1-08, P2-08, P6-03, P6-08, P7-05, P9-01 |
| §5.21 load wizards | P5-07, P5-08, P5-09, P5-10 |
| §5.22 dynamic loads | P8-04, P8-05 |
| §5.24–5.25 design objects | P9-01..P9-07, P9-10, P9-13 |
| §6 calculation | P2-06, P3-12 |
| §7 units/options | P1-01, P1-10, P3-01 |

---

## 10. Results (pass 2, P0-11)

> Captured 2026-12-05 on a **scratch copy** of the bundled example `Steel Structures\Example-01-EN-CEN.rs9`
> (2D roof truss, HEB/SHS members, S355, 7 LCs, generated COs, Steel design EN 1993 | CEN | 2015-06 with
> design situations DS1 ULS 6.10 and DS2 SLS characteristic). *Calculation › Calculate all* ran the static
> analysis **and** the steel design in a few seconds. The copy was closed with "Save changes? → No" (the file on
> disk is unchanged). Screens: `reference/ui/pass2/` (git-ignored). Same method as pass 1 (UIA tree + PrintWindow);
> Qt tree rows were read through the tree's UIA *GridPattern* (all rows incl. off-screen ones) and expanded by
> mouse messages posted to RSTAB's own window. Table grids are **not** exposed to UIA, so table column headers
> were read from cropped screenshots. Lists below contain only what the example exercises (e.g. only the
> steel check types that occur in this model).

### 10.1 Navigator – Results tab
A new bottom tab (4th tab, "Results") appears once results exist. Its header combo selects the **result
category** = analysis type or design add-on that has results (here: *Static analysis*, *Steel design*), with
◀ ▶ buttons. The tab has two trees: upper = *what* to show (radio/check items), lower = *how* to show it.

**Static analysis – what to show**
```
Global deformations: |u| (default) · uX · uY · uZ · φX · φY · φZ
Members
  Local deformations: ux · uy · uz · φx · φy · φz
  Internal forces: N (default) · Vy · Vz · MT · My · Mz
  Strains: εx · γxy · γxz · κx · κy · κz
  Stresses
    Basic stresses: σx · τxy · τxz
    Elastic stress components: σx(N) · σx(My) · σx(Mz) · σx(N+My) · σx(N+Mz) · σx(My+Mz) · σx(N+My+Mz) ·
      σx,tot · τxy(Vy) · τxy(Vz) · τxz(Vy) · τxz(Vz) · τxy(Vy+Vz) · τxz(Vy+Vz) · τ(MT) · τ(Vy+Vz) · τtot
    Elastic equivalent stress: σeqv,von Mises · σeqv,Tresca · σeqv,Rankine
Support reactions
  Nodal supports: Local (default) / Global · Px · Py · Pz (on) · Mx · My · Mz
  Resultant: P · Components PX · PY · PZ · MX · MY · MZ
```
(The *Result diagrams* window additionally offers **Contact forces** px · py · pz · mx for members.)

**Static analysis – how to show (display options)**
```
Result values [on] (units) · Title information [on] · Max/min information [on]
Deformation: Members (lines / section / coloured section [+separation lines] / extremes / local torsional
  rotations) · Node displacements (connection lines) · Extreme displacement (connection line)
Members: two-coloured · with diagram (default) · without diagram · coloured section (+separation lines) ·
  filled result diagram [on] · hatching [on] · section cuts · plastic-stress smoothing [on] · inner edges ·
  all values · extreme values · results on couplings · results at intermediate points (+values) · draw in
  plane of active view
Dimensioning: results on members
Display type: Iso-surfaces (default; separation lines, grey zone transparent / 1‰ / 2‰ / 5‰ / 1% / 2% / 5% /
  10% / 20% / 50%, smooth colour transition with smoothing level standard / fine / finest, incl. grey zone,
  transparent) · Iso-lines · Off
Support reactions: with sign
Result sections & versions: global extremes [on] · local extremes · all values · actual [on] · planar
  distribution constant (mean) / linear · filled diagram · hatching · draw in foreground
Clipping planes: contours
```

**Steel design – what to show**
```
Design situations: max of all DSs (default) · max of selected DSs › DS1 ULS (STR/GEO) 6.10 · DS2 SLS char.
Design checks
  On members
    Ratio envelope › max of all values › max of all checks (default) | max of all checks without errors ·
                    max of selected checks
    Ultimate limit state
      Section checks: SP1100.00 tension EN 1993-1-1 6.2.3 · SP1200.00 compression 6.2.4 · SP3100.02 shear
        in z 6.2.6(2) plastic · SP4100.03 bending about y 6.2.5 plastic · SP6500.02 bending y + axial + shear
        6.2.9.1/6.2.10 plastic
      Stability: ST1100.00 flexural buckling about principal y 6.3.1 · ST1300.00 flexural buckling about
        principal z 6.3.1 · ST2100.00 lateral-torsional buckling 6.3.2.1 · ST3100.00 bending + buckling about
        principal axes 6.3.3 · ST4100.01 compression and/or bending 6.3.4 general method
    Serviceability limit state: SE0100.00 negligible deflections · SE1100.00 deflection in z direction
Additional member results
  Mode shapes (from the LTB eigen-analysis): per selected check (default) / per governing check / per single CO
  Section classification of members: max of all COs / per single CO
```
Check IDs follow a pattern *family letters + 4-digit number + .variant* (SP = section proof, ST = stability,
SE = serviceability). Display options for design add-ons are the same tree minus deformation/support items,
plus *Mode-shape scaling*.
Bar: P7-02, P9-13 (check-type catalogue/IDs), P9-01, P9-02. Screens `03_navres_exp.png`, `04_nav_steel.png`.

### 10.2 Navigator – Display tab with a model (only applicable branches are shown)
In addition to the empty-model tree of §2.2:
- **Model › Basic objects**: Nodes (by node type: standard, between two nodes, between two points, on member)
  · Members: *member types* filter (beam, rigid, rib, truss, truss N-only, BRB, tension, compression,
  buckling, couplings ×4, cable, cable on pulleys, spring, damper, result beam, result line, load transfer,
  joist, definable stiffness) · rib section · member orientations · member axis systems xyz / xuv / auxiliary
  x'y'z' (+indices) · centre lines · bottom fibres · outlines (+fill) · material name · section name ·
  integration zone · colour-distinguished front faces · Member sets: axis systems, continuous members
  (+orientation), member groups, generated sets, name.
- **Types for nodes**: nodal supports (axis systems + indices, spring constants + units, columns).
- **Types for members**: hinges (+descriptions), eccentricities, design supports.
- **Steel design**: effective lengths (supports in principal / geometric axes, support axes, spring constants,
  descriptions, factors k_y/u, k_z/v, k_y, k_z, k_T, lengths L_cr,y/u … L_cr,T) · boundary conditions.
- **Loads**: object loads › nodal loads / member loads (+load axis systems).
- **Numbering**: per object family incl. member / material / section numbers and steel-design objects.
- **Colours of rendered objects by** › *object property*: node (display properties, node type, coordinate
  system, support type) · member (material, member type, rotation type, section distribution, **section**
  (default), hinge type, eccentricity type, steel effective-length type) · member set; layers; visibilities.
- **Rendering**: model wireframe/solid (transparent; members as centroid axes / outlines / sections /
  sections with edges) · supports (empty / transparent / transparent with edges) · loads (empty /
  transparent fill) · shading of results · lighting (main + 5 lights, dynamic shadows, results) · reference
  environment. **Preselection**.
Bar: P3-11, P3-07.

### 10.3 Results menu and result toolbar
*Results* menu (model with results): Result table manager… · Deformations [toggle] · Result animation ·
Results on members [toggle] · Support reactions [toggle] · Result diagrams for selected members… · … for
selected member sets… · Display options › iso-surfaces / iso-lines / off · Delete all results. (The toggles are
disabled while a design add-on is the active result category.) *View* keeps *Show results* / *Show result
values*. The calculated example also shows the *Results* toolbar and a **Control panel** dock (§10.6).
Bar: P7-02, P3-12.

### 10.4 Result tables
Result tables live in the normal Tables dock; the first combo switches the **group** (Structure, …, *Static
analysis*, *Calculation overview*, *Steel design*, *Parts lists* …), the second the table **category**, a third
combo the LC/CO/DS (static) – each with ◀ ▶. Each table has bottom tabs for its sibling tables ("3 of 6").
The **Result table manager** dialog defines *table sets* (set list with new/copy/rename/delete) and per result
category a check-tree of which tables are visible.

Table catalogue (all tables offered by the manager; ✔ = also present in the example's *Go to* menu):

| Category | Group | Tables |
|---|---|---|
| Static analysis | Overview | Summary ✔ · Calculation diagrams |
| | Results by node | Global deformations ✔ · Support forces ✔ · Support forces with foundation load |
| | Results by member | Global deformations ✔ · Local deformations ✔ · Local plastic deformation ratios · Internal forces ✔ · Strains ✔ · Contact forces · Internal forces by section ✔ · Internal forces by member set ✔ · Member hinge deformations · Member hinge forces |
| Calculation overview | Overview | Calculation overview ✔ (all add-ons, ratio filter) |
| Parts lists | Structure | Members by material ✔ · Member sets by material ✔ · All by material ✔ |
| Steel design | Overview | Errors and warnings · Invalid / deactivated ✔ |
| | Stress ratios on members | by design situation · by loading · by material · by section · by member · by member set · by location (all ✔) |
| | Stress ratios on member representatives | by DS · loading · material · section · representative member · location |
| | Stress ratios on member-set representatives | by DS · loading · material · section · representative set · location |
| | Governing results | Internal forces by member ✔ · by member end ✔ · by member set ✔ · by member-set end ✔ · by representative member / end · by representative set / end · Governing loading ✔ |
| | Slenderness | by member · by member set · by representative member · by representative set (off by default) |
| | Seismic requirements | Stability bracing by member / set · Moment-frame connection by member / set · Brace connection by member / set · BRB connection by member / set |
| | Input data (tables) | Design situations · Objects to design · Objects to exclude · Materials · Sections · Effective lengths · Boundary conditions · Local section reductions · ULS configurations · SLS configurations · Fire-resistance configurations · Members · Member sets |

Column layouts (read from screen; units as displayed with the default unit set):
- **Summary**: Description · Value · Unit · Notes (rows: sum of loads / sum of support forces per direction …).
- **Nodes | Global deformations**: Node No. · |u| · uX · uY · uZ [mm] · φX · φY · φZ [mrad] · Node comment.
- **Nodes | Support forces**: Node No. · PX · PY · PZ [kN] · MX · MY · MZ [kNm] · Node comment.
- **Members | Global / Local deformations**: Member No. · Node No. · Location x [m] · (marker column) · |u| ·
  ux/uX · uy/uY · uz/uZ [mm] · φx · φy · φz [mrad] · Section (material) | member comment.
- **Members | Internal forces**: Member No. · Node No. · Location x [m] · (extreme marker) · N · Vy · Vz [kN] ·
  MT · My · Mz [kNm] · Section (material) | member comment. Rows: member header row then one row per
  division point; a marker column flags max/min.
- **Members | Strains**: Member No. · Node No. · x [m] · εx · γxy · γxz [‰] · κx · κy · κz [mrad/m].
- **Internal forces by section / by member set**: Section No. *or* Member set No. · Member No. · Node No. ·
  x [m] · N · Vy · Vz · MT · My · Mz.
- **Calculation overview**: Add-on · Object type · Objects No. · Location [m] · Design situation · Loading No. ·
  Design ratio η [–] · Design check type · Description. Toolbar filter: none / max / ≤ 1 with the current
  maximum (e.g. 0.903).
- **Parts list | Members by material**: Material No. · Material name · Section name · Members No. · Quantity
  Q [–] · Length L [m] · Unit surface area Am [m²/m] · Volume V [m³] · Unit mass M [kg/m] · Member mass M [t] ·
  Total length LΣ [m] · Total surface AmΣ [m²] · Total volume VΣ [m³] · Total mass MΣ [t].
  **All by material**: Material No. · Material name · Type · Coating CΣ [m²] · Total volume VΣ [m³] · Total mass MΣ [t].
- **Steel | Invalid/deactivated**: Object type · Objects No. · Error type · Description.
- **Steel | Stress ratios by DS / loading / material / section / member / member set / location**: leading key
  column (DS / Loading No. / Material No. / Section No. / Member No. / Member set No.) · Member set No. ·
  Member No. · Location x [m] · Stress point No. · Design situation · Loading No. · Design ratio η [–] (with
  colour bar and ✔/✖) · Design check type (ID) · Description. Ratio filter toolbar (none / max / ≤ 1).
- **Steel | Governing internal forces by member / member end**: Member No. · x [m] · Stress point No. · DS ·
  Loading No. · N · Vy · Vz [kN] · MT · My · Mz [kNm] · η · Check type · Description.
- **Steel | Governing loading**: Loading No. · DS · η · Check type · Description · Location.
- **Steel input | ULS / SLS / fire configurations**: Config No. · Name · Assigned to members / member sets ·
  Options · Comment. **Members**: Member No. · ULS configuration · SLS configuration · fire configuration ·
  Options · Comment. **Objects to design**: Object type · Calculate all · Selected objects · To calculate ·
  Removed from calculation · Invalid / deactivated.

Table-dock extras with results: toggles *Show results*, *Show result values*, *Only marked rows*, *Only
selected objects (all tables)*, *Only visible objects*, *Show colour scale*; buttons *Solver flow charts*
(static), *Export table to Excel*, *Import from Excel*, *Export/Import dialog*, *Result table manager*,
*Units & decimals*, *Select object in graphic*. Design tables add toggles **Check details**, **Diagram in
section**, **Material info**, **Section info**, **Fire temperature curves** and a button *Result diagrams with
the check's internal forces*.
Bar: P7-03, P7-04, P9-13, P7-10 (parts lists), P10-02 (Excel). Screens `S_static.png`, `S_steel1.png`,
`S_steel2.png`, `10_rtm*.png`.

### 10.5 Result diagrams window (*Results › Result diagrams for selected members…*)
Separate dock-able window. Left: **result diagram sets** (set combo + new/copy/rename/delete; default set
"1 Quick view") and a *To display* check-tree identical to the navigator tree of the chosen category (for
steel: DS selection, ratio envelope, every check type). Toolbar: category combo (static / steel design),
object kind (results on members / on member sets, for steel: ratios on members / on member sets), member
list (e.g. `39,16-1,30-33,…`) with ◀ ▶ and *pick in graphic*, *Sync with navigator*, print (printer / report
/ PDF / clipboard / file / drawing sheet), zoom in/out, display properties, **Consecutive / Overlapped /
Overlapped – envelope only / Overlapped – descriptions**, invert x orientation, vertical axis, min/max as zero
level, smoothing **off / linear / constant** + *edit smoothing intervals* + *smoothed intervals* toggle,
show colour scale, units. Right: one diagram per selected result over the developed member chain (x axis
with member labels), each with a value table x [m] / value (e.g. η) and max/filter buttons; a position combo
x [m] steps through division points; status bar shows start/end coordinates.
Bar: P7-02, P7-08, P9-13. Screens `11_resdiag*.png`.

### 10.6 Control panel (colour scale) and result colours
The *Control panel* dock (right) has 4 tabs: (1) **colour scale** of the current result (value bands with %
share of members per band, slider handles), with an *edit* button; (2) **display factors** (scaling of result
diagrams/deformations, "results" toggle); (3) **colours of rendered objects** legend (e.g. by section); (4)
**result filter**: show results on members / member sets for *all* / *current selection* / *number list*
(e.g. 1-3,8) / *object selection* / *none*.
**Edit result colours** dialog: refer to *max/min* · *limits* (+)/(−) values (default 1.000 / 0.000 for
ratios) · *individual value set*; colour-scale editor with 12 bands and editable boundary values; *current
colour set* (e.g. "2 – Default | Ratio (11 colours)") and *current value set* with new/copy/edit/delete.
Bar: P7-02. Screens `23_cpanel_*.png`, `24_colorscale.png`.

### 10.7 Design check details (steel)
Toggle *Check details* in a design table → window **Check details | Members | Steel design | EN 1993 | CEN |
2015-06**. Left "Show" pane: design situation, loading (CO with formula), member set No., member No. (pick),
location x [m] (steps, relative x/x₀ toggle), section stress point, and the **check** combo (ID + ratio + ✔).
Tabs **Check details** and **Checks at location**. Middle: collapsible tree — *Material properties* (grade |
standard), *Section properties* (section | product standard), *Design internal forces* (NEd, Vz,Ed, Vy,Ed, TEd,
My,Ed, Mz,Ed with "negligible" flags), *Section classification*, *Check values* (each with symbol, value, unit,
clause reference such as "[1], 6.2.3, Eq. 6.6"), final **design ratio η ≤ 1 ✔**, *References* ([1] EN
1993-1-1:2005). Right: the same check typeset as formulas with substituted numbers, a symbol legend and the
reference list; buttons for formula display variants and print. Toolbar: sync with table / dialogs, colour
scale, diagram in section, material info, section info, fire curves, open result diagrams with the check's
internal forces; Excel export.
Bar: P9-13 (check details with formulas), P7-06. Screen `26_checkdetails.png`.

### 10.8 Printout report
*File › New detailed report* opens the **Detailed report manager** (list of reports left; No., name).
**Report elements** check-tree (defaults pre-ticked by RSTAB in brackets):
```
Model. Location [✓] · Model. Parameters · Model. Base data · Member divisions for calculation ·
LC&CO settings · Terrain
Basic objects [✓]: Materials ✓ · Sections ✓ · Nodes · Members ✓ · Member sets ✓
Types for nodes: Nodal supports ✓ · Types for members: Hinges ✓ · Eccentricities · Design supports ✓
LCs & combinations: Load cases ✓ · Actions ✓ · Design situations · Action combinations · Load combinations ·
  Static analysis settings ✓ · Combination wizards ✓
Loads: one folder per LC › nodal loads / member loads
Guide objects: Coordinate systems ✓
Parts list: members by material (overview / totals) · member sets by material (overview / totals) · all by material ✓
Static analysis results: Summary ✓ · Nodes global deformations · Support forces ✓ · Members global / local
  deformations · Internal forces · Strains · Internal forces by section ✓ · by member set
Steel design: Effective lengths ✓ · Boundary conditions ✓ · Global parameters · Objects to design ✓ ·
  Design situations ✓ · Materials ✓ · Sections ✓ · ULS configurations ✓ · SLS configurations ✓ ·
  Results: invalid/deactivated · ratios by DS / loading / material / section / member set ✓ / member ✓ /
  location · slenderness by member / member set · governing internal forces by member / member end /
  member set / member-set end · governing loading
Calculation overview ✓ · Graphic ✓
```
Each element has deeper levels (per object selection) and a right-hand parameters pane: name, **page and
sheet numbering** (prefix/suffix per element, e.g. "MO" model, "RE" results, "AC" steel; options global /
page prefix / suffix / sheet prefix / suffix) and element-specific **options**: object tables → *only
assigned objects*, *filter*, *show comments*; result tables → *filter*, *use result filters of current table
set*, *results sorted by object then loading*, *loading* (selection), *use principal member axes instead of
geometric*, *load increments*; design tables → *filter*, *use table-set filters*, **intermediate results**
(= print check details). Footer: help, open/save report templates, print settings, language, *Print*,
*Save and show*.
*Save and show* opens a separate **report viewer** process (window "Report – [1]", 49 pages for the example):
menus Report / Edit / View / Go to / Insert; toolbar open, delete, print, printer setup, page navigation,
zoom, refresh/unlock/lock pictures, edit multi-print, page scrolling, one-click selection, edit report,
refresh, auto-refresh, fit page; a report navigator tree (Cover page, Contents, RSTAB, chapter "A Model.
Location" …); status bar "MODEL · Pages: n · Page: k". The viewer belongs to a different process, so per the
safety rules its menus (export formats) were **not** opened — gap, see §10.10.
Bar: P7-06, P7-12, P9-13. Screen `20_report_mgr.png`.

### 10.9 Steel design configuration (ULS/SLS) – see `docs/inventory/design_config.md`.

### 10.10 Not reached in pass 2
- Report viewer menus/export formats and print-dialog options (other process; not driven).
- Result animation dialog and result-section objects (static result category had to be active; not opened).
- Result tables of other analysis types (modal, stability, spectral, time history, pushover) and other add-ons
  (concrete, timber, aluminium, foundations, stress-strain) — the example only has static + steel results.
- Table cell contents (numbers) were deliberately not recorded.
