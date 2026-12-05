# Session log (newest on top)

Template for each entry (keep the `## ` heading format — the dashboard parses it):

```
## YYYY-MM-DD — Session N — short title
- Hecho: …
- Decisiones: …
- Bloqueos: …
- Siguiente paso: …
- Qué puedes probar: (pasos exactos, en español)
```

## 2026-12-05 — Sesión 0 — Arranque del proyecto
- Hecho: revisada la instalación de RSTAB 9.16 (API gRPC oficial con esquema para 134 tipos de objeto, Python incluido con `dlubal.api` 2.16, 10 add-ons de diseño, 14 idiomas de GUI, bases de datos SQLite, modelos de ejemplo). Creados CLAUDE.md, PLANNING.md, TASKLIST.md, la política de referencia (clean-room), el registro de decisiones y el panel de progreso.
- Decisiones: stack C++20 + Qt 6 + Eigen/PARDISO + SQLite (ADR-001). RSTAB se usa como «oráculo» de caja negra mediante su API y la observación de la interfaz, sin descompilar (ADR-005).
- Bloqueos: este PC aún no tiene CMake, el compilador MSVC ni Qt → tarea P0-01.
- Siguiente paso: P0-01 (instalar el toolchain) y P0-02 (esqueleto de la app que compile).
- Qué puedes probar: abre `progress.html` en el navegador; haz clic en cada fase para ver sus tareas.
