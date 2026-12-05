# Printout reports — functional spec

Source (RSTAB 9 manual, summarised in own words):
- [Printout Reports](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003400)
- [Print Preview](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003452)
- [Printout Report Manager](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003453)
- [Graphics](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003454)
- [Using Multi Print](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003459)
- [Adjusting Printout Report Images](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003460)
- [Additions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003455)
- [Detail Settings](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003456)
- [View](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003457)
- [Printout Report Template](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003458)

## Concept
- A report is a paginated, live preview document stored in the model; several reports per model (e.g. for checker vs engineer), each with its own content.
- Two kinds: detailed (user-selected input, results, design) and short (compact summary of key design results).
- Report window works in parallel with the main UI; has its own menus (Report, Edit, Insert, View) and a chapter navigator.
- RSTAB requires an installed default printer (preview uses the driver). Bar: layout engine independent of printers (PDF-first).

## Creating / opening / printing
- New report: File menu, toolbar, navigator → opens Report Manager → "Save and Show" generates preview.
- Open: double-click in data navigator, or select in manager list.
- Printer & Page Settings tabs: Printer (name, print range, copies, orientation portrait/landscape), Page Setup, Other Settings, Cover Page Settings.
- Print immediately uses stored settings; confirmation after sending.

## Report Manager
- List of reports with name; new/copy; import from template / save as template.
- Chapter tree ("report items") mirroring data navigator (model, loads, imperfections, results, add-ons), sub-items selectable (e.g. Sections › Section values). "Graphics" folder lists printed images. Button to select default report items.
- Per chapter, Main tab:
  - Name (becomes chapter title).
  - Page & sheet numbering: prefix/suffix abbreviations per category (defaults MO model, IM imperfections, LO loads, RE results; ≤2 letters advised); options which to show; "Global" applies current category abbreviation to whole report.
  - Options (chapter dependent): only assigned/used objects; filter (by type + numbers/object selection, graphical/list pick); use table-set result filters (default on) vs own "To Display"; order results by object then loading (default by loading); restrict loading (LC/DS/CO selection tab with to-select/selected lists); principal axes u/v (default) vs input y/z; include load increments.
- To Display tab (when own filters): Values and Min/Max envelope rows/columns; criteria tabs with operator {=, ≠, >, ≥, <, ≤} and and/or chaining (same as table manager).
- Buttons: template import/save, printer settings, report language, Print, Save and Show, OK, Cancel, Apply.

## Graphics in reports
- Any work-window view, result diagram or section detail → printer, report, or PDF.
- Graphic Printout dialog options:
  - Custom name.
  - Target report and chapter (`Automatically` or chosen folder); movable later.
  - Window to print: current only / more (multi-window) ; Multi print check box.
  - Picture scaling: `As screen view`, `Window filling`, `To scale` (1:n, optional area), `Define area in graphics` (rubber-band window, two-point, current view; option "clip to rectangle").
  - Size: full page width (uses margin column), full page height or height ratio; rotation.
  - Options: 3D picture in PDF (interactive); interaction diagram + result table (concrete add-on).
  - Quality: medium max 2500×2500 px (default), high 5000×5000 px 32-bit, user-defined.
  - Colour: text & lines black vs greyscale (coloured results/symbols stay coloured).
  - Border settings (individual margins); stretch/compress factors per global direction.
  - Display factors per result type independent of screen.
  - Text size and symbol size scale factors (for plotting).
  - Frame: none/framed; title block (project/model data synced from base data or overridden; width, height, vertical offset).
  - Colour scale: outside (separate strip, size auto/absolute/relative) or inside (corner position), rotation, show percentages.
  - Legend of rendered-object colours.
  - Overview inset (size, position, highlighted printed area, optional loads/results in inset).
- Multi-window: arrangement `As on screen` / `Page filling` (one per page) / first window only / side by side / stacked. Only one model per sheet.
- Multi print: batch images for Model (current + 7 standard views), Imperfections (all/selected cases), Loads (all/selected LC/CO, with imperfections option), Results (selected LC/CO × result-type tree, with loads / imperfections options); shows number of pictures; General tab preview.
- Editing images: drag to reorder, copy (clipboard) / clone (insert below), Properties (name, title text, caption, layout), Edit (re-open stored view state in work window: area, selection, LC, result type — no reprint), Edit Multi-Print (revise set, list of images added/removed).

## Additions
- Image from file (name defaults to file name) or clipboard (asks title); Name / Title text / Comment(caption).
- Plain text chapter (name + text).
- Rich text / HTML chapter (WYSIWYG + source tab; pastes from Word/web; embedded images); can embed external ASCII/RTF/HTML results.
- Formula chapter: MathML or LaTeX in HTML, with examples.
- PDF chapter: file, all or selected pages, margins, options.
- New chapters append at end; reorder by drag and drop.

## Detail settings
- Page setup: paper format (from printer), user margins, set-to-printer-minimum per field / all, printer preferences.
- Header (Other Settings): multi-line main text (from customer data initially), logo path (JPG, PNG, GIF, BMP), show model/project name & descriptions. Saved as page-settings templates; 3 built-in read-only templates; new/copy/rename/delete.
- Layout: margin "information pictures" toggle; page and sheet start numbers, show totals; table of contents toggle.
- Cover page: include toggle, preview image toggle, Client / Created by / Project fields (override toggle).
- Report language independent of UI; user strings (LC names, comments) not translated.

## View
- Zoom in/out (menu, buttons, Ctrl+wheel), zoom-to-fit variants, page-scrolling mode (wheel = next/previous page), click-to-select chapters (toggle), multi-select in navigator with Ctrl.

## Templates
- Template = chapter selection + settings + graphics, valid for all add-ons. Built-in templates read-only. New, copy, delete, rename, "set as default for new reports". Transferable via GUI settings export.

## Implementation notes for Bar
- Tasks: P7-06 (report core, chapters, templates, formulas, PDF), P7-07 (graphic export, print pictures), P12-03 (multilingual templates), P7-03 (shared criteria filter), P10-02 (table export).
- Suggested design: report = ordered list of chapter nodes (generated-from-model, static text/HTML, image, PDF include, graphic with stored view state) stored in .bar; layout engine renders to PDF (e.g. Qt PDF writer) and to on-screen preview; regenerate generated chapters on model change.
- Gaps to add: multi print batch images; 3D PDF output; short (summary) report; page-settings/header templates.
- Open questions: content of short report per add-on; how stale graphics are handled after model edits; LaTeX rendering library choice (MathJax-free, e.g. MicroTeX).
