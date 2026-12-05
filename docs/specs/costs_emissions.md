# Costs and CO2 emissions estimation — functional spec

Source (RSTAB 9 manual, summarised in own words):
- [Settings and Options › Costs / CO2 Emission Estimation](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003406)
- [Costs and Emissions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006162)
- [Costs](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006163)
- [Emissions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006164)

## Method
- Element-based estimate as used in building cost planning: members are units; each unit has unit rates per weight, per length or per surface; quantity × unit rate = partial cost; sum = total. CO2 identical with unit emissions.
- Rates defined in material properties (and optionally overridden/added in section properties); estimation enabled per material/section.
- Model-level settings (Base Data › Settings and Options): currency symbol; global adjustment factors for costs and for emissions (scale totals, e.g. price changes during project).
- No separate calculation run: values update automatically from geometry.

## Tables (category Costs / Emissions, only when enabled)
- By Material: rows per material and unit type — quantity (number of units, e.g. kg, m, m²), unit rate, partial cost/emission, ratio (% of total over all materials); a "Total" row per material; final "Total material" row.
- By Cross-Section: same per section for sections with estimation enabled; ratio relative to all sections; final total row.
- Emissions additionally "by thickness" (surface models — not relevant for a member-only program).

## Report
- Costs and Emissions are selectable chapters in the Report Manager; preview supports arranging and comments.

## Implementation notes for Bar
- Task: none yet — propose P7-xx "Cost & CO2 estimation" (material/section unit rates, model currency + factors, tables, report chapter). Depends on P4-05 (material data fields) and P7-06.
- Quantities: weight = A·L·ρ; length = L; surface = section perimeter·L (paint area). Confirm which surface definition RSTAB uses (open question).
- Open questions: whether rates per material can mix unit types simultaneously; how section-level rates combine with material rates (override or add); rounding/currency formatting.
