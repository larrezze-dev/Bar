# Architecture Decision Records

Format: `## ADR-NNN — Title (status: proposed|accepted|superseded) — YYYY-MM-DD`, then Context /
Decision / Consequences. Newest at the bottom. Open questions at the end.

## ADR-001 — Core stack (accepted) — 2026-12-05
**Context:** The user asked for C++. Desktop Windows first, needs a high-performance 3D view and a
native-feeling UI. **Decision:** C++20, CMake+Ninja, vcpkg, Qt 6 Widgets (LGPL, dynamic), Eigen,
oneMKL PARDISO, Spectra, SQLite, pybind11, GoogleTest. **Consequences:** Must ship Qt DLLs (LGPL
compliance: dynamic linking, notice, relinkable). MKL redistribution under Intel Simplified License.
**Installed toolchain (2026-12-05, P0-01):** Visual Studio 2026 *Insiders* (v18) — MSVC 19.52.37032
(toolset 14.52), bundled CMake 4.3.1-msvc1, Ninja 1.13.2, clang-format (VC\Tools\Llvm). vcpkg:
own clone at `C:\_MyFiles\Coding\vcpkg` (baseline 917aa2532a5b0cbdd369000f884c62a74c41b683), triplet
`x64-windows` (dynamic → LGPL-compliant Qt). Dev environment: `. tools\devshell.ps1`.
Note: Insiders is a prerelease compiler; if it causes a compiler bug, add the stable VS 2026 C++
toolset side-by-side and pin it via `-vcvars_ver`.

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

## ADR-006 — Oracle testing through the Dlubal API (accepted) — 2026-12-05
**Context:** RSTAB 9.16 listens on gRPC port 9000; `dlubal.api` 2.16.9 is bundled with its Python.
Connections require a personal API key (Extranet > API & Cloud). Dlubal offers a permanent **Free**
plan with a monthly limit of "Core" calls; every call counts, also failures.
**Decision:** neutral JSON test models (`tests/oracle/FORMAT.md`); `rstab_builder.py` creates the
whole model with ONE `create_object_list`, one `calculate_all`, one `get_results` per result type
(≈ 7 calls per case), always in a fresh model addressed by explicit `model_id`, closed without
saving. RSTAB results are committed as golden files so normal test runs make zero API calls.
`--dry-run` validates models against the API schema offline (part of `tools/check.ps1`).
**Consequences:** the key lives only in `%LOCALAPPDATA%\Dlubal\api\config.ini` (outside the repo).
If the Free quota proves too small, batch oracle runs monthly or ask the user about a paid plan.
**User directive (2026-12-05):** the API is allowed for development only; the final product must not
use it. Enforced by layout: API code only in `tests/oracle/` and `tools/`; `src/` has no Dlubal
dependency; CI/`check.ps1` must pass without RSTAB.

---
## Open questions
- Q1: ~~Does the licence include API access?~~ → API needs a personal key (Free plan exists). **Waiting for the user to create the key** (P0-07).
- Q2: Product name "Bar" is the working name (folder name). Confirm with user before release branding.
- Q3: Wind simulation (RWIND) — implement own CFD or keep as optional external integration? Decide in P5/P8.
- Q4: 6 of 7 RSTAB `databases\*.db` (section, material, standard, loadzone, joist, mesh) are encrypted. Decrypting = bypassing a protection measure → **not done**. Route chosen: standards from API proto enums, load zones from the public Geo-Zone API, sections/materials/joists via UI observation (proposed P0-11). See docs/inventory/content.md §0 (P0-05).
