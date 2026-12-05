# Architecture Decision Records

Format: `## ADR-NNN — Title (status: proposed|accepted|superseded) — YYYY-MM-DD`, then Context /
Decision / Consequences. Newest at the bottom. Open questions at the end.

## ADR-001 — Core stack (accepted) — 2026-12-05
**Context:** The user asked for C++. Desktop Windows first, needs a high-performance 3D view and a
native-feeling UI. **Decision:** C++20, CMake+Ninja, vcpkg, Qt 6 Widgets (LGPL, dynamic), Eigen,
oneMKL PARDISO, Spectra, SQLite, pybind11, GoogleTest. **Consequences:** Must ship Qt DLLs (LGPL
compliance: dynamic linking, notice, relinkable). MKL redistribution under Intel Simplified License.

## ADR-002 — Project file format (proposed) — 2026-12-05
SQLite single file `*.bar` holding model tables + metadata; results in a separate memory-mapped
file `*.barres` (rebuildable). Schema version table + forward migrations. To confirm in P1-10.

## ADR-003 — Renderer (proposed) — 2026-12-05
Own OpenGL 4.5 core renderer in `QOpenGLWidget`: instanced member extrusion, GPU-ID picking, SDF
text, result diagrams as GPU line/quad strips. Alternatives considered: VTK (heavy, slower for
large instanced frames, harder custom look), OSG (old), Qt Quick 3D (less control). Spike in P3-02;
fall back to VTK if the spike fails the 60 fps @ 50k members target.

## ADR-004 — Solver libraries (proposed) — 2026-12-05
PARDISO for sparse symmetric indefinite systems (handles nonlinear tangent matrices), Eigen
fallback for builds without MKL, Spectra shift-invert for eigenproblems. Confirm in P2-03.

## ADR-005 — Clean-room policy (accepted) — 2026-12-05
See `docs/RE_POLICY.md`. RSTAB is a black-box oracle via its official API + UI observation;
no decompilation; no copying of Dlubal databases or assets.

---
## Open questions
- Q1: Does the installed RSTAB licence include web-service/API access (`get_subscription_info`)? → P0-07
- Q2: Product name "Bar" is the working name (folder name). Confirm with user before release branding.
- Q3: Wind simulation (RWIND) — implement own CFD or keep as optional external integration? Decide in P5/P8.
