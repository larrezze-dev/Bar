# Results, result tables and result evaluation — functional spec

Source (RSTAB 9 manual, summarised in own words):
- [Results](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003401)
- [Overview](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003420)
- [Results by Node](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003421)
- [Results by Member](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003423)
- [Parts Lists](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003427)
- [Result Evaluation](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003447)
- [Result Diagrams](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003426)
- [Control Panel](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003435)

## General
- After an error-free run: results drawn on model, navigator gains a "Results" tab, table gets a "Static Analysis" category with subcategories Overview, Results by Node, Results by Member (plus Parts Lists; add-ons add their own).
- Table title bar switches between load cases, combinations (and RC/DS envelopes).
- Clicking a member in graphics jumps the table to that member; selecting a table row selects the member and shows an arrow at location x.

## Result Table Manager
- Named "table sets" (create new, apply to current model).
- Tree of tables with check boxes; per table a "To Display" section toggles rows (locations, extremes) and columns (components).
- "According to criteria": per-table criteria rows: result component, operator {`=`, `≠`, `>`, `≥`, `<`, `≤`}, value, connector {`or`, `and`} to next row.
- Member result locations (ends, division points, extremes) and which extremes are shown are set here.

## Overview
- Summary per LC/CO:
  - Sum of loads vs sum of support forces per global direction; deviation expected < 1 % — larger means numerical problems (stiffness contrast), instability or non-convergence (max iterations reached).
  - Resultant support reaction (idealised at model centre).
  - Max displacement uX, uY, uZ, max rotation φX, φY, φZ, max total |u|.
  - Calculation statistics (number of iterations) and the analysis settings used.
- Calculation Diagrams tab (only if monitors defined): per diagram, per load increment: result value and iterations needed; options button opens diagram definition with graph.

## Results by node
- Global deformations: |u|, uX, uY, uZ, φX, φY, φZ. Animation of deformations available.
- Support forces PX, PY, PZ and moments MX, MY, MZ; global by default, local for rotated supports (navigator Local/Global switch also drives table).
- Sign convention (important): table values are actions *on* the support (= foundation loads); with Z down, self-weight gives +PZ; wind in −X gives −PX. Graphic vectors show reactions *from* the support; optional display of signed transmitted values. Positive moment = clockwise about positive global axis.
- Table end: Σ loads and Σ support forces; mismatch expected if member supports also carry load.

## Results by member
- Deformations global (X, Y, Z) or local (x, y, z): |u|, ux, uy, uz, φx, φy, φz. Positive displacement along positive local axis; positive rotation clockwise about positive axis.
- Unsymmetric sections: results relative to principal axes u/v or input axes y/z (navigator switch, also affects tables).
- Internal forces: N, Vy, Vz, MT, My, Mz.
  - Sign rules with local z down: My > 0 → tension on +z face; Mz > 0 → compression on +y face; N, V, MT positive when acting in positive direction on positive cut face. With local z up, My/Mz face meanings invert.
  - Second-order results refer to the deformed axis unless the analysis setting says otherwise.
  - Graphic diagrams use member division points (Member Divisions for Calculation).
- Further tables: summary by section (extremes per section), plastic hinge "local plastic deformation ratios" (yield deformations, yield forces, acceptance criteria), results on rigid/coupling members via a navigator option.
- Strains: εx, γxy = 2εxy, γxz = 2εxz, κx, κy, κz (derived from internal forces/stiffness).
- Contact forces (members with member supports): px, py, pz per unit length along member axes, mx per unit length; ÷ width → soil pressure. Σ loads/Σ support forces at table end.
- Cross-section stresses: graphical only (not tabulated) — normal, shear, equivalent stress distributions on the section shape, computed by section FE from internal forces; not available for envelopes (RC/DS). No stress add-on required.

## Parts lists
- Generated after calculation, or explicitly (Calculate › Generate Parts Lists) without results.
- Items = groups of members with identical properties, sorted by material: count, length, unit mass, total mass; "All by Material" table summarises; last row = model total mass.

## Result diagrams (dialog)
- Opened for selected members / member sets / representatives (menu, context menu, toolbar).
- Toolbar: object type, LC/CO selector, object numbers (+ graphical pick), sync with navigator, print, enlarge/shrink, display properties, multi-object display mode, reverse direction, toggle max ordinates, actual vs smoothed results, smoothing ranges dialog, toggle smoothing, colour relation scales in tables.
- Diagram sets: "Quick view" default; save current as named set; option whether switching sets restores saved result types or uses current navigator.
- Navigator: deformations, internal forces, strains, contact forces — one diagram per selected type.
- Cursor readout at x (from member/set start), x entry box, lock at x.
- Multiple objects: modes incl. side by side, overlapped, overlapped envelope only.
- Side tables: values at ends, extremes and division points; filter buttons "extremes only", "ends only".
- Smoothing ranges: table of ranges (start, end, length, active); choose result types; distribution constant or linear (averaging, e.g. to cap support peaks).

## Control panel
- Dockable; shown when results displayed. Tabs:
  - Colors (multicolour displays only): default 11 equal intervals between min and max; % share per band; edit colours; "individual value set" with strictly descending boundaries, auto-fill equal intervals from min/max; savable colour sets (global) and value sets (model-local); slider to trim bands from either end; toggle to show only extreme bands.
  - Factors: display scale factor per result type (tree), current one flagged.
  - Objects: per object type (nodes, members, …) show results on `All` / `Current selection` / `Number selection` (typed or picked) / `Object selection` / `None`. This filter also restricts the result tables.

## Implementation notes for Bar
- Tasks: P7-01 storage/query, P7-02 display/colour scale/animation/control panel, P7-03 tables & table manager & criteria, P7-04 envelopes, P7-05 smoothing & intermediate points, P2-06 division points/extremes, P2-07 check sums & reactions, P6-03 plastic hinge ratios, P9-12 section stresses, P3-12 iteration stats.
- Define one canonical sign convention module (forces on support vs reactions; principal vs input axes) and test it against oracle (P2-09).
- Criteria filter engine should be shared between tables and report (P7-06).
- Gaps to add: parts lists; member strains & contact forces tables; graphical section-stress display for LC/CO; result diagrams dialog with saved sets; calculation diagrams (load-increment monitors).
- Open questions: exact column set of parts lists (surface/volume/paint area?); which multi-object display modes exist beyond overlapped; whether smoothing affects design input or only display.
