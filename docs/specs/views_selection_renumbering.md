# Work planes, selection, views, measure, renumbering — functional spec (clean-room summary)

Source (RSTAB 9 online manual, summarised in our own words):
[Program Functions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003332) ·
[Work Planes and Grids](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003430) ·
[Selection Options](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003433) ·
[Views and Visibilities](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003333) ·
[User-Defined Views](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003334) ·
[Visibilities](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003335) ·
[Measure](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003470) ·
[Renumber](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003471) ·
[Individually](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003472) ·
[Automatically](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003473) ·
[Shift](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003474)

## Work plane
- Determines the fixed coordinate for clicks in the 3D view; drawn as two green axes meeting at the plane origin.
- Settings: CS (global or user), orientation (XY/YZ/XZ or UV/VW/UW), origin coordinates (typed or picked).
- Toolbar: open dialog, pick origin, quick XY / YZ / XZ.
- Interactive: hover grid edge → handles to drag plane to another level; middle handle snaps origin to a node/point.

## Grid / snap
- Grid visible (bool); identical for all windows (bool, else per view).
- Number of grid points: dynamic by model size (recomputed after edits) or manual counts in ± per direction; polar grid: number of circles.
- Grid snap enabled independent of visibility.
- Grid line every N points (per direction 1/2).
- Cartesian spacing per direction; polar: radial spacing R and angular spacing α; rotation β of grid in plane.
- Snap sensitivity is a global display setting.

## Selection
- Selection and pre-selection (hover) colours configurable.
- Click selects (replaces); Ctrl+click or "add to selection" mode adds.
- Window: left→right = fully inside; right→left = crossing (partially inside). Distinct colours for both.
- Alternative shapes: rhomboid, ellipse, circle, freehand lasso — same direction rule.
- Select in plane: choose object types, then plane by 3 points or polygon boundary.
- Select free nodes (nodes not used by any member) → then Delete.
- Find by number: object type + number → selects, marks with persistent arrow until next click.
- Navigator: clicking an object selects it; clicking a property item (section, material...) selects all users.
- Tables: row click selects (toggle), property rows select users.
- Object selections (rule-based, see guide_objects.md).
- Double-click or Edit > Edit Selection opens the (multi-)edit dialog.

## User-defined views
- Saved view = camera (angles, zoom), visible part (visibility), and display-navigator settings.
- Actions: new from current, replace selected with current, toggle "switch views by click" (auto-update), delete.
- Viewpoint dialog: view angles α, β, γ; save as user view angle (toolbar recall); preset standard views; optional user CS for view axes.

## Visibilities
- From selection: selected + related (definition objects, e.g. member → its nodes); selected only; hide selected; by window (left→right inside, right→left crossing); previous visibility (undo); reverse visibility (complement); exit visibility mode.
- Hidden objects drawn with reduced intensity (transparency set in program options) or not at all (display option).
- Generated visibilities: automatic groupings by object type/criteria (e.g. members by section, material, type, plane) with filter; combine checked items as union (default) or intersection.
- OS-based visibilities: list of object selections; buttons new OS, edit OS, add/remove picked object to OS, activate all, invert, union vs intersection, include related objects toggle, extra options menu.
- To persist a visibility, save as user-defined view.

## Measure
- Tools: distance between 2 nodes (also arbitrary work-plane points), and other distance/angle variants (node–member, angle between members etc. — exact list in menu screenshot).
- Live readout of distance/angle at cursor during picking; final dialog lists reference coordinates, distance (components) or angle; when results exist, shows nodal deformations too.
- Dialog input fields offer a "Measure" pick to fill a length from geometry.

## Renumber
- Loads follow renumbered objects automatically.
- Individually: category + object type, start number, increment; click objects in sequence; only free numbers; category switchable mid-session. Not for loads/LCs.
- Automatically (on selection): CS; three axis priorities each with ± direction (sort key = lexicographic on coordinates); object types nodes, members, representatives with start number and increment; only basic objects. Numbers freed during the operation may be reused.
- Shift: for selected basic objects add an increment (may be negative; result ≥ 1). For load-related categories (imperfection cases, LCs, COs, RCs, actions, ...) give range from–to and increment. Target numbers must be free.

## Implementation notes for Bar
- P3-03 (views, camera, user views), P3-04 (selection modes, visibilities), P3-05 (grid snap), P3-10 (work planes), P1-02 (numbering).
- Gaps: measure tools; renumber (individual/automatic/shift incl. loads and LC ranges); find by number; select free nodes; select in plane; lasso/ellipse/rhomboid selection shapes; generated visibilities with union/intersection.
- Renumbering must be one undoable command, conflict-free (two-phase: temporary ids then final), updating all references (loads, sets, results invalidated).
- Open questions: full list of measure functions; exact generated-visibility categories (check P0-06 UI discovery).
