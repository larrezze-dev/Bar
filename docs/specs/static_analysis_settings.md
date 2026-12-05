# Static analysis settings — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Static Analysis Settings](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003376)
- Related: [Load Cases](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003371), [Load Combinations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003375), [Calculation](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003360) (member divisions, see [calculation.md](calculation.md)).

## Object
- Static analysis setting (SA) = named object referenced by LCs, COs and combination wizards. Three presets exist in a new model (one per analysis type). Users may add more.

## Main tab
### Analysis type (enum)
- `Geometrically linear` (first-order): equilibrium on undeformed geometry; linear. Default for load cases.
- `Second-order (P-Δ)`: equilibrium on deformed geometry, small deformations; axial forces amplify bending. Default for load combinations.
- `Large deformations` (third-order): longitudinal and transverse forces, stiffness matrix rebuilt on the deformed system after each iteration; loads keep their original direction even when members rotate. Default if the model contains cable members.

### Iterative method (for second-order and large deformations)
- `Newton-Raphson` — tangent stiffness from current deformation, re-factorised each iteration; quadratic convergence.
- `Newton-Raphson with postcritical analysis` (large deformations) — when the stiffness becomes singular (instability), continue with the last stable stiffness until stable again (snap-through).
- (API may list further methods such as Picard / Dynamic relaxation — verify.)

### Controls for nonlinear analysis
- `Maximum number of iterations` — applies to geometric nonlinearity and to nonlinear objects; on reaching it without equilibrium a message asks whether to show results anyway. (Default value: verify, likely 100.)
- `Number of load increments` — default 1. With n increments load is applied in steps k/n; each step iterated to equilibrium on the deformed state from the previous step.

### Options I
- `Modify standard precision and tolerance settings` → shows Precision and Tolerance tab.
- `Ignore all nonlinearities` — nonlinear member/support/hinge behaviour disabled (e.g. tension members keep compression); diagnostic use.

### Options II
- `Modify loading by multiplication factor` k — all loads × k. Sub-option `Divide results by load factor` (results ÷ k; old-standard stability approach). Also a diagnostic tool: if k < 1 converges, it is a stability problem.
- `Consider favorable effect due to tension in members` — tension stiffening in second-order/large-deformation (geometric stiffness with tension sign); can be switched off (e.g. for trussed beams). Default: verify (likely on).
- `Displacements due to member load of "Pipe internal pressure" type` — include the Bourdon effect: elongation from hoop and axial stress with Poisson effect.
- `Save results of all load increments` — store intermediate increment results (needed for calculation diagrams).
- No "reactivate failed members" option (unlike RSTAB 8): nonlinearities are solved automatically, step by step if they cannot be solved all at once.

## Basic Settings tab
- Permanent load ratio: `Determine for load combinations` → reference CO; `Compare result value` (choice of which result defines static/variable proportion). Used by design (e.g. timber/concrete creep, kmod).
- Iterative method settings (second-order): `Refer internal forces to deformed structure` — per internal force component (N, Vy, Vz, MT, My, Mz) checkboxes; default: refer to deformed member axes; untick to output in undeformed system.
- Conversion of mass into load: `Active mass` + factor per direction (X, Y, Z) or acceleration input (toggle). Nodal/member masses converted to forces before analysis. Masses only act in LCs whose SA has this active.

## Precision and Tolerance tab
- `Precision of convergence criteria of nonlinear calculation` — factor, default 1.00, range 0.01–100.00. Smaller = stricter.
  - Criterion: per member, change of axial force between last two iterations relative to the maximum axial force must fall below a threshold scaled by the factor; for large deformations also deformation-change criterion.
  - Sensitivity setting to damp oscillation ("pendulum") of axial forces between iterations.
- Further tolerances may exist in API (e.g. tolerance for failing supports / members) — verify.

## Implementation notes for Bar
- Tasks: **P6-01** (P-Δ, iteration control), **P6-02** (large deformations, NR, increments, postcritical), **P2-08**/**P6-03**/**P6-04** (nonlinear objects iteration, ignore-nonlinearities switch), **P5-01** (SA per LC), P2-04 (pipe pressure Bourdon), P8-03 (mass conversion shares mass model), P3-12 (non-convergence dialog).
- Gaps: load multiplication factor + divide results; permanent load ratio; per-component "refer internal forces to deformed structure"; save increments; Bourdon effect option.
- Open questions for RSTAB API oracle:
  - Default values (max iterations, precision factor, sensitivity, tension favourable effect).
  - Full iterative method enum and analysis type enum per proto.
  - Exact convergence norm (relative to max |N| over model or per member?).
  - Whether second-order in RSTAB is P-Δ only or includes P-δ (member-internal) via member divisions.
  - Output of results when max iterations reached (flag in result metadata).
