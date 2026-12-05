# Digital twins (sensors) — functional spec

Source (RSTAB 9 manual, summarised in own words):
- [Digital Twins](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006207)
- [Sensors](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006208)
- [Sensor Value Definitions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006209)
- [Sensor Sets](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006210)

## Purpose
- Store monitoring sensors and measurements (deformation, noise, …) in the model, compare with computed results, flag threshold exceedance; data typically pushed via API.

## Object: Sensor Value Definition
- Original value type enum: `User-defined | Single`, `User-defined | Function`, `Program result | Single`, `Program result | Function`.
- User-defined: x/y value descriptors — name/symbol, HTML symbol, variable name (for parametrised import), unit (free text), decimals. For functions, x data type enum: `Double`, `Date and time`, `Date`, `String`.
- Program result: analysis type (static, modal, …), load case or load combination (RC and design situations not allowed — envelopes), result type (internal force, deformation, support force, strain, …), component. Function variant: result type + function result type, defined like calculation-diagram monitors.
- Thresholds: warning limit, alarm limit → status colours green (OK, below warning) / yellow (warning) / red (alarm). For functions: choose which value decides sensor status.
- Referenced value (program result | single): allowed deviation and match-rate settings to compare computed values with reference measurements (e.g. hit-rate method of wind engineering guidelines).

## Object: Sensor
- Location type: `Point` (arbitrary position on member) with coordinates, or `Node` (existing node); graphical pick.
- Measurements table: rows referencing sensor value definitions (or create new inline); columns Original value (program result shown, or user entry), Referenced value, Status (OK / Warning / Alarm).
- Context sections depending on definition: Description (user-defined), Result location node (program result), Values table of measurement series (user-defined function).

## Object: Sensor Set
- List of sensor numbers (graphical pick).
- Evaluation type: `Single value` or `Function`; select one sensor value definition.
- Output: mean, extremes, standard deviation, hit rate.

## Implementation notes for Bar
- No existing task. Propose P11-xx "Digital twin: sensors, sensor value definitions, sensor sets, thresholds & statistics; API import of measurements" (depends on P7-01 result query and P10-05 API).
- Low priority; keep data model generic (time series per sensor).
- Open questions: exact hit-rate formula (q) and tolerance parameters; how Point sensors map to member location (member + x?).
