# Progreso — Bar

_Generado automáticamente por `tools/update_progress.py` el 2026-12-05 17:36. No editar a mano._

**Avance global (ponderado): 0.0 %**  `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░`

Tareas: 0 hechas · 0 en curso · 0 bloqueadas · 119 en total

## Fases

| Fase | Nombre | Avance | Hechas / Total |
|---|---|---|---|
| P0 | Bootstrap, toolchain & discovery | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 10 |
| P1 | Core & model | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 11 |
| P2 | Linear static solver | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 10 |
| P3 | GUI shell & graphic editor | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 12 |
| P4 | Sections & materials | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 7 |
| P5 | Loads & combinations | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 13 |
| P6 | Nonlinear analysis | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 9 |
| P7 | Results & report | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 7 |
| P8 | Dynamic & stability add-ons | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 9 |
| P9 | Design add-ons | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 14 |
| P10 | Interop & automation | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 5 |
| P11 | Advanced modelling & standards breadth | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 6 |
| P12 | Localisation & release | `░░░░░░░░░░░░░░░░░░░░` 0.0 % | 0 / 6 |

## En curso

- (nada)

## Bloqueadas

- (nada)

## Próximas tareas

- **P0-01** Install toolchain: VS 2022 Build Tools (C++), CMake, Ninja, vcpkg, Qt 6 (LGPL), clang-format; record versions in docs/DECISIONS.md
- **P0-02** git init, .gitignore, .clang-format, CMakeLists.txt, CMakePresets.json, vcpkg.json; empty Qt app "Bar" builds & runs; GoogleTest wired
- **P0-03** tools/extract_inventory.py: parse RSTAB rstab/*.proto → docs/inventory/objects.md (object types, fields, enums) — our own summary, no proto copies
- **P0-04** Crawl RSTAB 9 online manual (Chrome tools); build docs/specs/manual_index.md (chapters → our summaries → TASKLIST IDs)
- **P0-05** Inventory of RSTAB content coverage: list of standards/national annexes, section families, material families, load zone maps (query DBs for names/counts only) → docs/inventory/content.md

## Últimas sesiones

### 2026-12-05 — Sesión 0 — Arranque del proyecto

- Hecho: revisada la instalación de RSTAB 9.16 (API gRPC oficial con esquema para 134 tipos de objeto, Python incluido con `dlubal.api` 2.16, 10 add-ons de diseño, 14 idiomas de GUI, bases de datos SQLite, modelos de ejemplo). Creados CLAUDE.md, PLANNING.md, TASKLIST.md, la política de referencia (clean-room), el registro de decisiones y el panel de progreso.
- Decisiones: stack C++20 + Qt 6 + Eigen/PARDISO + SQLite (ADR-001). RSTAB se usa como «oráculo» de caja negra mediante su API y la observación de la interfaz, sin descompilar (ADR-005).
- Bloqueos: este PC aún no tiene CMake, el compilador MSVC ni Qt → tarea P0-01.
- Siguiente paso: P0-01 (instalar el toolchain) y P0-02 (esqueleto de la app que compile).
- Qué puedes probar: abre `progress.html` en el navegador; haz clic en cada fase para ver sus tareas.

