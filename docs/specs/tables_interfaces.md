# Tables & interfaces — functional spec (clean-room summary)

Source (RSTAB 9 online manual, summarised in our own words):
[Tables](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003446) ·
[Editing Table](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003448) ·
[Editing Cells](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004059) ·
[Adjusting View](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004060) ·
[Filtering Result Tables](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004061) ·
[Import or Export of Excel Table](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004062) ·
[Interfaces](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003858) ·
[Import](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003859) ·
[Export](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003860)

## Table editing (input tables)
- Spreadsheet-like behaviour; actions via table menu, toolbar and cell context menu.
- Commands with default shortcuts: Cut (Ctrl+X), Copy (Ctrl+C), Paste (Ctrl+V; multi-cell clipboard overwrites following rows/columns after a warning), Copy row to next row (Ctrl++), Clear row content (Ctrl+-), Insert empty row (Ctrl+I, shifts down), Delete row (Ctrl+R, shifts up), Open selector/list for cell (F7), Edit row in object dialog.
- Selection: drag over cells; header click = whole column; row number click = whole row.
- Bulk numeric operations on selected cells (empty or not): Delete content, Add (addend, may be negative), Multiply (factor), Divide (divisor) via an "Operation" dialog. Non-numeric cells are skipped.
- Table↔graphic sync: clicking a row selects the object; clicking a section/material row selects all objects using it (toggle in table toolbar, default on).

## View filters
- Filled rows only; marked (selected) rows only; objects selected in graphic only; coloured relation bars in result tables (red/blue magnitude bars).

## Result table manager
- Named table sets ("Default" = everything); current set also drives the printout report by default.
- Tree of tables with check boxes; per result type a "To display" tab:
  - Separate settings for plain values (LC/CO) and for min/max envelopes (RC, design situations — each location shows max and min with corresponding values).
  - Rows: member start/end (nodal), intermediate result points (x-locations), extremes per member; columns: which force/deformation components.
  - Highlighting: nodal values, per-component extremes and overall extremes in distinct colours.
- Criteria filter (optional): rows of (quantity, operator, value[s]) joined with `and`/`or`; e.g. show rows where |My| > 10 kNm and |Mz| > 5 kNm (operators include "outside range ±x").

## Excel / JSON table exchange
- Per current table: import from open Excel workbook, export to Excel (opens Excel; all content with headers) or to JSON file.
- Settings: table parameters (include header rows or not) and transfer parameters (communication with Excel).
- Importing whole workbook requires sheet order/structure matching the program tables.
- Partial import via clipboard paste.
- Export of several tables at once: File > Export > Tables with table selection and file format (XLSX, CSV, ...).
- Same export button also in some dialogs (material/section properties).

## File interfaces
- File > Import / File > Export lists formats (exact lists only in screenshots; from context: DXF, AutoCAD DWG via installed AutoCAD, IFC, tables; Revit/Tekla via separate plug-ins; API via web service).
- DXF import: settings dialog incl. DXF length unit; import creates a new model and opens it.
- Export settings dialogs for DWG/DXF and IFC; tables export with selectable tables and format.

## Implementation notes for Bar
- P3-08 (grid tables: edit, paste, filter, sort), P7-03 (result tables/filters), P10-02 (DXF, SAF, CSV/XLSX), P10-01 (IFC), P10-03 (Revit/Tekla), P7-06 (table sets feed the report).
- Implement Excel exchange by file (XLSX via a library) rather than COM automation; clipboard paste is the primary path.
- Gaps: bulk arithmetic on selected cells; result table manager with named table sets and criteria filters; JSON table export.
- Open questions: full import/export format list (check P0-06 UI discovery); whether formula cells survive copy/paste.
