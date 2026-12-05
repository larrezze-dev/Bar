# CLAUDE.md — Project "Bar"

> Read this file at the start of **every** session. Then read `TASKLIST.md` (what to do next)
> and the latest entry in `docs/SESSION_LOG.md` (where we left off). `PLANNING.md` holds the
> architecture and rationale. Do not skip this.

## 1. What we are building

**Bar** is a native C++ structural analysis and design program for 2D/3D **frame and truss
structures** whose *functional scope* matches **Dlubal RSTAB 9** (main program + all add-ons),
with **its own UI/UX** (not a clone of RSTAB's interface).

- Reference installation (read-only oracle): `C:\Program Files\Dlubal\RSTAB 9.16`
- Reference manual: https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9
- Feature overview: https://www.dlubal.com/en/products/rstab-frame-and-truss-structures/rstab-9/what-is-rstab
- Owner / tester: the user. **Never ask the user for screenshots or for actions in RSTAB.**
  Collect all reference data yourself (automation, API, REA, browser). The user only tests Bar.
- Communicate with the user in **Spanish**. Code, comments, commit messages and dev docs in **English**.
- GUI language: **English only** until feature-complete (phase P12). Then translate into the
  14 RSTAB languages: cs, de, el, en, es, fr, it, nl, pl, pt_PT, ru, sk, tr, zh_CN.
  All UI strings go through `tr()` from day one so translation is mechanical later.

## 2. Clean-room rules (mandatory, see `docs/RE_POLICY.md`)

RSTAB is used as a **black-box behavioural oracle**, not as a source of code or data to copy.

ALLOWED
- Driving RSTAB through its **official gRPC API** (`dlubal.api`, bundled Python in
  `RSTAB 9.16\bin\python.exe`) to build models, run calculations and read results.
- Reading the public API schema (`tools\WebServiceGrpc\proto\dlubal\api\rstab\*.proto`) to build
  a **feature inventory** (which objects/parameters/options exist). Write our own data model; do
  not copy the proto files into the repo.
- UI observation: launching RSTAB, screenshots, video, UI-tree inspection (REA
  `observe_native_ui`, `capture_native_ui_scenario`, `trace_native_ui_action`), reading dialogs
  and options to learn *what* features do.
- Reading the online manual and Dlubal's public technical articles.
- Comparing numeric results (differential testing) between RSTAB and Bar.

NOT ALLOWED
- Decompiling, disassembling or debugging RSTAB binaries to extract algorithms or code
  (no `procedure_pseudo_code`, `batch_decompile`, Frida/gdb hooks on Dlubal processes).
- Copying Dlubal's databases (`databases\*.db`) wholesale into Bar. Our section/material/
  standard libraries are rebuilt from **public primary sources** (EN 10365, EN 1993-1-1 tables,
  AISC Shapes Database, manufacturer catalogues, the standards themselves). Dlubal DBs may be
  *queried* only to make a list of what content exists and to cross-check our values.
- Copying icons, images, report templates, translations (`*.qm`) or other Dlubal assets.
- Bypassing licensing or the API subscription check.

**Dlubal API = development tool only (user directive, 2026-12-05).** The Dlubal API may be used
freely during development (oracle tests, data discovery), but **the Bar product must never use it**:
no runtime calls, no linking/bundling of `dlubal.api`, gRPC stubs or Dlubal files, no feature that
needs RSTAB installed. All API code lives only in `tests/oracle/` and `tools/`, never in `src/`.
Bar must build, run and pass its tests on a machine without RSTAB (golden data covers the oracle).

If a task seems to need something on the NOT ALLOWED list, stop, record it in
`docs/DECISIONS.md` as an open question, and pick an allowed route (manual + textbook + oracle testing).

## 3. Tech stack (decided; change only via an ADR in `docs/DECISIONS.md`)

| Area | Choice |
|---|---|
| Language | C++20 (MSVC 2022, also must compile with clang-cl) |
| Build | CMake ≥ 3.28 + Ninja, `CMakePresets.json`, vcpkg manifest mode |
| GUI | Qt 6 Widgets (LGPL, dynamic linking) + Qt Advanced Docking System |
| 3D graphics | Own renderer on OpenGL 4.5 core via `QOpenGLWidget` (instancing, GPU picking, SDF text). ADR-003 |
| Linear algebra | Eigen 3.4 |
| Sparse direct solver | Intel oneMKL PARDISO (default); Eigen SimplicialLDLT / CHOLMOD fallback |
| Eigenvalues | Spectra (shift-invert Lanczos) for modal + buckling |
| Persistence | SQLite project file `*.bar` (single file, versioned schema) |
| Scripting | Embedded CPython via pybind11 (+ QJSEngine for JavaScript) |
| Public API | gRPC server of our own (own .proto; not Dlubal's) |
| Tests | GoogleTest (unit), Python pytest (oracle/differential), Catch-style benchmarks |
| Report | HTML templates → PDF (QtPdf / QTextDocument), MathML formulas via MathJax-free renderer |
| i18n | Qt Linguist (`.ts`/`.qm`) |
| Format/lint | clang-format (repo `.clang-format`), clang-tidy, warnings as errors in CI |

## 4. Repository layout (target)

```
Bar/
  CLAUDE.md  PLANNING.md  TASKLIST.md  progress.md  progress.html  PROMPT_INICIAL.md
  CMakeLists.txt  CMakePresets.json  vcpkg.json  .clang-format
  src/
    core/        units, math, ids, events, undo/redo, settings
    model/       object model (nodes, members, sections, materials, supports, hinges, loads ...)
    io/          .bar SQLite format, import/export (IFC, DXF, SAF, CSV/XLSX)
    library/     section & material & standard libraries (+ section property calculator)
    loads/       load cases, actions, combination engine, load wizards (snow, wind, area->member)
    solver/      FE kernel: assembly, linear, 2nd order, large deformation, nonlinear, warping
    analysis/    stability, modal, spectral, time history, pushover, construction stages
    design/      steel, concrete, timber, aluminum, glass, joints, foundations, craneway
    results/     result storage, combination envelopes, result queries
    report/      printout report engine
    scripting/   python / javascript bindings
    api/         gRPC server
    gui/         Qt application, docks, tables, dialogs
    render/      OpenGL renderer, scene graph, picking, result diagrams
  libdata/       our own section/material/standard data (CSV/JSON + build-time SQLite)
  tests/
    unit/        gtest
    oracle/      pytest: build identical models in RSTAB (API) and Bar, compare results
    benchmarks/  textbook benchmarks with closed-form answers (NAFEMS-style)
  tools/         update_progress.py, inventory extraction, oracle harness helpers
  docs/          RE_POLICY.md, DECISIONS.md, SESSION_LOG.md, inventory/, specs/
  reference/     (git-ignored) screenshots, videos, exported RSTAB result tables
```

## 5. Engineering rules

1. **Correctness first, then speed.** Every solver/design feature ships with
   (a) closed-form unit tests and (b) at least one oracle test against RSTAB with stated tolerance
   (default: displacements and internal forces rel. error ≤ 0.1 %, design ratios ≤ 0.5 %, or
   documented reason). A feature is not `[x]` in TASKLIST without these.
2. **Internal units are SI** (N, m, s, rad, Pa, kg). Unit conversion only at UI/IO boundaries
   (`core/units`). Never store display units.
3. **Model ≠ GUI.** `model/`, `solver/`, `analysis/`, `design/` must not depend on Qt Widgets.
   (QtCore allowed only in `core/` if justified; prefer std.) Everything must be drivable headless
   from tests, scripts and the API.
4. All model edits go through **commands** (undo/redo) — the GUI, scripts and the API use the same
   command layer.
5. Standards (Eurocodes, AISC …) are implemented as **data + small rule modules** per standard /
   national annex, with clause references in code comments (`// EN 1993-1-1 §6.3.2.2 (2)`).
6. Determinism: identical input → bit-identical results with a fixed thread count; parallel
   results equal within 1e-12 rel.
7. Performance budget (to be checked by benchmarks): 10 000-member frame linear static < 2 s;
   GUI 60 fps with 50 000 members displayed.
8. No new third-party dependency without an ADR entry (license must allow commercial closed
   distribution: MIT/BSD/Apache/LGPL-dynamic/MPL).
9. Keep functions small, prefer value types and `std::span`, no raw `new`/`delete`, no exceptions
   across module APIs (use `std::expected`-style results in solver/design).

## 6. How to get reference data from RSTAB (oracle workflow)

- Python with the API: `"C:\Program Files\Dlubal\RSTAB 9.16\bin\python.exe"` (has `dlubal.api`
  2.16 + grpcio). RSTAB must be running with the web service enabled. Check
  `get_subscription_info` first: the API may need a web-service subscription. If it is
  unavailable, fall back to UI automation + table export and record that in `DECISIONS.md`.
- Harness lives in `tests/oracle/`. Each case: one parametric model definition (our neutral
  YAML/JSON) → builder for RSTAB (API) + builder for Bar → run both → compare → save both result
  sets under `tests/oracle/golden/` (our own computed numbers, committed) so CI can run without RSTAB.
- UI/feature discovery: use REA native UI tools (`observe_native_ui`, `capture_native_ui_scenario`,
  `trace_native_ui_action`) and screenshots. Store observations as Markdown specs in
  `docs/specs/<feature>.md` (what it does, inputs, options, outputs, edge cases) with images in
  `reference/` (git-ignored; we don't redistribute Dlubal screenshots).
- Manual: crawl with the Chrome tools (the TOC is client-side rendered) and summarise each chapter
  into `docs/specs/` in our own words with a link back. Do not paste manual text verbatim.

## 7. Session ritual

Start:
1. Read CLAUDE.md → TASKLIST.md → last entry of docs/SESSION_LOG.md.
2. Pick the first not-done task in the lowest active phase (or the one the user asks for).
3. Mark it `[~]` in TASKLIST.md.

End (always, even if interrupted early):
1. Update task markers in TASKLIST.md: `[ ]` todo · `[~]` in progress · `[x]` done · `[!]` blocked (add reason).
2. Add a dated entry on top of `docs/SESSION_LOG.md`: done, decisions, blockers, next step,
   **what the user can test now** (exact steps in Spanish).
3. Run `python tools/update_progress.py` → regenerates `progress.md` and `progress.html`.
4. Commit and push (see "Git workflow" below).

### Git workflow (directive from the user, 2026-12-05)

- **Commit and push are mandatory and need no further confirmation.** Remote: `origin`
  (https://github.com/larrezze-dev/Bar.git), branch `main`.
- Commit after **every completed task** (or coherent sub-step of a big task) and at the end of every
  session; push right after each commit (`git push origin main`).
- Message: `<TASK-IDs>: <imperative summary>` (e.g. `P2-01: add 3D Timoshenko beam element`), body
  with details if useful, ending with the attribution line required by the environment.
- Before committing: build and unit tests must pass (`tools/check.ps1`), or the commit message
  says `WIP` and why. Never commit build outputs, `vcpkg_installed/`, `reference/` (Dlubal
  screenshots), API keys or `%LOCALAPPDATA%\Dlubal\api\config.ini` contents.
- Never force-push or rewrite pushed history. If a push is rejected, `git pull --rebase` and retry;
  report conflicts to the user instead of resolving them destructively.

## 8. Things to avoid

- Do not ask the user to do anything in RSTAB, take screenshots, or look things up.
- Do not mark a task done without tests. Do not delete or weaken failing oracle tests; investigate.
- Do not start the GUI translation before P12.
- Do not reproduce RSTAB's layout, icons or dialog design; design our own UX (see PLANNING §6).
