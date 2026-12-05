# Prompt inicial (pégalo en una sesión nueva de Claude Code abierta en C:\_MyFiles\Coding\Bar)

---

Empezamos el proyecto **Bar**. Lee primero `CLAUDE.md`, después `PLANNING.md`, `TASKLIST.md`,
`docs/RE_POLICY.md` y la última entrada de `docs/SESSION_LOG.md`. Sigue sus reglas, en especial:

- RSTAB 9.16 (`C:\Program Files\Dlubal\RSTAB 9.16`) es el oráculo de referencia. Obtén tú los datos
  (API oficial `dlubal.api` con el Python de RSTAB, herramientas REA de observación de la interfaz,
  capturas, el manual online con Chrome). **No me pidas capturas ni acciones en RSTAB.** Respeta la
  política clean-room: nada de descompilar binarios ni copiar bases de datos o recursos de Dlubal.
- Háblame en español; código y documentación técnica en inglés; la GUI solo en inglés hasta la fase P12.
- Sin tests no hay tarea terminada: tests unitarios y, cuando aplique, un test de oráculo contra RSTAB.

Objetivo de esta sesión: **la fase P0 completa, en orden**:
1. P0-01 Instala el toolchain (VS 2022 Build Tools con C++, CMake, Ninja, vcpkg, Qt 6, clang-format).
   Si una instalación necesita mi intervención (UAC, licencia), dímelo en una sola línea y sigue con
   lo que no dependa de ello.
2. P0-02 Esqueleto que compile: CMake, presets, vcpkg.json, app Qt vacía «Bar», GoogleTest y git.
3. P0-07 Comprueba enseguida la conexión con la API de RSTAB y la suscripción (es el mayor riesgo).
   Si no hay acceso a la API, documenta el plan alternativo en `docs/DECISIONS.md`.
4. P0-03, P0-05, P0-04, P0-06: inventarios (proto → objetos, contenido de las bases de datos → lista
   de cobertura, manual → índice de especificaciones, interfaz → funciones). Cada elemento del
   inventario debe enlazar con un ID de TASKLIST; añade tareas nuevas a TASKLIST si el inventario
   muestra huecos.
5. P0-08, P0-09, P0-10.

Trabaja de forma autónoma. Usa subagentes en paralelo para los inventarios (manual, proto, interfaz)
cuando ahorre tiempo. Al terminar cada tarea actualiza TASKLIST.md; al final de la sesión sigue el
ritual de CLAUDE.md §7 (SESSION_LOG con «Qué puedes probar», `python tools/update_progress.py`).
