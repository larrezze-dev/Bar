# PLANNING.md — Bar (RSTAB-scope structural analysis in C++)

## 1. Goal and scope

Recreate the **complete functional scope of RSTAB 9.16** (main program + the add-ons present in the
installation) as an independent C++ application with its own UX.

### 1.1 Functional scope (from the official API schema, UI and manual; refined in P0)

Data sources so far:
- `tools\WebServiceGrpc\proto\dlubal\api\rstab\` → **134 object types**, ~55 application calls
- `bin\Addons\` → AluminumDesign, Components, ConcreteDesign, ConcreteFoundations,
  CranewayDesign, GlassDesign, SteelDesign, SteelJoints, Stresses, TimberDesign
- `databases\` → sections, materials, standards, load zones (snow/wind/seismic), accelerograms,
  joists, joint templates, blocks, load models
- 14 GUI languages (`bin\rxapp_*.qm`)

| Domain | Contents |
|---|---|
| **Structure core** | Nodes, members (types: beam, truss, tension/compression-only, buckling, cable, rigid, rib, definable stiffness, spring, coupling, result beam …), member sets, sections, materials, member representatives |
| **Types for nodes** | Nodal supports (springs, nonlinear: failure, friction, diagrams), nodal links, nodal releases |
| **Types for members** | Hinges (incl. nonlinear: diagrams, friction, plastic), eccentricities, supports (elastic foundation), nonlinearities (failure, yielding, slippage, tearing), definable stiffness, stiffness modifications, rotational restraints, shear panels, springs, transverse stiffeners, result intermediate points, design supports, diagonal braces, member connections |
| **Advanced structure** | Blocks (parametric), structure modifications, pulleys, rule-based link generator, global parameters, terrain |
| **Guide objects** | Coordinate systems, building grids, guidelines, dimensions, notes, layers, clipping box/plane, sections, visual objects, point cloud, textures, object snap, tags, selections |
| **Loading** | Load cases, actions, action combinations, design situations, load combinations, result combinations, combination wizard, relationships between LCs, analysis settings (static, stability, modal, spectral, time history, pushover, wind simulation, optimisation) |
| **Loads** | Nodal, member, member set, imposed nodal deformation, additional foundation load |
| **Load wizards** | Snow, wind, wind profile, wind rose, member loads from area load, member loads from free line load, moving loads, load models, import support reactions |
| **Imperfections** | Imperfection cases (local/global sway, from eigenmode, static deformation, notional loads), member/member-set imperfections |
| **Analyses** | Linear static, 2nd order (P-Δ), large deformation, post-critical, incremental loading, nonlinear members/supports/hinges, torsional warping (7 DOF), structure stability (eigenvalue + nonlinear), modal, response spectrum (SRSS/CQC, directional comb.), time history (modal + linear/nonlinear implicit), pushover, construction stages, wind simulation (RWIND integration → later/optional) |
| **Dynamic data** | Response spectra (per standard), accelerograms, time diagrams |
| **Design add-ons** | Steel (ULS/SLS/fire/seismic, effective lengths, boundary conditions, local reductions, transverse welds), Concrete (ULS/SLS/fire/seismic, reinforcement sets, durability, effective lengths), Timber (ULS/SLS/fire, service classes, moisture, screws), Aluminum (ULS/SLS), Glass, Steel Joints, Concrete Foundations (isolated + geotechnical), Craneway, Stresses (stress-strain analysis), Components |
| **Results** | Deformations, internal forces, reactions, stresses, design ratios, result tables, result diagrams, envelopes, clipping-plane display, member result smoothing, sections |
| **Output** | Printout report (configurable, templates, graphics, formulas, PDF), graphic export, print pictures, drawing pages |
| **Interop** | IFC import/export, DXF, SAF (xlsx), CSV/XLSX tables, Tekla & Revit links, RFEM/RSECTION interchange (later), scripting (Python + JavaScript), API |
| **Program** | Model base data, units & decimals, standards selection, plausibility check, project navigator, block library, favourites, display configuration, rendering, multilingual |

Exact, parameter-level inventory lives in `docs/inventory/` (generated in P0-03 and
maintained by hand afterwards). Each inventory line maps to a TASKLIST ID.

### 1.2 Standards (normativas)

Built by priority. Each standard = rule module + parameter tables + national annex data.
1. **EN Eurocodes (CEN)**: EN 1990, 1991-1-1/-3/-4 (loads, snow, wind), 1992-1-1, 1993-1-1/-1-3/-1-5/-1-8,
   1995-1-1, 1998-1, 1999-1-1. National annexes: DIN, ÖNORM, UNE (Spain), NF, UNI, BS, NEN, PN, ČSN, SS, DS …
   (list confirmed from RSTAB's standard DB inventory in P0).
2. **US**: ASCE 7, AISC 360, ACI 318, NDS, ADM (aluminum).
3. Others present in RSTAB (CSA, GB, SIA, IS, SP/SNiP, NBR, AS/NZS …) — inventory in P0, scheduled in P9/P11.

### 1.3 Libraries (perfiles / materiales)

Own database built from public primary sources: EN 10365 (I/H/U), EN 10210/10219 (hollow),
EN 10056 (angles), AISC Shapes Database v16, manufacturer catalogues (ArcelorMittal, etc.), timber
(EN 338, EN 14080), concrete/rebar (EN 1992 tables), aluminum (EN 1999). Parametric sections
(rectangle, circle, T, built-up, welded, thin-walled, cold-formed) computed by our own **section
property engine** (thin-walled + general FE for torsion/warping/shear areas).
RSTAB's DB is used only as a *coverage checklist* and numeric cross-check.

## 2. Architecture

```
        ┌────────────── gui (Qt Widgets) ──────────────┐   scripting (Python/JS)   api (gRPC)
        │ docks · tables · dialogs · render (OpenGL)   │            │                 │
        └──────────────────────┬───────────────────────┘            │                 │
                               ▼                                     ▼                 ▼
                   ┌──────────── command layer (undo/redo, validation, events) ────────────┐
                   │                         model (object store)                           │
                   └──────┬───────────┬──────────────┬───────────────┬──────────────┬────────┘
                          ▼           ▼              ▼               ▼              ▼
                       library      loads        solver ──► analysis ──► results ──► design ──► report
                   (sections,   (combination   (FE kernel)  (stability,   (store,     (EC3, EC5,
                    materials,   engine,                     modal, …)    envelopes)   AISC …)
                    standards)   wizards)
                          └──────────── io (.bar SQLite, IFC, DXF, SAF, XLSX) ────────────┘
```

- **Object store**: typed tables per object kind, integer IDs (user-visible numbering like RSTAB),
  change notifications, dependency graph (member → section → material) for invalidation.
- **Solver kernel**: 3D beam elements, 6 DOF/node (+7th warping DOF optional), Timoshenko/Euler-
  Bernoulli switch, eccentricities via rigid offsets, hinges via static condensation or DOF release,
  geometric stiffness for 2nd order, corotational formulation for large deformation, Newton–Raphson
  with arc-length option, nonlinear members/supports via active-set iteration.
  Members are internally subdivided into FE elements (user-controlled division) for result smoothness
  and stability analysis.
- **Results**: stored per load case/combination at member result points; envelopes for result
  combinations computed lazily; memory-mapped result file next to the project.
- **Design**: each add-on = plugin-style module with: configuration objects, member/member-set
  design checks, a check catalogue (each check = ID, clause, formula, ratio), detailed formula
  output for the report.
- **Threading**: task-based (std::jthread pool / TBB-free); assembly + load cases + design checks
  in parallel; GUI never blocks (calc in worker thread, progress + cancel).

## 3. Verification strategy

1. **Unit tests** for every math/element routine (patch tests, closed-form beams, Euler buckling,
   natural frequencies of a cantilever, etc.).
2. **Benchmarks** with published answers (textbooks, NAFEMS, Dlubal's own published verification
   examples in our own reconstruction).
3. **Oracle / differential tests**: identical models built in RSTAB through `dlubal.api` and in
   Bar; compare deformations, forces, reactions, eigenvalues, design ratios. Golden data stored so
   CI runs without RSTAB. Coverage target: ≥ 1 oracle case per feature option.
4. **Example models**: the `.rs9` examples in `RSTAB 9.16\models\examples` rebuilt via API export
   (read the model through the API, write our neutral format, import into Bar) — compare all results.
5. **UX tests by the user**: each session log lists what the user can test and how.

## 4. Phases (summary; details in TASKLIST.md)

| Phase | Name | Exit criterion |
|---|---|---|
| P0 | Bootstrap, toolchain & discovery | Builds empty app; inventory generated; oracle harness runs one RSTAB model |
| P1 | Core & model | Object store, units, undo/redo, .bar file, headless CLI |
| P2 | Linear static solver | 3D frame LS matches RSTAB on 20 oracle cases |
| P3 | GUI shell & graphic editor | Draw/edit/select nodes & members in 3D, tables, navigator, property panel |
| P4 | Sections & materials | Library + section property engine; parametric & thin-walled sections |
| P5 | Loads & combinations | All load types, actions, design situations, EN 1990 / ASCE 7 combination engine, wizards |
| P6 | Nonlinear analysis | 2nd order, large deformation, nonlinear members/supports/hinges, imperfections, warping |
| P7 | Results & report | Result display, diagrams, tables, envelopes, printout report, graphic export |
| P8 | Dynamic & stability add-ons | Structure stability, modal, response spectrum, time history, pushover, construction stages |
| P9 | Design add-ons | Steel, concrete, timber, aluminum, glass, joints, foundations, craneway, stresses |
| P10 | Interop & automation | IFC, DXF, SAF, XLSX, Revit/Tekla links, Python/JS scripting, gRPC API |
| P11 | Advanced modelling & standards breadth | Blocks, global parameters, optimisation, building grid, remaining national annexes & standards |
| P12 | Localisation & release | 14 languages, installer, help, performance & stability hardening |

P2–P3 run in parallel after P1. P9 sub-modules can start once P5+P7 basics exist.

## 5. Key risks

| Risk | Mitigation |
|---|---|
| Sheer size (RSTAB = decades of work) | Strict vertical slices; each phase usable; inventory-driven tracking so % progress is honest |
| API needs a web-service subscription | Check in P0; fallback UI automation + table export (slower) |
| Standards texts are copyrighted & need interpretation | Implement from the standards with clause references; validate against oracle |
| Undocumented RSTAB behaviour (defaults, tolerances, member division) | Oracle sweeps over parameters; document findings in `docs/specs/` |
| Licensing of third-party libs | ADR per dependency; Qt LGPL dynamic; MKL is free redistributable |
| Toolchain missing on this PC (no CMake / MSVC / Qt yet) | P0-01 installs VS 2022 Build Tools, CMake, Ninja, vcpkg, Qt 6 |

## 6. UX direction (own design, not RSTAB's)

- Single-window, dockable: left **Model tree** (objects + loads + results), centre **3D view**
  (tabs for multiple views), right **context property panel** (edit the selection), bottom
  **Data grid** (spreadsheet tables per object kind, Excel-like paste) and **Messages/Calc log**.
- **Command palette** (Ctrl+K) for every action; ribbon-less, minimal toolbar.
- Modern flat theme, light/dark, high-DPI; consistent iconography (own SVG set).
- Inline validation, live preview while drawing, snapping & grids, keyboard-driven input (type
  coordinates while drawing).
- Results mode as a separate workspace (result selector, diagrams, animations, tables, report).
