# TASKLIST.md

Format (parsed by `tools/update_progress.py` — keep it):
- Phase header: `## Pn — Title`
- Task line: `- [s] Pn-NN Description` where `s` is ` ` todo · `~` in progress · `x` done · `!` blocked
- Optional weight: append `{w=3}` (default 1) for big tasks. Sub-headings `###` are free text.
- A task is `[x]` only with tests (unit + oracle where applicable). See CLAUDE.md §5.

## P0 — Bootstrap, toolchain & discovery
- [x] P0-01 Toolchain: VS 2026 (C++, present), CMake, Ninja, vcpkg, Qt 6 (LGPL), clang-format; record versions in docs/DECISIONS.md {w=2}
- [x] P0-02 git init, .gitignore, .clang-format, CMakeLists.txt, CMakePresets.json, vcpkg.json; empty Qt app "Bar" builds & runs; GoogleTest wired {w=2}
- [x] P0-03 tools/extract_inventory.py: parse RSTAB rstab/*.proto → docs/inventory/objects.md (object types, fields, enums) — our own summary, no proto copies {w=3}
- [x] P0-04 Crawl RSTAB 9 online manual (188 chapters + 19 add-on manuals); build docs/specs/manual_index.md (chapters → our summaries → TASKLIST IDs) {w=3}
- [x] P0-05 Inventory of RSTAB content coverage: list of standards/national annexes, section families, material families, load zone maps (6/7 DBs encrypted → via API enums, Geo-Zone, UI; see DECISIONS Q4) → docs/inventory/content.md {w=2}
- [x] P0-06 UI discovery (UI Automation; pass 1: menus, navigator, tables, base data, ~60 object dialogs) → docs/inventory/ui_features.md {w=3}
- [!] P0-07 Oracle harness: check API connectivity & subscription; script builds a 2-member frame in RSTAB, calculates, reads results to JSON {w=3} — BLOCKED: API key required (Dlubal Extranet > API & Cloud, Free plan); builder ready, dry-run OK
- [~] P0-08 Neutral test-model format (JSON, see tests/oracle/FORMAT.md) + RSTAB builder; export the bundled example .rs9 models to neutral format {w=2}
- [x] P0-09 CI-like local script: build + unit tests + golden oracle tests in one command (tools/check.ps1)
- [x] P0-10 ADRs: 001 stack, 002 file format, 003 renderer, 004 solver libraries, 005 clean-room policy
- [x] P0-11 UI discovery pass 2 on a calculated model: Navigator Results/Printout tabs, Results menu, result tables & dialogs → ui_features.md
- [x] P0-12 UI discovery: material/section library browsers (families, grades, counts), parametric/built-up section dialogs, joist series, design add-on configuration dialogs per standard {w=2}
- [ ] P0-13 UI observation pass 3: concrete/timber/aluminium/foundation/stress-strain ULS/SLS/fire configuration dialogs, steel fire/AISC configuration, timber/aluminium standardized sections and timber grades (use bundled example models: configs appear only once members exist)

## P1 — Core & model
- [ ] P1-01 core/units: SI internal, unit systems, display units & decimals per quantity {w=2}
- [ ] P1-02 core/ids & object store: typed tables, numbering, comments, user-defined names {w=3}
- [ ] P1-03 Command layer with undo/redo, macro commands, change events {w=2}
- [ ] P1-04 Model base data: model type (3D, 2D XZ, 2D XY, 1D), gravity axis, standards selection, add-on activation
- [ ] P1-05 Objects: node (types: standard, on member, between two nodes), coordinate systems
- [ ] P1-06 Objects: member (all member types), member sets (continuous/group), rotation (angle, help node)
- [ ] P1-07 Objects: material & section references (placeholders until P4)
- [ ] P1-08 Objects: nodal supports, member hinges, member eccentricities, nodal releases (member supports = continuous bedding, see P2-14) {w=2}
- [ ] P1-09 Dependency graph & validation / plausibility check (unconnected nodes, zero-length, duplicated, instability pre-check) {w=2}
- [ ] P1-10 .bar SQLite file format with schema versioning & migration {w=2}
- [ ] P1-11 Headless CLI `barcli`: open, validate, calculate, export results (JSON/CSV)
- [ ] P1-12 Node & member extras: between two points, reference node, cylindrical/polar coordinates; deactivate for calculation, end modifications, reverse orientation
- [ ] P1-13 Model conventions & metadata: global Z up/down, local axes, g constant, model tolerances + auto geometry cleanup, templates, project parameters, location, GUIDs, history {w=2}
- [ ] P1-14 Model check fix actions: merge identical nodes, connect crossing members, split overlapping members
- [ ] P1-15 Object selections (rule-based, groups) and comment #tags / colour tags usable as selectors
- [ ] P1-16 Nodal links & rule-based link generator (nearest-object search, linking hinges) {w=2}

## P2 — Linear static solver
- [ ] P2-01 3D Euler-Bernoulli/Timoshenko beam element, local axes, rotation, truss element {w=2}
- [ ] P2-02 Assembly, constraints, supports (rigid/springs), hinges (DOF release), eccentricities (rigid offsets) {w=3}
- [ ] P2-03 Sparse solver abstraction: PARDISO + Eigen fallback; singularity detection with user-readable diagnostics {w=2}
- [ ] P2-04 Member loads: point, uniform, trapezoidal, varying, moments, temperature (ΔT, gradient), axial strain, prestress, displacement/rotation, pipe internal pressure, rotary motion {w=3}
- [ ] P2-05 Nodal loads, imposed nodal deformations, self-weight
- [ ] P2-06 Member division & internal forces/deformations along members (exact for loaded beams, extremes) {w=2}
- [ ] P2-07 Reactions, equilibrium check, result sums
- [ ] P2-08 Special member types: tension/compression-only (iterative), cable (lin.), rigid, coupling, spring, definable stiffness {w=2}
- [ ] P2-09 Oracle suite: 20 LS cases vs RSTAB (2D/3D frames, trusses, hinges, eccentricities, springs) {w=3}
- [ ] P2-10 Benchmark: 10 000 members < 2 s
- [ ] P2-11 Tapered / varying sections along members (linear, parabolic, offsets, curved, pitched/fish timber beams) in stiffness and results {w=3}
- [ ] P2-12 Additional member types: buckling (Euler cap), buckling-restrained brace, damper (Kelvin-Voigt), SJI joists, coupling variants {w=2}
- [ ] P2-13 Additional member loads: mass, precamber, coating, pipe content, end prestress, axial displacement, prestress tendon; parabolic/varying-in-Z; load eccentricities {w=2}
- [ ] P2-14 Member supports as continuous elastic bedding; scissor hinges; hinges in global/user axes; nodal releases by node duplication {w=2}
- [ ] P2-15 Member division settings (diagram divisions, special members, subdivision for stability/dynamics)

## P3 — GUI shell & graphic editor
- [ ] P3-01 Main window, docking layout, command palette, settings, theme light/dark {w=2}
- [ ] P3-02 OpenGL renderer: scene graph, instanced members (wire/solid section rendering), nodes, supports, hinges symbols {w=3}
- [ ] P3-03 Camera/navigation (orbit, pan, zoom, standard views, isometric), multiple views {w=2}
- [ ] P3-04 GPU picking, selection (box/crossing/by type/filters), visibilities & hide/show {w=2}
- [ ] P3-05 Drawing tools: nodes, members (polyline), snapping (grid, nodes, midpoints, intersections), coordinate typing {w=3}
- [ ] P3-06 Edit tools: move, copy, rotate, mirror, scale, divide member, connect members, extrude, arrays {w=3}
- [ ] P3-07 Model tree navigator (objects, loads, results, add-ons)
- [ ] P3-08 Data grid tables per object type (edit, paste from Excel, filter, sort) {w=3}
- [ ] P3-09 Property panel (context editing, multi-edit)
- [ ] P3-10 Work planes, building grids, guidelines, dimensions, notes, layers, clipping box/plane {w=2}
- [ ] P3-11 Display configuration (numbering, colours by section/material/type, rendering modes)
- [ ] P3-12 Calculation progress UI, cancel, message log
- [ ] P3-13 Modeling tools: chamfer, project, parallel, extend/trim, merge, connect skew members, fillet, bracing in cells, advanced copy {w=2}
- [ ] P3-14 Measure, renumber, extended selection, generated visibilities, user views, display sections, layer groups, DXF background layers {w=2}
- [ ] P3-15 Program options (auto-connect, autosave/backup), settings export/import, shortcuts, project manager, 'to calculate' dialog
- [ ] P3-16 Table bulk arithmetic and view filters

## P4 — Sections & materials
- [ ] P4-01 Section property engine: thin-walled open/closed (A, I, It, Iw, shear areas, shear centre, plastic moduli) {w=3}
- [ ] P4-02 General section FE (torsion/warping/shear by 2D FE) for arbitrary shapes {w=3}
- [ ] P4-03 Parametric section families (rolled I/H/U/L/T, hollow, round, rectangle, welded, built-up, cold-formed, timber, concrete) {w=3}
- [ ] P4-04 Section library data from public sources: EN (European), AISC, others per inventory; import pipeline libdata/ {w=3}
- [ ] P4-05 Material library: steel, concrete, rebar, timber, aluminum, glass, user-defined; per standard; temperature dependency for fire {w=2}
- [ ] P4-06 Library browser UI (search, filters, favourites), section visualisation with dimensions {w=2}
- [ ] P4-07 Cross-check against RSTAB values (oracle) — properties within tolerance
- [ ] P4-08 Section options: mirroring, rotation, hybrid multi-material, thin-walled/massive switch, glulam curved/pitched/fish beams, FSM buckling; user material library {w=2}
- [ ] P4-09 Material library browser: 2 000+ series with region/type/subtype/standard filters, incomplete-property flags, user materials and favourites
- [ ] P4-10 Section name-key grammar (I, ITF, RHS, CHS, R_M1, 2I …) for parametric/built-up sections, used by import/export mapping and our API
- [ ] P4-11 Virtual joist sections (SJI VJ/VJG designations) and the joist member type

## P5 — Loads & combinations
- [ ] P5-01 Load cases (categories per standard, self-weight, analysis type per LC), actions & action categories {w=2}
- [ ] P5-02 Design situations (ULS STR/GEO/EQU, accidental, seismic, SLS characteristic/frequent/quasi-permanent, fire) {w=2}
- [ ] P5-03 Combination engine EN 1990 (6.10, 6.10a/b, NA variants), combination expressions, relationship between LCs {w=3}
- [ ] P5-04 Combination engine ASCE 7 (LRFD/ASD) + other standards per inventory {w=2}
- [ ] P5-05 Load combinations, result combinations (envelopes, OR/AND/permanent/variable), action combinations {w=2}
- [ ] P5-06 Member set loads, load distribution along sets
- [ ] P5-07 Wizard: member loads from area load (planes, load transfer) {w=2}
- [ ] P5-08 Wizard: member loads from free line load
- [ ] P5-09 Wizard: snow loads EN 1991-1-3 + NAs (load zone maps from public data) {w=2}
- [ ] P5-10 Wizard: wind loads EN 1991-1-4 + NAs (frames/trusses, wind profile, wind rose) {w=3}
- [ ] P5-11 Wizard: moving loads & load models {w=2}
- [ ] P5-12 Import support reactions (from another model)
- [ ] P5-13 Oracle: combinations generated equal RSTAB's for 10 design-situation sets
- [ ] P5-14 Result-combination editor & CO/RC syntax: general / envelope (permanent, transient) / superposition, +/OR, SRSS, equivalent linear, auxiliary combos, reduction by sign {w=2}
- [ ] P5-15 Sub-load-cases, different materials per design situation, corresponding combinations
- [ ] P5-16 Load wizard framework (wizard-owned loads, regenerate, disconnect) + wind/snow extras (free-standing roofs, cpi, ASCE torsion, overhangs) {w=2}
- [ ] P5-17 Load-zone data pipeline: snow/wind/seismic zones from NAs / open geodata (start DE, AT, CH, FR, IT, UK, CZ, ES, US) + geocoding {w=3}
- [ ] P5-18 User-defined national annex (clone and edit partial safety / combination factors)

## P6 — Nonlinear analysis
- [ ] P6-01 Second-order (P-Δ) with geometric stiffness, iteration control {w=2}
- [ ] P6-02 Large deformation (corotational), Newton–Raphson, incremental loading, arc-length / post-critical {w=3}
- [ ] P6-03 Member nonlinearities: failure under tension/compression, yielding, slippage, tearing, plastic hinges {w=3}
- [ ] P6-04 Nonlinear nodal supports (failure, friction, diagram), nonlinear hinges (diagrams, friction, plastic) {w=2}
- [ ] P6-05 Cable members (nonlinear), pulleys
- [ ] P6-06 Imperfections: local bow, global sway, from eigenmode, from static deformation, notional loads; per standard {w=2}
- [ ] P6-07 Torsional warping 7-DOF element {w=3}
- [ ] P6-08 Structure modifications & stiffness modifications per LC/CO
- [ ] P6-09 Oracle suite nonlinear: 20 cases
- [ ] P6-10 Initial state from another LC/CO (final state, stiffness only, strains, strains with factors) {w=2}
- [ ] P6-11 Form-finding of cables / tension members {w=3}
- [ ] P6-12 Static analysis options: load multiplier, favourable tension, save increments, precision, permanent load ratio
- [ ] P6-13 Imperfection extras: equivalent loads from LC, story-table sway, scaled deformation shape, groups, automatic CO duplication
- [ ] P6-14 Code stiffness modifications: ACI 318 / CSA A23.3 factors, AISC direct analysis (0.8, tau_b)
- [ ] P6-15 Plastic & special hinges/supports: bilinear, diagram, FEMA 356, ASCE/SEI 41-17, scaffolding, friction, fictitious column, force-dependent stiffness {w=3}

## P7 — Results & report
- [ ] P7-01 Result storage (memory-mapped), result query API {w=2}
- [ ] P7-02 Result display: deformed shape, internal force diagrams, reactions, colour scales, values, extremes, animation {w=3}
- [ ] P7-03 Result tables (per object, per LC/CO/RC, envelopes, filters)
- [ ] P7-04 Result combinations envelopes display, governing LC identification
- [ ] P7-05 Result sections, result beams, intermediate result points, smoothing
- [ ] P7-06 Printout report: chapters, selection, templates, graphics, formulas, PDF export {w=3}
- [ ] P7-07 Graphic export (PNG/SVG/PDF), print pictures
- [ ] P7-08 Calculation diagrams: results vs load factor/time/increment, convergence, hinge, polar, story, pushover ADRS, monitors {w=2}
- [ ] P7-09 Layout & drawing pages: sheets, title blocks, placed views/tables/text, PDF {w=2}
- [ ] P7-10 Parts lists; member strains & contact forces; result diagram overlays/smoothing; result dimensions
- [ ] P7-11 Cost & CO2 estimation per material/section/member (unit rates, currency, report chapter) {w=2}
- [ ] P7-12 Report extras: multi print, short report, 3D PDF, cover/header templates, saved table sets
- [ ] P7-13 Result table manager: named table sets, per-category visible tables, ratio filters (none/max/≤1), colour bars in design tables
- [ ] P7-14 Control panel: colour-scale editor (max/min, limits, value sets, colour sets), display factors, result filter by selection or number list

## P8 — Dynamic & stability add-ons
- [ ] P8-01 Structure Stability: linear eigenvalue buckling (critical load factors, modes), effective lengths {w=3}
- [ ] P8-02 Structure Stability: nonlinear (incremental) stability analysis
- [ ] P8-03 Modal analysis: mass matrix (consistent/lumped), mass conversion from LCs, n modes, effective modal masses {w=3}
- [ ] P8-04 Response spectrum: spectra per standard (EN 1998-1 + NAs, ASCE 7 …), SRSS/CQC, directional (100/30, SRSS), equivalent loads {w=3}
- [ ] P8-05 Time history: time diagrams, accelerograms (public records), modal superposition, linear implicit (Newmark) {w=3}
- [ ] P8-06 Time history nonlinear explicit (incl. large-deformation variant)
- [ ] P8-07 Pushover analysis (capacity curve, target displacement N2 method) {w=2}
- [ ] P8-08 Construction stages analysis {w=3}
- [ ] P8-09 Oracle suite dynamics/stability: 15 cases
- [ ] P8-10 Time-dependent analysis (creep & shrinkage) {w=3}
- [ ] P8-11 Harmonic response analysis {w=2}
- [ ] P8-12 Accelerogram library from public strong-motion databases (ESM, PEER, K-NET, GeoNet) with licence check {w=2}

## P9 — Design add-ons
### Steel
- [ ] P9-01 Steel design EN 1993-1-1 ULS: cross-section classification & resistance, stability (flexural, LTB with Mcr via eigen solver), effective lengths & boundary conditions {w=5}
- [ ] P9-02 Steel design EN 1993 SLS, fire (EN 1993-1-2), seismic (EN 1998), local reductions, transverse welds {w=3}
- [ ] P9-03 Steel design AISC 360 (LRFD/ASD), + other standards per inventory {w=4}
### Concrete
- [ ] P9-04 Concrete design EN 1992-1-1 ULS (bending, axial, shear, torsion), reinforcement sets, provided reinforcement {w=5}
- [ ] P9-05 Concrete SLS (stress, crack, deflection), fire, seismic, ACI 318 {w=4}
### Timber
- [ ] P9-06 Timber design EN 1995-1-1 ULS/SLS/fire, service classes, NDS / CSA O86 {w=4}
### Others
- [ ] P9-07 Aluminum design EN 1999-1-1 / ADM {w=3}
- [ ] P9-08 Glass: RSTAB 9 has only glass combination groups (DIN 18008, ASCE 7) — implement those; confirmed in P0-12: RSTAB 9.16 has no Glass design add-on
- [ ] P9-09 Steel joints (component method EN 1993-1-8, templates) {w=5}
- [ ] P9-10 Concrete foundations (isolated footings, geotechnical checks) {w=3}
- [ ] P9-11 Craneway design (EN 1993-6) {w=3}
- [ ] P9-12 Stresses add-on (stress-strain analysis of members) {w=2}
- [ ] P9-13 Design result display, check details with formulas, optimisation of sections {w=3}
- [ ] P9-14 Oracle suite design: ≥ 10 cases per add-on {w=3}
- [ ] P9-15 Design aids: rotational restraints (EN 1993-1-3), shear panels, transverse stiffeners & warping restraints, diagonal braces, design supports, timber screw reinforcement {w=3}
- [ ] P9-16 Member connections for angle lattice structures (bolted angle-to-angle, automatic eccentricities)
- [ ] P9-17 Product component library (tension rods, ropes, joist hangers, timber screws) from ETAs / ICC-ES {w=2}
- [ ] P9-18 Second-generation Eurocodes (EN 1990/1992/1993/1995/1999) as separate standard modules {w=3}
- [ ] P9-19 Design check catalogue with stable check IDs + clause references, check-details window with formula pane, report "intermediate results" {w=2}
- [ ] P9-20 Design configuration objects (ULS/SLS/fire per add-on and standard edition) assigned to members/member sets, ratio-ignore thresholds, templates {w=2}
- [ ] P9-21 Steel seismic requirement result tables (stability bracing, moment frames, brace and BRB connections)

## P10 — Interop & automation
- [ ] P10-01 IFC 2x3/4 import/export (structural analysis view) {w=3}
- [ ] P10-02 DXF import/export, SAF (xlsx), CSV/XLSX tables {w=2}
- [ ] P10-03 Revit & Tekla bridges (via IFC/SAF first; native add-ins later) {w=3}
- [ ] P10-04 Python scripting (pybind11) & script manager; JavaScript scripting {w=3}
- [ ] P10-05 gRPC API server (own schema) + Python client package {w=3}
- [ ] P10-06 Conversion tables for material/section names in data exchange
- [ ] P10-07 Extra exchange: glTF/GLB, model as Python script, JSON/CSV tables, Excel workbook import {w=2}
- [ ] P10-08 Script console (REPL), XML script input forms, script time limits
- [ ] P10-09 Cloud/remote calculation — decide scope via ADR (likely out of scope)

## P11 — Advanced modelling & standards breadth
- [ ] P11-01 Blocks (parametric, with scripts) & block library {w=3}
- [ ] P11-02 Global parameters, formulas in inputs
- [ ] P11-03 Optimisation (parameters, sections) {w=2}
- [ ] P11-04 Member representatives & member set representatives
- [ ] P11-05 Terrain, point cloud, textures, photorealistic rendering {w=2}
- [ ] P11-06 Remaining national annexes and non-EU standards per inventory {w=5}
- [ ] P11-07 Digital twins: sensors, sensor sets, measured values vs computed results {w=3}
- [ ] P11-08 CFD wind simulation (RWIND-like) — scope via ADR (DECISIONS Q3) {w=5}
- [ ] P11-09 Object-property references in formulas, unit-suffixed literals
- [ ] P11-10 Visual objects (3DS/STL/OBJ import)
- [ ] P11-11 Model hierarchy: dependent sub-models

## P12 — Localisation & release
- [ ] P12-01 Extract all UI strings; translation pipeline (.ts) {w=2}
- [ ] P12-02 Translations: cs, de, el, es, fr, it, nl, pl, pt_PT, ru, sk, tr, zh_CN {w=5}
- [ ] P12-03 Report templates in all languages {w=2}
- [ ] P12-04 Installer (MSIX / WiX), crash reporting, auto-update {w=2}
- [ ] P12-05 User help (own docs), sample models
- [ ] P12-06 Performance & stability hardening, full regression run {w=2}
