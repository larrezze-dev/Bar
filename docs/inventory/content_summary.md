# RSTAB 9.16 content: one-page summary (P0-05)

Full detail and method are in `docs/inventory/content.md`. Only names and counts were collected; data is
rebuilt from public sources (RE_POLICY).

## Headline numbers
| Item | Count |
|---|---|
| Standard-edition entries (Base Data enums, 8 domains) | **496** (148 combination, 86 load wizards, 63 seismic, 62 steel, 51 concrete, 49 timber, 36 aluminum, 1 craneway) |
| Standard groups (code families) | **136** |
| Eurocode NA bodies | **42 codes = 40 countries** (all EU/EEA + UK, CH?, Serbia, N. Macedonia, Montenegro, Bosnia, Albania, Belarus, Turkey, Malaysia, Singapore, Moldova) |
| Non-Eurocode families | US (ACI 318, AISC 360, ASCE 7/41, IBC, NDS, ADM), CA (NBC, CSA S16/A23.3/O86/S157), AU/NZ (AS/NZS 1170, AS 4100, AS 1720, NZS 3404), CN (GB 50009/50010/50011/50017/50005/50429/55001), IN (IS 456/800/875/1893), RU (SP 16/20/63/64), BR (NBR 6123/8800/7190/8681), CH (SIA 260-265), IT (NTC 2018), ZA (SANS), MX (NTC-CDMX, CFE), + ~25 national load/seismic codes (Chile, Colombia, Peru, Argentina, Korea, Japan, Saudi Arabia, Turkey, Israel ...) |
| 2nd-generation Eurocodes already present | EN 1992 (2023-11), EN 1993 (2022-07), EN 1995 (2025-11), EN 1999 (2023-03) |
| Load-zone maps | **94 countries, 296 maps** (snow 80 in 58 countries, wind 115 in 92, seismic 99 in 78, tornado 2 in US) |
| Rolled section series visible (plain-text subset) | **37 series, 1 920 sizes**, 8 regions (EU, UK, US, US-alu, AU, JP, CN, MX). Full library encrypted |
| Material grades | DB encrypted. Families per standard derived from the standards (§4); RSTAB coverage to confirm |
| Accelerograms | **2 490 records, 212 events, 1 172 stations**, 34 event countries (1933–2020) |
| Blocks | 1 184 files; **399 RSTAB blocks** (~30 categories; trusses 2D 135, mast segments 64 ...) |
| Component series | **51** (17 joist hangers, 24 DSTV standard joints, 3 tension rods, 2 ropes, anchors, screws, connectors) |
| Steel-joint templates | **484** (all steel; 27 component types; 177 column bases) |
| Vehicle load models | **62** (EN 1991-2: 57; AASHTO LRFD 10th: 5) |

## What it means for planning
1. **Standards breadth is huge.** Recommended order: EN (CEN base) + DE/AT/CZ/SK/PL/UK/FR/IT/ES/NL
   NAs → US (ASCE 7, AISC 360, ACI 318, NDS) → CA, AU/NZ → rest (P11-06). The data-driven NA layer
   (ψ, γ, α_cc, k-factors) must be designed in P5/P9 from the start: there are 4 652 standard parameters in RSTAB.
2. **No glass design in RSTAB.** Re-scope P9-08 to glass combination groups only.
3. **Six of the seven DBs are encrypted.** Section, material and joist family lists need a UI-based inventory (new P0-11).
   Policy forbids decryption.
4. **Load zones can be rebuilt** from NA texts (municipality tables) for EU, and from USGS/NRC/EFEHR
   open data elsewhere. This is a separate data task (new P5-14).
5. **Accelerograms:** rebuild from ESM / PEER / K-NET with a licence check (new P8-10).

## Proposed new tasks
- [ ] P0-11 Library-dialog inventory via UI observation (REA): section families/manufacturers/series counts, material families per standard, joist series → extend docs/inventory/content.md §3/§4/§7 {w=2}
- [ ] P5-14 Load-zone data pipeline: per-country snow/wind/seismic zone tables or maps digitised from NAs/open geodata (start DE, AT, CH, FR, IT, UK, CZ, US), geocoding lookup {w=3}
- [ ] P8-10 Accelerogram library from public strong-motion databases (ESM, PEER NGA-West2, K-NET/KiK-net, GeoNet) with licence check + downloader {w=2}
- [ ] P9-15 Product component library (tension rods, cables/ropes, joist hangers, timber screws/connectors) from ETAs / ICC-ES reports {w=2}
- [ ] P9-16 Second-generation Eurocodes (EN 1990/1992/1993/1995/1999 2nd gen) as separate standard modules {w=3}
