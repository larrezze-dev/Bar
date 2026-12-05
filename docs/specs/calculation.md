# Calculation — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Calculation](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003360)
- [Checking Input Data](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003361)
- [Plausibility Check](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003416)
- [Model Check](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003417)
- [Starting Calculation](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003415)
- [Calculation Diagrams](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003799)

## Calculate menu
- Items: plausibility check access, calculate current loading, calculate all, to calculate (selection), static analysis settings, member divisions for calculation, cloud calculation items (if enabled).

## Member divisions for calculation (model-level settings)
- `Number of divisions for result diagrams` — graphical result points: longest member length / n gives a model-wide division length; each member sampled at that spacing.
- `Number of divisions for special types of members` — real FE subdivision (internal intermediate nodes) for: elastic-foundation members with unsymmetric sections, tapered members (section interpolation), members with plastic properties (yield zones).
- `Number of divisions for determination of max/min values` — default 10; internal sampling for extreme values in tables/graphics.
- Result-diagram and max/min divisions are reconciled to a common division suitable for both when they differ (rule to verify).
- `Activate member divisions for large deformation analysis, structural stability, dynamic analysis` — subdivide ordinary beams with internal nodes (count = "special types" value) for these analyses (captures P-δ, local buckling modes, mass distribution).

## Checking input data
### Plausibility check (Tools menu)
- Checks completeness of every model and load object, validity of references, consistency of modelling. On problem: message with details and `Go to table` jumping to the offending row.
- (Specific checks to enumerate from RSTAB messages: missing section/material, members with zero length, loads on non-existing objects, LCs without category, etc.)

### Model check (Tools menu)
- `Identical nodes` — find node groups with coincident coordinates (tolerance adjustable: "check again with other tolerance"); per group action (unify/merge, delete duplicates — options in "Perform with selected nodal groups"); Apply/OK cleans selected groups.
- `Crossing or not connected members` — find crossing members without a common node; shown as groups with arrow marker; connect with `Standard node` (splits members at intersection) or `Node on member` (no splitting); tolerance adjustable; `Add selected objects to visibility`; `Consider member eccentricities` option. Warning: only connect when forces really transfer (not tension diagonals crossing).
- `Overlapping members` — members partly/fully lying on each other, grouped; OK divides members into segments to resolve.

## Starting calculation
- `Calculate current loading` (also via "Show results" button; asks for confirmation).
- `Calculate all` — all LCs, COs, RCs and DSs with input; parallel over multiple cores. LCs with `To solve` off are skipped. Warning: isolated LCs (e.g. wind alone) can be unstable with tension-only members/supports.
- `To calculate` — dialog with "Not calculated" list → "Selected for calculation" (double-click / multi-select + button); OK starts.
- Cloud calculation (remote high-performance server) — optional.
- Calculation progress window: steps passed + convergence diagram (max displacement vs iteration); enlarge button.

## Calculation diagrams (CD)
- Objects in Navigator – Data; record convergence/response history at chosen points.
- Diagram type (enum): `2D | Basic` (user chooses x and y result types), `2D | Convergence diagram` (max deformation over iterations), `2D | Group` (several diagrams for same objects/result types), `2D | Chained analysis diagram` (initial + final LC, e.g. construction stages/hysteresis).
- Source: analysis type (Static analysis unless add-ons), LC or CO (no RC/DS — envelopes cannot be shown).
- Horizontal axis result type: usually `Increment` (also iteration). Vertical axis: displacement, rotation, or internal force component (Value), Object (member/node/support), Node/location; for convergence diagram: maximum deformation.
- Diagram/Table tabs after results exist: table of values per iteration/increment; selected row highlighted in graph. Display controls: axis orientation, linear/log scale, print, stretch/shrink axes, filled gradient, max/min limits.
- For incremental loading, enable `Save results of all load increments` in SA to see all increments.
- Also available as a table in the static-analysis "Overview" result category.

## Implementation notes for Bar
- Tasks: **P1-09** (plausibility + model check), **P3-12** (progress UI, convergence diagram), **P1-11** (CLI calculate), **P2-06** (member divisions, extremes), P3-06 (connect/divide tools reused by model check), P7-01 (store per-iteration history).
- Gaps: calculation diagrams object (user-defined monitor points, chained diagrams); "To calculate" selection dialog; model-check fix actions (merge nodes, connect crossing members, split overlapping members); member-division settings for nonlinear/stability/dynamics; cloud calculation (likely out of scope).
- Open questions for RSTAB API oracle:
  - Default values of the three division numbers and the reconciliation rule.
  - Default node-identity tolerance.
  - List of plausibility messages and their severity (error vs warning) — gather via API calls on broken models.
  - Is "Calculate all" order deterministic? Are COs calculated after their initial-state LCs automatically?
