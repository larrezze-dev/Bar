# GUI settings (functional parts) — spec

Source (RSTAB 9 manual, summarised in own words):
- [Graphical User Interface and Settings](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003272)
- [Changing Program Language](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003276)
- [Changing Units](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003277)
- [Adjusting Color and Display of Objects](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003278)
- [Adjusting Working Directory](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006058)
- [Exporting and Importing Settings](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/005997)
- [Navigator](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003279), [Tables](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003274), [Dialog Boxes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003280)
- [Graphics Control](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003283)
- [Program Capacity](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003576)
- [Program Options](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004054)

## Units and decimals
- Dialog organised by category (geometry, sections, materials, loads, results, add-ons…); per quantity: unit + number of decimals.
- Changing units at any time converts displayed values (internal storage unchanged).
- Dialogs have a units button opening the dialog filtered/flagged (red marker) for their quantities.
- Templates: save current set by name; load from user templates or built-in `Metric` and `Imperial` profiles.
- Installation default derived from country.

## Language
- UI language in program settings; restart required. Report language is independent (see printout_reports.md).

## Display properties
- Category tree of all graphical objects (model objects, loads, results, symbols).
- Per object: colour, line type/width, symbol size, numbering type & alignment, font, load vector scale, etc.
- Two independent profiles: Screen and Report, with synchronise button.
- Presets for dark (default black) and white background.
- Context-menu slider for quick symbol/vector size scaling.

## GUI settings file
- Export/import selected parts: display properties, report templates, page-settings/header templates, other program settings, unit templates (assumed). Import applies as new defaults. Use: company-wide standardisation.

## Working directory
- Temp folder per program version and instance; models unpacked there while open; cleanup on normal exit; leftovers after crash with an info file.

## Navigator / tables state colours
- Normal: black; error: red; unused: blue; generated (read-only, edited via parent): purple; on locked layer: grey. Tables: red empty cell = referenced but undefined.
- Context menu "Information about input errors" and "References".
- Selection sync navigator ↔ graphics ↔ tables (table sync toggles: select-in-graphic, show-in-table).
- Navigator tabs: Data, Display (visibility check boxes per object/attribute, rendering options), Views (user views, visibilities/partial views, groups), Results.

## Dialog conventions
- Footer buttons: help, units, display properties, jump to graphics (hide dialog), graphical pick, show formulas, remember last entry (persist as defaults), OK, Cancel, Apply & Next.
- Type-list dialogs (e.g. support types): list with new, copy, select all, invert, delete; graphical assignment.
- Object Properties panel for in-workflow editing of member properties.

## Graphics control
- Mouse: LMB select (Ctrl add, Shift remove; cursor shows +/−), double-click edit, drag move, Ctrl-drag copy; RMB context menu; RMB-drag zoom window; wheel zoom about cursor (touchpad pinch); MMB-drag pan; Ctrl+MMB rotate; RMB+wheel rotate; Alt + MMB rotate about selected node.
- ViewCube: click faces/edges, drag to rotate, middle-click resets to axonometric.
- View commands: show all, axonometric, user viewpoint, perspective toggle, view +X, −Y, +Z, −X (and others via menu).
- Customisable keyboard shortcuts per command with reset to defaults.
- Render modes: wireframe (section outlines), transparent solid, solid (no pick-through).

## Program options (global)
- Options tab: graphical input/display settings, each with optional advanced settings. Notable:
  - Auto-connect members: on placement, crossing members are connected by internal nodes of type "on member" (members not split). Default on; turn off for crossing diagonals.
  - Automatic backup copy: periodic + before each calculation, stored in project folder; can be disabled for large models.
- Settings tab: language, unit system, date format, 3D graphics settings, working directory.

## Capacity limits
- Up to 999,999 objects per object category; 999,999 load objects per load type per load case; 999,999 LCs/DS/COs in total. Bar: IDs as 32-bit ints, no hard cap needed but validate ≤ 999,999 for RSTAB interop.

## Implementation notes for Bar
- Tasks: P1-01 (units/decimals/templates), P3-01 (settings, theme, options), P3-02/P3-03/P3-04 (render modes, navigation, selection), P3-07/P3-08 (navigator, tables, state colours), P3-09 (dialogs, property panel), P3-11 (display properties), P1-02 (ID limits), P12-01 (language).
- Gaps to add: settings export/import file; keyboard shortcut customisation; auto-connect crossing members; autosave/backup; screen vs report display profiles.
- Open questions: full list of Program Options entries (needs UI discovery P0-06).
