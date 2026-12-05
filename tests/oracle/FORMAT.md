# Neutral test-model format (`*.model.json`, format version 1)

One JSON file per oracle/benchmark case under `tests/oracle/cases/`. The same file is built in
RSTAB (`rstab_builder.py`, via the official API) and in Bar (`barcli`, from P1-11), both are
calculated, and their results are compared (`compare.py`, P2-09).

JSON (not YAML) on purpose: RSTAB's bundled Python has no PyYAML and must stay unmodified.

## Units
Strictly SI everywhere: m, N, N/m, N·m, Pa, rad (angles in the format are **degrees** only where
the key ends in `_deg`), K for temperatures. Stiffness: N/m, N·m/rad. The string `"inf"` means
rigid / fixed; `0` means free / released.

## Top level
```jsonc
{
  "format": "bar-testmodel", "version": 1,
  "name": "frame_2d_portal_01",
  "description": "Fixed-base portal frame, UDL on beam + horizontal nodal load",
  "tags": ["linear-static", "2d", "P2-09"],      // free; first TASKLIST id = feature covered
  "model_type": "3D",                              // 3D | 2D_XZ | 2D_XY
  "materials":  [{ "no": 1, "name": "S235" }],     // library name (RSTAB DB name for now)
  "sections":   [{ "no": 1, "name": "IPE 300", "material": 1 }],
  "nodes":      [{ "no": 1, "xyz": [0, 0, 0] }],
  "members":    [{ "no": 1, "type": "beam", "nodes": [1, 2], "section": 1,
                   "section_end": null, "rotation_deg": 0,
                   "hinge_start": null, "hinge_end": null }],
  "member_hinges": [{ "no": 1, "n": "inf", "vy": "inf", "vz": "inf",
                      "mt": "inf", "my": 0, "mz": "inf" }],
  "nodal_supports": [{ "no": 1, "nodes": [1],
                       "translation": ["inf", "inf", "inf"], "rotation": ["inf", "inf", "inf"] }],
  "static_analysis": { "type": "linear" },         // linear | second_order | large_deformation
  "load_cases": [{
      "no": 1, "name": "G", "self_weight": false,
      "nodal_loads":  [{ "nodes": [2], "force": [10000, 0, 0], "moment": [0, 0, 0] }],
      "member_loads": [{ "members": [2], "kind": "force", "distribution": "uniform",
                         "direction": "global_z", "magnitude": 5000 }]
  }],
  "load_combinations": [{ "no": 1, "name": "1.35G", "items": [[1, 1.35]] }],
  "expected": { }                                  // optional closed-form values for benchmarks
}
```

### Member types
`beam`, `truss`, `truss_only_n`, `tension`, `compression`, `buckling`, `cable`, `rigid`,
`coupling_rigid_rigid`, `coupling_rigid_hinge`, `coupling_hinge_rigid`, `coupling_hinge_hinge`,
`spring`, `definable_stiffness` (extended as features land).

### Member loads (v1 subset)
`kind`: `force` | `moment`. `distribution`: `uniform` | `concentrated` (`a` = distance from start, m) |
`trapezoidal` (`magnitude_1`, `magnitude_2`, `a`, `b`). `direction`: `local_x|y|z`, `global_x|y|z`
(true length), `global_x|y|z_projected`.

Global axis convention follows RSTAB defaults: Z is vertical **downwards** (gravity +Z). Bar adopts
the same default so numbers compare 1:1; Bar may later offer Z-up as a display option.

## Results file (`*.results.json`, written by both builders)
```jsonc
{ "source": "rstab-9.16" | "bar-x.y.z", "case": "<name>", "loadings": {
    "LC1": { "nodes":   { "2": { "u": [ux, uy, uz], "phi": [rx, ry, rz] } },
             "support": { "1": { "f": [Px, Py, Pz], "m": [Mx, My, Mz] } },
             "members": { "1": [ { "x": 0.0, "N": 0, "Vy": 0, "Vz": 0, "MT": 0, "My": 0, "Mz": 0 } ] } } } }
```
Member results are compared at member ends and extremes; `compare.py` interpolates where the
stations differ.
