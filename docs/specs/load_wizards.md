# Load wizards — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Load Wizards](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003330)
- [Member Loads from Area Load](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003379)
- [Member Loads from Free Line Load](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003380)
- [Importing Support Reactions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004053)
- [Snow Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003381)
- [Wind Loads](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003382)

## Common behaviour
- Load wizards are an add-on toggle in model base data; when off, the wizard categories disappear.
- A wizard is a persistent object that generates member loads (or nodal loads) in a target load case; generated loads are read-only and re-generated when the wizard parameters change.
- Generated loads are shown as the wizard's surface/line load; context option `Display separately` shows the individual member loads (display only).
- Generated loads appear in the Loads navigator/tables in a distinct colour, not editable.
- `Disconnect loads`: converts generated loads into ordinary editable member loads and detaches them from the wizard (with confirmation).
- Common tabs: Tolerances (member-in-plane: absolute Δz or angle φz; node-on-line: absolute Δs or angle φs) and Load Distribution Factors (per member factor, default 1.00; changes only that member's load, no redistribution to others).
- Common options:
  - `Ignore new members` / `Lock loaded objects` — freeze the member set receiving load; later added members get nothing.
  - `Consider member eccentricities` — default off: eccentric members are loaded normally; on: members with offset from the plane receive no load.
  - `Consider section distribution` — default: tapered (non-uniform section distribution) members also loaded; when checked they are excluded. (Wording in the manual is contradictory; verify actual default.)
  - `Load distribution factors` — enable factor tab.
- Generated member loads are trapezoidal pieces (snow/wind: "only trapezoidal loads").

## Member loads from area load
- Requires load-bearing members to lie in one plane.
- Distribution method: Voronoi decomposition of the load plane into catchment cells per member; each member gets the load of its cell.
- Base tab:
  - Target LC (select/create).
  - Load distribution: `Uniform` | `Linear` (3 reference nodes with values) | `Varying in X` | `Varying in Y` | `Varying in Z` (table in Varying tab: ordinate or relative distance + value; strictly ascending ordinates, most negative first).
  - Coordinate system: `Local z` (perpendicular to plane) | global XYZ | user-defined.
  - Load direction (global): per axis, true area vs. projected area variants.
  - Surface load parameters: magnitude, or 3 nodes + values (graphic pick).
  - Options: ignore new members; `Smooth concentrated load` (spread local load peaks from complex geometry to neighbouring members); consider member eccentricities; consider section distribution; load distribution factors.
- Geometry tab:
  - Load plane boundary: polygon of corner nodes (≥3), picked in sequence, or select automatically detected cells. Plane need not be bounded by members on all sides. Multiple planes (table rows).
  - `Without effect on`: excluded members (bracing, purlins); pick individually, by a "parallel" template member, or from an object selection.
  - Area of load application:
    - `Fully filled plane` — the entire plane area is distributed to the members (cladding not modelled).
    - `Not filled, only at members` — load acts only on member projected width (lattice tower) taking member positions into account.
- Display: `Display separately` and `Show distribution areas` (Voronoi cells).

## Member loads from free line load
- Base tab: target LC; distribution `Uniform` | `Linear` (2 reference nodes with values; nodes can be created); coordinate system local z | global | user; direction true length vs. projected; options: ignore new members, consider member eccentricities, consider section distribution, load distribution factors.
- Line defined by two nodes; load distributed proportionally to members near the line (presumably by lever rule to adjacent parallel members — verify).
- Tabs: Excluded Members, Tolerances, Load Distribution Factors.

## Import support reactions
- Requires the model to be in a Dlubal Center project; the connected (source) model must be in the same project, have a different model ID, be saved with results (need not be open).
- Model tab: connected model.
- Objects tab:
  - Connection type: only `Manual` currently.
  - Source nodes: `All` (default) or list of supported node numbers.
  - Target nodes: list of node numbers; mapping is by order of the two lists (not by geometry).
  - Member support reactions cannot be imported.
- Loading tab:
  - Loading connection type: `Manually` (rows: from loading → to loading) | `Automatically` (by matching LC numbers).
  - Direction: which reaction components (forces and/or moments; individual or all).
- Generated loads: keep as generated, decompose to individual nodal loads, and optionally keep or cut the link (`Separate dependent model`).

## Snow loads (EN 1991-1-3 and others)
- Geometry limit: rectangular flat, monopitch or gable roof.
- Base tab:
  - Roof type: `Flat/monopitch roof` (4 nodes) | `Gable roof` (6 nodes). Node order per scheme; line A-B = eaves.
  - Loaded roof table: per roof plane properties (slope α, dimensions); checkbox to exclude a side.
  - Generated on members: loaded list (filled after generation); `Without load` members (pick or parallel template).
  - Options: `Partial areas`, `Lock loaded objects`, `Load distribution factors`.
- Partial areas tab: zones by corner nodes or by cells; only these receive snow.
- Parameters tab:
  - Definition type: `Map and parameters` (when location from online map is set in model parameters; automatic) | `User-defined` (zone, altitude, sk manual).
  - Load zone (list per standard/NA), altitude (from model parameters or manual).
  - Characteristic ground snow sk (from map; `Manual snow load definition` override).
  - Coefficients: exposure Ce (EN 1991-1-3 Table 5.1), thermal Ct.
  - Load distribution: trapezoidal member loads.
  - Options (Eurocode only): `Snow overhang` at eaves (se), `Snow guard` loads (Fs); consider member eccentricity; consider section distribution.
- Load cases tab: LC numbers for each generated case; extra LCs for alternative arrangements (e.g. gable roof undrifted/drifted cases μ per EN 1991-1-3 Fig. 5.3) and for additional loads.
- Results tab: shape coefficient μ and roof snow load s per LC per roof side.
- Tolerances; Load distribution factors (lines/members/surfaces).

## Wind loads (EN 1991-1-4, ASCE 7 and others)
- Geometry limit: rectangular fully enclosed building with flat, monopitch or gable roof; or free-standing flat/monopitch/gable roof on rectangular base.
- Base tab:
  - Structure definition: `Building` | `Free-standing roofs`.
  - Type: `Vertical walls with flat/monopitch roof` | `Vertical walls with gable roof` | `Flat/monopitch roof` | `Gable roof`.
  - Base corner nodes (4, for walls) and roof corner nodes (4 or 6); for overhangs pick upper wall nodes. Start nodes I and A vertically aligned; consistent rotation direction.
  - Wind directions: 4 flow directions (perpendicular / parallel to roof sides), each switchable.
  - Loaded wall / loaded roof tables with exclusion checkboxes.
  - Generated on members; Without load members.
  - Options: `Sub-areas`, `Lock loaded objects`, `Load distribution factors`.
- Sub-areas tab: zones by corner nodes or cells.
- Parameters tab:
  - Definition: `Map and parameters` | `User-defined` (zone, terrain category, altitude, vb,0).
  - Load zone, terrain category, altitude; structure height (from geometry for walls; manual for roofs-only).
  - Free-standing roofs: `Overall force coefficient cf` (resultant force) | `Net pressure cp,net` (zone-wise).
  - Basic wind velocity vb,0 (map; `Manual wind velocity definition`).
  - Coefficients: cdir, cseason (EN 1991-1-4 §4.2).
  - Basic velocity pressure qb (EN 1991-1-4 eq. 4.10) → peak velocity pressure qp(z).
  - Load distribution: trapezoidal member loads.
  - Options: consider member eccentricities; consider section distribution; `Consider internal pressure` (cpi per wind direction); `Consider torsional moment` (ASCE 7: extra torsion about building axis, separate LCs for ± torsion).
- Load cases tab: LC per wind direction; for monopitch/gable roofs separate pressure (`case w+`) and suction (`case w-`) LCs per EN 1991-1-4 Table 7.3a etc.
- Results tab: cpe and external pressure we per zone and LC.
- Tolerances; Load distribution factors.

## Implementation notes for Bar
- Tasks: **P5-07** (area load, Voronoi), **P5-08** (free line load), **P5-12** (import support reactions), **P5-09** (snow), **P5-10** (wind), P1-02 (generated/read-only load objects linked to wizard), P0-05 (load zone maps inventory).
- Gaps: "disconnect loads" operation; generated-load ownership/regeneration model; project/dependent-model infrastructure (Dlubal Center equivalent); ASCE 7 wind/snow variants; free-standing roof wind; internal pressure; snow overhang/guard.
- Algorithm sketch (area load): build plane polygon, intersect with members (within tolerance), compute Voronoi (or medial-axis/straight-skeleton-like) partition of polygon w.r.t. member segments, integrate load over each member's cell along member axis to obtain a piecewise-linear line load; apply distribution factors; smooth concentrated loads option.
- Open questions for RSTAB API oracle:
  - Exact Voronoi variant (segment Voronoi vs. sampled) — compare generated member loads on simple grids.
  - Loads at plane boundaries without members: are they lost or redistributed?
  - "Not filled" mode: width used (section width perpendicular to load?).
  - Free line load distribution rule between two parallel members.
  - Snow/wind zone tables per NA; default Ce, Ct, cdir, cseason; generated LC set for each roof type.
  - Default of "Consider section distribution".
