# Model base data — functional spec

Source (RSTAB 9 manual, summarised in own words):
- [Model Base Data](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003402)
- [Main](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003403)
- [Add-ons](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003404)
- [Standards I](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003284), [Standards II](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003405)
- [Settings and Options](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003406)
- [Member Representatives](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003410), [Member Set Representatives](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003411)
- [Model Parameters](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003407)
- [Dependent Models](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004068)
- [Terrain](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003408)
- [History](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003409)

## Entry points
- Same tabbed dialog for "new model" and "edit base data". Opened from File › New / toolbar / project manager (new), File › Base Data / toolbar / navigator context menu on model root (edit).
- Tabs: Main, Add-ons, Standards I, Standards II, Settings and Options, (Member Representatives), (Member Set Representatives), Model Parameters, Dependent Models (edit only), Terrain, History (edit only).

## Main
- Model name: mandatory, doubles as file name. Model description: optional, printed in report only.
- Project: pick target project folder; button to create a project (name, description, folder); project description and data folder shown read-only.
- Model type enum:
  - `3D` — full spatial (6 DOF/node).
  - `2D XZ` — planar frame loaded in its plane (DOFs uX, uZ, φY); variant "2D XZ | 3D" computes spatially (e.g. rotated/unsymmetric sections).
  - `2D XY` — grillage loaded perpendicular to plane (DOFs uZ, φX, φY); variant with 3D calc.
  - `1D X` — continuous beam along X; variant with 3D calc.
  - Changing type later is allowed but may drop data (e.g. 3D → planar removes out-of-plane input). Warn the user.
- Initialisation: `Blank` (default) / `Copy of existing model` / `Template` / `Block`; selection list plus browse button.
- Initial building grid: choose one of 4 grid presets (adjustable) or none.
- Comment: free text printed in report.

## Add-ons
- Check boxes grouped: Analysis add-ons (e.g. warping torsion, structure stability, modal/dynamic, construction stages, pushover…), Design add-ons (per material, standards set in Standards I), Special solution add-ons, Add-ons in development (testing only).
- Activating an add-on adds object properties (e.g. effective lengths, transverse stiffeners, design tabs in the member dialog) and calc options.
- "Standards for classification and wizards": two switches, both on by default — Combination Wizard and Load Wizards (wind/snow generation). Standard-group selection in Standards I depends on them.
- Licence/demo indicator per add-on (Bar: not needed; could show "experimental").

## Standards I
- Rows (areas): LC classification & combination wizard; load wizards (wind, snow); design standard group per material/add-on (row enabled only when add-on active).
- Columns: Standard group → National annex / edition. `CEN` = recommended values.
- Toggle to show superseded editions.
- Info button shows partial safety factors and combination (ψ) factors of selection (content depends on standard).
- Built-in annexes are immutable. User-defined annex: clone a reference annex, give a name suffix, edit factors in the combination-wizard dialog; then selectable in list.
- Timber variants of combination standards (e.g. "EN 1990 | Base + Timber") carry creep parameters (kdef, Kcr) and create material-dependent SLS combinations for hybrid structures.
- Summary section lists the active standards.

## Standards II
- Same structure for special areas; no RSTAB use yet. Bar: reserve structure, no UI.

## Settings and Options
- Gravitational acceleration g: default 10.00 m/s² (editable); used for self-weight, mass conversion and dynamics.
- North alignment: off by default (north = +X); optional angle Φ; enables north arrow display.
- Model tolerances: thresholds for automatic cleanup — merge nodes closer than tolerance, snap members slightly out of a plane into it, classify nearly vertical members as vertical. Defaults suit normal sizes; small models may need lower values. (Exact parameter list not given — see open questions.)
- Options: check boxes "Member representatives", "Member set representatives" (add tabs); dropdown "Activate rule-based coupling generator" with new/edit buttons.
- Global axes: Z down (structural default) or Z up. If Z up, self-weight factor in LC automatically −1.0 in Z. No effect on results otherwise.
- Local axes: regional convention for member principal axes (orientation of local z / y) — affects sign of moments and result labels.
- Shear centre position: `At centre of gravity` (legacy, no geometric torsion coupling) or `Outside centre of gravity` (eccentric shear centre → torsion from unsymmetric sections). Two selection fields (probably for analysis types).
- Costs / CO2 estimation: currency symbol, global adjustment factors for costs and emissions; unit rates entered in materials/sections. See [costs_emissions.md](costs_emissions.md).

## Member / member set representatives
- Representative = template object for a group of members (or member sets) with identical properties; generated automatically and listed in navigator.
- Default member criteria: material, section, member type, length.
- Default member-set criteria: material, section, member type, length, set type, orientation.
- Optional extra criteria from a "consideration of properties" list (e.g. hinges, eccentricities, supports…). Each extra criterion splits groups further.
- Design input is assigned to representatives instead of each member.

## Model parameters
- Location: address/coordinates entered or picked on a map (geo-zone service); on accept, load-zone data (snow, wind, seismic) are retrieved and used by load wizards; location printed in report.
- Free metadata table (client, project name, etc.) used in report cover sheet.
- Model ID and Project ID (GUIDs), read-only, used for interop identification.

## Dependent models
- Read-only table of models linked as "connected model" by Import Support Reactions wizards, with last editor and date.

## Terrain (for CFD wind)
- Definition enum: `None` (default), `Horizontal plane`, `Inclined plane`, `Table` (coordinates in sub-tab).
- Dimensions ΔX, ΔY applied ± from model origin; horizontal-plane offset (vertical distance, e.g. bridges); rotation about Z.

## History
- Table: action (created/modified/saved as version), user, date/time, comment.
- Top row comment applied at next save; also shown in project manager details.
- "Save as Version" entries can be opened in a new window (restore/branch).
- Button to clear history (privacy).

## Implementation notes for Bar
- Tasks: P1-04 (dialog core, model type, gravity, standards, add-ons), P1-09 (tolerance cleanup), P1-10 (store base data, GUIDs, history table in SQLite), P5-03/P5-04 (annex factors, user annex), P5-09/P5-10 (location → zone values), P5-12 (dependent models), P6-07 (shear centre option), P11-01 (init from block), P11-04 (representatives), P11-05 (terrain), P3-10 (initial grid).
- Model type must restrict DOFs at solver level (P2-02) and input fields at UI level.
- Store base data as one row/table with schema version; standards as (area, group, annex, edition) tuples; user annexes as model-local copies with overridden factors.
- Gaps to add: model templates & "initialise from copy/template", user-defined annex editor, model tolerances, history/versions, model metadata/GUIDs, coupling generator.
- Open questions: exact tolerance parameters and defaults (inspect via proto/API inventory P0-03); what the two shear-centre selection fields refer to; precise local-axis convention options; list of preset building grids; whether Bar implements a map/geo-zone service (public data only, P5-09).
