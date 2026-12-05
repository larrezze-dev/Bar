# Parameterized input & scripts — functional spec (clean-room summary)

Source (RSTAB 9 online manual, summarised in our own words):
[Parameterized Input](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003449) ·
[Global Parameters](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003450) ·
[Formulas](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003451) ·
[Scripts](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003475) ·
[Console](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003500) ·
[Script Manager](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003501)

## Concept
- Any numeric input (table cell or dialog field) can hold a formula instead of a constant; formulas may reference global parameters and object properties. Changing a parameter re-evaluates all dependent formulas. Formulas are stored in the model, enabling template models.

## Global parameters
- Table: Name (ASCII, no spaces, unique; used in formulas), Symbol (HTML-styled with sub/sup; if equal to a block parameter symbol it links to blocks), Unit group (length, force, density... grouped by category), Definition type `Value` | `Formula`, Value or Formula, (comment).
- Access: table toolbar button, Edit Formula dialog, Edit menu.
- No self-reference; dependency graph must be acyclic.

## Formulas
- Entry: table toolbar button, coloured cell corner, button beside dialog fields, or type directly with leading `=` (e.g. `=2.5*PI`, `=2.5ft*PI`).
- Syntax: JavaScript-like expressions. Operators + - * / % == != < <= > >= && ||; ternary `a > b ? 1 : 2`; `if (a > b) 1; else 2`.
- Constants: PI, exp(1).
- Functions: pow, sqrt, sqr (square), sin/cos/tan (+ inverse), sinh/cosh/tanh, log, ln, exp, abs, int (truncate), deg2rad, rad2deg.
- No comments allowed; decimal point only; floating equality is unreliable.
- Values in SI base units unless a unit suffix is attached (ft, in, kip, lbf, ...).
- Object references: `collection[number].property`, e.g. length of member/line 3; a reference browser lists available properties.
- Live preview of result in dialog; parameter picker with "insert".
- Cell markers: yellow corner = formula present; red = invalid formula; tooltip shows formula. Toggle view formula vs value; button to delete formula (keeps value).

## Scripts
- JavaScript engine to create/modify/delete topology, load cases and loads. Not allowed: file open/close/create, start calculation, read results, IPC (use external API instead).
- Extensions: unit suffixes in assignments (`nodes[1].coordinate_1 = 5ft`); global math functions/constants (no `Math.` prefix); `^` as power operator; Sylvester vector/matrix library; `run(script)` to execute another script; `include(script)` to import functions.
- Evaluation time limit for formulas and scripts: default 3 s, configurable in program options.

## Console
- Interactive REPL panel (View menu/toolbar): auto-completion of functions and object properties; property browser dialog inserts references; Enter executes; errors printed; `clr` clears; `console.log()` output for debugging.

## Script manager
- Tree of script folders: shipped examples category with an `includes` library folder; user categories.
- Folder ops: new, rename, delete. Script ops: new, edit (opens external editor associated with .js), rename, delete, run (double-click or Run).
- Input window: optional XML file next to the script (same base name) declaring arguments (argument name, default value, label); Properties opens/creates it; run shows a generated parameter form ("script wizard").

## Implementation notes for Bar
- P11-02 (global parameters, formulas), P10-04 (scripting & script manager; JavaScript), P11-01 (blocks using parameters/scripts), P3-08 (formula cells in tables).
- Formula engine: own expression parser (safe, deterministic) rather than a full JS engine for cell formulas; scripts can use embedded JS (e.g. QuickJS) plus Python per P10-04. Keep formula syntax compatible with the list above.
- Unit-aware literals need core/units (P1-01).
- Dependency graph (P1-09) must include parameter→formula→object edges; re-evaluation inside one undoable command.
- Gaps: scripting console REPL with autocomplete; XML-declared script input forms; evaluation time limit; object-property references in formulas.
- Open questions: complete list of object reference properties; whether formulas allowed on non-numeric fields (e.g. lists of node numbers).
