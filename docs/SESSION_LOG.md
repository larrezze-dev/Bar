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

## 2026-12-05 — Sesión 1c — Exploración de resultados, bibliotecas y diseño (P0-11, P0-12)
- Hecho: exploración automática de RSTAB (solo UI Automation dirigida a RSTAB, sin teclado/ratón global, sin guardar nada). P0-11: árbol de resultados, menú Results, catálogo de tablas de resultados con columnas y unidades, diagramas de resultados, escala de colores, detalle de comprobaciones de acero con cláusulas e informe de impresión (`docs/inventory/ui_features.md` §10). P0-12: biblioteca de materiales (2 015 series, recuentos por tipo), perfiles (182 formas, 1 118 series de acero normalizadas, recuentos de tamaños I/U/T), formas paramétricas y compuestas, viguetas SJI (VJ/VJG), configuración de diseño de acero EN 1993 (`content.md` §3.5/§4.1/§7, nuevo `design_config.md`). 9 tareas nuevas en TASKLIST (P0-13, P4-09..11, P7-13/14, P9-19..21).
- Decisiones: RSTAB 9.16 no tiene módulo de diseño de vidrio ni de uniones de acero → P9-08 se limita a grupos de combinación de vidrio. Las listas completas de materiales/perfiles de Dlubal no se copian al repo (solo recuentos y nombres de familias).
- Incidentes: ninguno. Ninguna entrada fue a ventanas ajenas; se cancelaron dos avisos de copia de seguridad automática de RSTAB; RSTAB quedó cerrado como estaba.
- Bloqueos: P0-07/P0-08 siguen esperando la clave de API de Dlubal. Huecos: diálogos de configuración de hormigón/madera/aluminio/cimentaciones y fuego (→ P0-13).
- Siguiente paso: empezar P1 (unidades, almacén de objetos, deshacer/rehacer); P0-13 cuando convenga.
- Qué puedes probar: abre `progress.html` (P0 casi completa, 177 tareas). Puedes leer `docs/inventory/design_config.md` para ver la configuración de diseño de acero detectada. La app `C:\_MyFiles\Coding\Bar\build\debug\bin\Bar.exe` no cambia en esta sesión.

## 2026-12-05 — Sesión 1b — La app compila y arranca
- Hecho: Qt 6.12 compilado con vcpkg (1,4 h, una compilación a la vez por falta de RAM). Bar compila sin avisos (warnings como errores), 2 tests unitarios OK, la ventana arranca (prueba automática con captura `tools/smoke_gui.ps1`). Corregido el despliegue de plugins de Qt (plataforma y estilo). `tools/check.ps1` completo en verde. P0-01, P0-02, P0-09 terminadas.
- Decisiones: directiva del usuario — la API de Dlubal solo para desarrollo, nunca en el producto (CLAUDE.md §2, comprobación automática en check.ps1). Commits y push automáticos tras cada tarea (CLAUDE.md §7).
- Bloqueos: P0-07 sigue esperando la clave de API de Dlubal.
- Siguiente paso: P0-11/P0-12 (exploración de resultados y bibliotecas en la interfaz) y empezar P1 (unidades, almacén de objetos, deshacer/rehacer).
- Qué puedes probar: ejecuta `C:\_MyFiles\Coding\Bar\build\debug\bin\Bar.exe`. Debe abrirse la ventana «Bar 0.0.1» con los paneles Model (Structure/Loads/Results), Properties y Messages, y el menú Help > About Bar. Todavía no hay modelo ni cálculo: es el esqueleto.

## 2026-12-05 — Sesión 1 — Fase P0: toolchain, esqueleto e inventarios
- Hecho: toolchain detectado (VS 2026 Insiders: MSVC 19.52, CMake 4.3, Ninja, clang-format) + vcpkg propio; esqueleto CMake/Qt/GoogleTest (sin compilar aún); formato neutro de modelos de prueba + builder RSTAB validado en seco; tools/check.ps1; inventarios completos: esquema API (147 objetos, 12 800 campos), contenido (496 normas, 94 países con mapas), manual (188 capítulos + 19 manuales de add-ons, 23 specs), interfaz (menús, navegador, tablas, ~60 diálogos). TASKLIST pasa de 119 a 168 tareas, con correcciones (nodo «sobre línea», rotación «superficie», apoyos en barra continuos, historia temporal no lineal explícita, vidrio solo combinaciones).
- Decisiones: ADR-006 (oráculo vía API: ~7 llamadas por caso, modelo nuevo y cerrado sin guardar, resultados guardados en el repo). Q4: 6 de 7 bases de datos de RSTAB están cifradas → no se descifran; se usa API/Geo-Zone/interfaz.
- Bloqueos: (1) P0-07 necesita tu clave de API Dlubal (plan Free). (2) La compilación de Qt con vcpkg fue detenida por falta de memoria (3 GB libres de 16); pendiente de relanzar con menos paralelismo.
- Incidente: durante la exploración de la interfaz, ~450 pulsaciones de flechas/Inicio/AvPág fueron a la ventana «DeepSeek Harness» en vez de a RSTAB (sin texto ni Enter). Desde entonces solo se usan clics dirigidos a la ventana de RSTAB.
- Siguiente paso: relanzar vcpkg → compilar y ejecutar la app (cierra P0-01/P0-02/P0-09); con la clave, primer caso de oráculo (P0-07) y exportar los ejemplos .rs9 (P0-08); luego P0-11/P0-12 y empezar P1.
- Qué puedes probar: abre `progress.html` (168 tareas, P0 al ~60 %). Puedes leer `docs/inventory/content_summary.md` y `docs/specs/manual_index.md` para ver el alcance detectado.

## 2026-12-05 — Sesión 0 — Arranque del proyecto
- Hecho: revisada la instalación de RSTAB 9.16 (API gRPC oficial con esquema para 134 tipos de objeto, Python incluido con `dlubal.api` 2.16, 10 add-ons de diseño, 14 idiomas de GUI, bases de datos SQLite, modelos de ejemplo). Creados CLAUDE.md, PLANNING.md, TASKLIST.md, la política de referencia (clean-room), el registro de decisiones y el panel de progreso.
- Decisiones: stack C++20 + Qt 6 + Eigen/PARDISO + SQLite (ADR-001). RSTAB se usa como «oráculo» de caja negra mediante su API y la observación de la interfaz, sin descompilar (ADR-005).
- Bloqueos: este PC aún no tiene CMake, el compilador MSVC ni Qt → tarea P0-01.
- Siguiente paso: P0-01 (instalar el toolchain) y P0-02 (esqueleto de la app que compile).
- Qué puedes probar: abre `progress.html` en el navegador; haz clic en cada fase para ver sus tareas.
