# RSTAB 9.16 content inventory (P0-05)

> Coverage checklist only. Built 2026-12-05 from `C:\Program Files\Dlubal\RSTAB 9.16` under
> `docs/RE_POLICY.md`: names and counts only, no data values copied. Every content group is rebuilt
> from the public primary source named here. Regenerate: see "Method" at the end.

## 0. Key findings

1. **Six of the seven `databases\*.db` files are encrypted** (no `SQLite format 3` header): section,
   material, standard, loadzone, joist, mesh. Only `accelerogram_database.db` is plain SQLite.
   We did **not** try to decrypt them, because that would get around a technical protection measure (RE_POLICY:
   "not analysed / no bypass"). Their table lists and row counts are unavailable (§1).
2. Because of that, the **standards list comes from the public API schema**
   (`tools\WebServiceGrpc\proto\dlubal\api\rstab\base_data.proto`, enums `*Standard` /
   `*StandardGroup`). These are the standard/NA editions you can pick in Base Data, which
   is the best source for standards planning. The schema lists **496 standard-edition entries (incl. 2 "None") in
   8 domains, 136 standard groups and 42 NA bodies (40 countries)** (§2).
3. **Load-zone maps** come from Dlubal's public Geo-Zone service, through the official client bundled with
   RSTAB (`dlubal.api.geo_zone_tool`, `get_load_zone_standards`, documented as public and
   tokenless). This is the online counterpart of the encrypted `loadzone_database.db` (§5).
4. **Sections:** the full list is in the encrypted DB. Two partial plain-text sources exist:
   `export_import\interface-services\common\cross_sections\data\typical_sections.json`
   (37 rolled I/U/T series, 1 920 sizes, 8 regions, generated from `section_database.sql`) and the
   Revit/Tekla conversion tables, which give name syntax and a few standards. The complete family list
   still has to be read from the library dialog (proposed task P0-11) (§3).
5. **Materials:** this is the same situation. No plain list exists, so §4 gives the grade sets that each supported standard
   defines, from the standards themselves. These must be confirmed against the RSTAB library dialog (P0-11).
6. RSTAB 9 has **no glass design** (no `GlassDesignStandard` enum; glass only appears as the
   combination groups `DIN 18008` and `ASCE 7 GLASS`). P9-08 should become "combinations only"
   or be dropped from the RSTAB scope.

## 1. Databases: schema-level summary

| File | Size | Format | Tables / rows |
|---|---:|---|---|
| section_database.db | 204 MB | encrypted (no SQLite header) | n/a. Old-to-new ID remap list `section_database_rf6converter_id_mapping.txt` (plain, IDs only) |
| material_database.db | 115 MB | encrypted | n/a. ID remap `material_database_rf6converter_id_mapping.txt` |
| standard_database.db | 31 MB | encrypted | n/a. `standard_id_mapping` (plain text): 4 652 `StandardParameter` names (e.g. `gamma_c`, `alpha_cc`, `f_yk`) + ~1 760 combo-box option IDs |
| loadzone_database.db | 239 MB | encrypted | n/a. `loadzone_id_mapping` (plain text): 17 563 `LoadZoneParameter` names (location, zone, roof type, zone A..O ...) |
| joist_database.db | 12.9 MB | encrypted | n/a (US steel joists: SJI K/LH/DLH series and joist girders are expected; confirm in UI) |
| mesh_database.db | 0.7 MB | encrypted | n/a (FE-mesh presets, mostly relevant to RFEM) |
| accelerogram_database.db | 1.14 GB | SQLite 3 (plain) | `Accelerogram` 2 490 · `Country` 207 · `TransducerPosition` 40 · `SoilDescription` 13 · `TypeOfBuilding` 6 |

Plain content folders:

| Folder | Files | Format |
|---|---:|---|
| blocks\standard | 1 184 blocks (414 `.rs9`, 737 `.rf6`, 33 `.rsc` scripted) + index xml/json/csv | zip models + `standard_blocks` XML index |
| ComponentSeries | 51 `.cs6` + 4 metadata JSON | zip (object.xml, parameters xlsx/json, python scripts, viz model) |
| JointsTemplates | 484 `.rf6` | zip RFEM 6.14 models with one steel/timber joint each |
| LoadModels | 62 `.lm6` + 5 metadata JSON | zip (LoadModel.json, ObjectData.json, preview.svg) |
| loadzone_id_mapping / standard_id_mapping | 1 file each | plain text: parameter-name ID maps (see above) |

## 2. Standards and national annexes (priority)

Source: the enums in `base_data.proto`, read for inventory only (no proto copied). Entry names are
`<code>_<NA body>_<NA edition yyyy-mm>`. "2ND" means the second-generation Eurocode (CEN prEN/EN 202x).
No glass design domain exists in RSTAB.

### 2.1 Overview by domain

| Domain | Editions | Groups | Eurocode part (NAs) | Non-EN families | Bar task | Public primary source |
|---|---:|---:|---|---|---|---|
| Actions / combinations | 148 | 38 | EN 1990 (28 NAs) + timber (26), base-timber (26), cranes (DE), geotechnics (DE, AT), road bridges (DE) variants | ACI 318, ASCE 7 (+wood, glass), IBC, NBC (+wood), AS/NZS 1170.0, BS 5950, CAN/CSA, CEN/TS 19100, CTE DB SE, DIN 18008, EN 15512, GB 50068/50009/50007/55001 (+GB 50011), IS 800, NBR 8681, NBR 7190-1, NTC (+timber), SANS 10160-1, SANS 10163-1, SIA 260 (+timber), SP 20.13330, TS 500, ÇYTHYE 2018, TSC | P5-01..P5-05, P11-06 | EN 1990 + each NA (national standards bodies); ASCE 7; IBC; NBC Canada; AS/NZS 1170.0; GB 50068 / GB 55001 ... |
| Snow / wind / imposed load wizards | 86 | 35 | EN 1991 (37 NAs, 42 editions) | ASCE 7-16/22, AS 1170, NZS 1170, NBC 2015/20/25, NBCN, GB 50009, IS 875, AIJ RLB, KBC, KDS 41, SBC 301, TS 498, TBC, SIA 261, NBR 6123, NCh 432, CIRSOC 102, CFE Viento, NSR-10, NTC, NTE E.020, CTE DB SE-AE, DBN V.1.2-2, ECP 201, MS 1553, SANS 10160, SI 414, BNBC, CPCACSV, CR 2012, AzDTN 2.1-1, NSCP, TCVN 2737 | P5-09, P5-10, P11-06 | EN 1991-1-3 / -1-4 + NAs; ASCE 7 Ch. 7/26-31; AS/NZS 1170.2/.3; NBC Part 4 ... |
| Seismic (response spectra) | 63 | 23 | EN 1998-1 (26 NAs, 29 editions) | ASCE 7 / IBC (2005..2022), ASCE 41-23, IBC 2000, AS 1170.4, NBC 2015/20/25, GB 50011, IS 1893-1, NCh 433, NCSE-02, NPR 9998, NSR-10, NTC 2018, NTC-CDMX Sismo 2023, E.030, P100-1, SANS 10160-4, SBC 301, SIA 261, TBEC 2018, DIN 4149, DTR BC 2.48, CIRSOC 103, CFE Sismo, AzDTN 2.3-1 | P8-04, P8-05, P8-07 | EN 1998-1 + NAs; ASCE 7 Ch. 11-12; national seismic codes |
| Steel design | 62 | 15 | EN 1993 (33 NAs, 40 editions; CEN 2015-06 and 2020-12) + EN 1993 2nd gen (2022-07) | AISC 360-10/16/22, CSA S16-14/19/24, AS 4100, NZS 3404, BS 5950, GB 50017, IS 800, NBR 8800 (2008, 2024), NTC 2018, NTC-DF 2023, SANS 10162, SIA 263, SP 16.13330 | P9-01..P9-03, P11-06 | EN 1993-1-1/-1-2/-1-3/-1-5/-1-8 + NAs; AISC 360 (free PDF from AISC); CSA S16 ... |
| Concrete design | 51 | 8 | EN 1992 (34 NAs, 39 editions) + EN 1992 2nd gen (2023-11) | ACI 318-14/19/25, CSA A23.3-19/24, GB 50010, IS 456, NTC 2018, SP 63.13330 | P9-04, P9-05, P11-06 | EN 1992-1-1 + NAs; ACI 318 |
| Timber design | 49 | 11 | EN 1995 (31 NAs, 34 editions) + EN 1995 2nd gen (2025-11) | NDS 2018/2024, CSA O86-14/19/24, AS 1720, GB 50005, NBR 7190, NTC 2018, SANS 10163, SIA 265 (2015, 2021), SP 64.13330 | P9-06, P11-06 | EN 1995-1-1 + NAs; NDS (AWC, free view) |
| Aluminum design | 36 | 5 | EN 1999 (31 NAs) + EN 1999 2nd gen (2023-03) | ADM 2020, CSA S157-17, GB 50429 | P9-07 | EN 1999-1-1 + NAs; Aluminum Design Manual |
| Craneway design | 1 | 1 | EN 1993-6 (CEN 2009-07 only) | — | P9-11 | EN 1993-6, EN 1991-3 |

**NA bodies (42 codes = 40 countries):** BAS Bosnia-Herzegovina, BDS Bulgaria, BS UK, CSN Czech Rep.,
CYS Cyprus, DIN Germany, DS/DK Denmark, ELOT Greece, EVS Estonia, HRN Croatia, ILNAS Luxembourg,
IST Iceland, I.S. Ireland, LST Lithuania, LVS Latvia, MEST Montenegro, MKC North Macedonia,
MS Malaysia, MSZ Hungary, NBN Belgium, NEN Netherlands, NF France, NP Portugal, NS Norway,
ÖNORM Austria, PN Poland, SFS Finland, SIST Slovenia, SM Moldova (confirmed via Geo-Zone "SM EN 1991-1-3" for MD), SN (Switzerland/SNV?),
SR Romania, SRPS Serbia, SS Sweden, SS Singapore (concrete), SSH Albania, STN Slovakia,
TKP Belarus, TS Turkey, UNE Spain, UNI Italy. (Codes marked "?" are inferred; confirm in the UI.)

**Planning hint:** the CEN base text plus DIN, ÖNORM, BS, NF, UNI, UNE, PN, CSN/STN, NEN, NBN, DS,
SS, NS and SFS covers every domain. The editions are the latest per country, and some countries have
two (e.g. DIN 2016-04 / 2020-11 for steel).

### 2.2 Full edition lists per domain (from the enums)

#### Actions & combinations (Combination Wizard)

_Source enum: `CombinationWizardStandard` (148 entries)._ 

- **EN 1990 BASE TIMBER** — CEN editions: 2010-04; **26 NAs** (26 NA editions): BDS 2015-02, BS 2009-06, CSN 2015-05, CYS 2010-06, DIN 2012-08, DS 2013-09, EVS 2010-04, ILNAS 2020-03, I_S 2010-03, LST 2012-01, LVS 2015-01, NBN 2015-07, NEN 2019-11, NF 2011-12, NP 2009-12, NS 2016-05, OENORM 2019-06, PN 2010-09, SFS 2010-09, SIST 2010-09, SR 2009-10, SS 2019-01, STN 2010-11, TKP 2011-11, UNE 2019-04, UNI 2010-10
- **EN 1990** — CEN editions: 2010-04; **28 NAs** (31 NA editions): BDS 2015-02, BS 2009-06, CSN 2015-05, CYS 2010-06, DIN 2012-08, DS 2013-05, ELOT 2009-01, EVS 2010-04, ILNAS 2020-03, I_S 2010-03, LST 2012-01, LVS 2015-01, MS 2010-05, NBN 2015-07, NEN 2007-09, NEN 2019-11, NF 2011-12, NP 2009-12, NS 2016-05, OENORM 2013-03, PN 2010-09, SFS 2010-09, SIST 2010-09, SR 2009-10, SS 2010-04, SS 2012-06, SS 2019-01, STN 2010-11, TKP 2011-11, UNE 2019-04, UNI 2010-10
- **EN 1990 CRANES** — CEN editions: 2010-04; **1 NAs** (1 NA editions): DIN 2012-08
- **EN 1990 GEOTECHNICS** — CEN editions: 2010-04; **2 NAs** (2 NA editions): DIN 2015-12, OENORM 2018-01
- **EN 1990 ROAD BRIDGES** — CEN editions: 2010-04; **1 NAs** (1 NA editions): DIN 2012-08
- **EN 1990 TIMBER** — CEN editions: 2010-04; **26 NAs** (30 NA editions): BDS 2015-02, BS 2009-06, CSN 2015-05, CYS 2010-06, DIN 2012-08, DS 2013-09, EVS 2010-04, ILNAS 2020-03, I_S 2010-03, LST 2012-01, LVS 2015-01, NBN 2015-07, NEN 2007-09, NEN 2019-11, NF 2015-01, NP 2009-12, NS 2016-05, OENORM 2009-07, OENORM 2019-06, PN 2010-09, SFS 2010-09, SIST 2010-09, SR 2009-10, SS 2010-04, SS 2019-01, STN 2010-11, TKP 2011-11, UNE 2010-07, UNE 2019-04, UNI 2010-10
- **Non-Eurocode / other (51)**: ACI 318 2008, ACI 318 2011, ACI 318 2014, ACI 318 2019 SEISMIC, ACI 318 2019, ACI 318 2025, ASCE 7 2002, ASCE 7 2005, ASCE 7 2010, ASCE 7 2016, ASCE 7 2022, ASCE 7 GLASS 2022, ASCE 7 WOOD 2002, ASCE 7 WOOD 2005, ASCE 7 WOOD 2010, ASCE 7 WOOD 2016, ASCE 7 WOOD 2022, AS NZS 1170 0 2002, AS NZS 1170 0 TIMBER 2010, BS 5950 2000 01, CAN CSA 2000, CEN TS 19100 2021 01, COMBINATION WIZARD NONE, CTE DB SE CTE DB SE 2009 04, CYTHYE 2018, DIN 18008 2020 05, EN 15512 CEN 2009 03, GB 50007 GB 50011 2016, GB 50009 GB 50011 2016, GB 50068 GB 50011 2018, GB 55001 GB 55002 2021, IBC 2015, IBC 2018, IBC 2021, IS 800 IS 800 2007 12, NBC 2005, NBC 2015, NBC 2020, NBC 2025 NBC 2025, NBC WOOD 2015, NBC WOOD 2020, NBR 7190 1 TIMBER 2022, NBR 8681 NBR 8681 2003 03, NTC NTC 2018 01, NTC TIMBER 2018 01, SANS 10160 1 2010 05, SANS 10163 1 TIMBER 2003, SIA 260 SIA 260 2013 08, SIA 260 TIMBER SIA 260 2013 08, SP 20 13330 2016, TS 500 2002

#### Load wizards (snow / wind / imposed: EN 1991 & national codes)

_Source enum: `LoadWizardStandard` (86 entries)._ 

- **EN 1991** — CEN editions: 2015-09; **37 NAs** (42 NA editions): BAS 2018-06, BDS 2015-10, BS 2018-10, CSN 2017-01, CYS 2010-10, DIN 2019-04, DS 2015-10, ELOT 2010-11, EVS 2016-07, HRN 2016-05, ILNAS 2020-03, IST 2016-02, I_S 2005-01, LST 2015-11, LVS 2019-01, MEST 2017-04, MKC 2020-01, MSZ 2016-09, NBN 2015-10, NEN 2020-08, NEN 2023-03, NF 2019-04, NP 2016-05, NS 2018-05, OENORM 2019-07, OENORM 2022-05, OENORM 2023-04, PN 2015-10, SFS 2016-12, SIST 2015-11, SM 2018-11, SRPS 2017-09, SR 2017-02, SSH 2021-02, SS 2009-06, SS 2019-06, SS 2024-11, STN 2016-01, TKP 2015-07, TS 2018-02, UNE 2018-06, UNI 2015-12
- **Non-Eurocode / other (43)**: AIJ RLB 2015, ASCE 7 2016, ASCE 7 2022, AS 1170 2011, AS 1170 2021, AZDTN 2 1 1 2015, BNBC 2015, CFE VIENTO 2008, CFE VIENTO 2020, CIRSOC 2005, CIRSOC 2025, CPCACSV 1990, CR 2012, CTE DB SE AE 2009, DBN V 1 2 2 2006, ECP 201 2012, GB 50009 2012, IS 875 2020, IS 875 2021, KBC 2016, KDS 41 2022, LOAD WIZARD NONE, MS 1553 2002, NBCN 2006, NBC 2015, NBC 2020, NBC 2025, NBR 6123 2013, NCH 432 2010, NSCP 2015, NSR 10 2010, NTC 2018, NTE E 020 2020, NZS 1170 2011, NZS 1170 2021, SANS 10160 2019, SBC 301 2007, SBC 301 2018, SIA 261 2020 08, SI 414 2022, TBC 2015, TCVN 2737 1995, TS 498 2020

#### Seismic / dynamic (response spectra)

_Source enum: `DynamicAnalysisStandard` (63 entries)._ 

- **EN 1998 1** — CEN editions: 2013-05; **26 NAs** (29 NA editions): BAS 2018-08, BDS 2012-03, BS 2008-08, CSN 2016-09, CYS 2009-03, DIN 2011-01, DIN 2021-07, DIN 2023-11, ELOT 2015-04, HRN 2011-06, ILNAS 2011-09, LST 2010-12, LVS 2015-01, MSZ 2013-07, MS 2017-01, NBN 2011-10, NF 2013-12, NP 2010-03, NS 2014-05, NS 2021-06, OENORM 2017-07, SIST 2022-05, SN 2019-12, SRPS 2018-12, SR 2008-11, SS 2013-02, STN 2009-04, UNE 2020-01, UNI 2013-03
- **Non-Eurocode / other (33)**: ASCE 41 2023, ASCE 7 2005 IBC 2009, ASCE 7 2010 IBC 2012 15, ASCE 7 2016 IBC 2018 21, ASCE 7 2022 IBC 2024, AS 1170 4 2018 02, AZDTN 2 3 1 A1 2011, CFE SISMO 2015 07, CIRSOC 103 2013 07, DIN 4149 2005 04, DTR BC 2 48 2003, E 030 2020, GB 50011 2010 12, GB 50011 2016, IBC 2000, IS 1893 1 2016 12, NBC 2015, NBC 2020, NBC 2025, NCH 433 2009, NCH 433 2026, NCSE 02 2009, NPR 9998 2018 11, NPR 9998 2020 12, NSR 10 2010 10, NTC 2018 01, NTC CDMX SISMO 2023, P 100 1 2013 08, SANS 10160 4 2017 02, SBC 301 2018, SIA 261 2014 07, SIA 261 2020 08, TBEC 2018

#### Steel design

_Source enum: `SteelDesignStandard` (62 entries)._ 

- **EN 1993 2ND** — CEN editions: 2022-07; **0 NAs** (0 NA editions): 
- **EN 1993** — CEN editions: 2015-06, 2020-12; **33 NAs** (40 NA editions): BDS 2015-10, BS 2016-07, CSN 2016-06, CSN 2020-05, CYS 2015-07, DIN 2016-04, DIN 2020-11, DS 2015-07, ELOT 2017-01, EVS 2015-08, HRN 2016-03, ILNAS 2015-06, IST 2015-11, I_S 2016-03, LST 2017-01, LVS 2015-10, MSZ 2015-11, MS 2010-01, NBN 2015-07, NBN 2019-08, NEN 2007-12, NEN 2016-12, NF 2016-02, NP 2009-03, NS 2015-09, OENORM 2015-12, OENORM 2021-02, PN 2015-08, SFS 2015-08, SIST 2016-09, SN 2016-07, SRPS 2021-02, SR 2016-04, SS 2015-06, SS 2019-05, SS 2021-01, STN 2015-10, TKP 2015-04, UNE 2016-02, UNI 2015-08
- **Non-Eurocode / other (19)**: AISC 360 2010, AISC 360 2016, AISC 360 2022, AS 4100 2016 06, AS 4100 2020 08, BS 5950 2001 05, CSA S16 2014, CSA S16 2019, CSA S16 2024, GB 50017 2017 12, IS 800 2007 12, NBR 8800 2008 08, NBR 8800 2024 10, NTC 2018 01, NTC DF 2023, NZS 3404 2007 10, SANS 10162 2011 05, SIA 263 2013 01, SP 16 13330 2017 02

#### Concrete design

_Source enum: `ConcreteDesignStandard` (51 entries)._ 

- **EN 1992 2ND** — CEN editions: 2023-11; **0 NAs** (0 NA editions): 
- **EN 1992** — CEN editions: 2014-11, 2018-09; **34 NAs** (39 NA editions): BDS 2019-03, BS 2014-12, CSN 2016-05, CYS 2004-03, DIN 2015-12, DK 2017-06, DK 2021-05, ELOT 2014-11, EVS 2021, HRN 2015-10, ILNAS 2020, IST 2014, I_S 2020, LST 2019-06, LVS 2016-07, LVS 2020-09, MKC 2020, MSZ 2016-01, MS 2010-01, NBN 2015-02, NEN 2020-02, NEN 2025-05, NF 2016-03, NP 2019-09, NS 2010-11, OENORM 2018-01, PN 2010-09, PN 2018-11, SFS 2015-01, SIST 2015-03, SN 2014-05, SR 2015-11, SS_SINGAPORE 2008-06, SS_SWEDEN 2014-12, SS_SWEDEN 2019-01, STN 2015-12, TKP 2009-12, UNE 2015-09, UNI 2007-07
- **Non-Eurocode / other (9)**: ACI 318 2014, ACI 318 2019, ACI 318 2025, CSA A23 3 2019, CSA A23 3 2024, GB 50010 2010, IS 456 2000 07, NTC 2018 01, SP 63 13330 2018 12

#### Timber design

_Source enum: `TimberDesignStandard` (49 entries)._ 

- **EN 1995 2ND** — CEN editions: 2025-11; **0 NAs** (0 NA editions): 
- **EN 1995** — CEN editions: 2014-05; **31 NAs** (34 NA editions): BDS 2017-06, BS 2019-09, CSN 2015-05, CYS 2019-06, DIN 2014-07, DS 2019-09, ELOT 2010-01, EVS 2015-11, HRN 2015-03, ILNAS 2020-03, IST 2014-09, I_S 2010-03, I_S 2014-05, LST 2014-06, LVS 2014-12, MSZ 2015-06, NBN 2014-06, NEN 2014-06, NF 2020-04, NP 2014-09, NS 2014-08, OENORM 2015-06, OENORM 2019-06, PN 2014-07, SFS 2016-12, SIST 2018-01, SN 2015-03, SR 2014-12, SS 2014-05, SS 2018-02, STN 2019-12, TKP 2019-09, UNE 2016-04, UNI 2016-11
- **Non-Eurocode / other (13)**: AS 1720 2010 06, CSA O86 2014, CSA O86 2019, CSA O86 2024, GB 50005 2017 11, NBR 7190 2022 06, NDS 2018, NDS 2024, NTC 2018 01, SANS 10163 2003 12, SIA 265 2015 08, SIA 265 2021 05, SP 64 13330 2017 02

#### Aluminum design

_Source enum: `AluminumDesignStandard` (36 entries)._ 

- **EN 1999 2ND** — CEN editions: 2023-03; **0 NAs** (0 NA editions): 
- **EN 1999** — CEN editions: 2013-12; **31 NAs** (31 NA editions): BDS 2014-05, BS 2014-03, CSN 2015-09, CYS 2019-08, DIN 2021-03, DS 2019-09, ELOT 2013-12, EVS 2014-01, HRN 2015-02, ILNAS 2013-12, IST 2014-03, I_S 2015-01, LST 2014-03, LVS 2015-01, MSZ 2014-04, NBN 2014-01, NEN 2014-01, NF 2016-07, NP 2014-11, NS 2014-04, OENORM 2017-11, PN 2014-05, SFS 2018-01, SIST 2014-05, SN 2015-01, SR 2015-01, SS 2013-12, STN 2014-05, TKP 2010-01, UNE 2014-01, UNI 2014-02
- **Non-Eurocode / other (3)**: ADM 2020, CSA S157 2017, GB 50429 2007 10

#### Craneway design

_Source enum: `CranewayDesignStandard` (1 entries)._ 

- **EN 1993** — CEN editions: 2009-07; **0 NAs** (0 NA editions): 

`CombinationWizardStandardGroup` (38): ACI 318, ASCE 7 GLASS, ASCE 7, ASCE 7 WOOD, AS NZS 1170 0, AS NZS 1170 0 TIMBER, BS 5950, CAN CSA, CEN TS 19100, CTE DB SE, DIN 18008, EN 15512, EN 1990 BASE   TIMBER, EN 1990 CRANES, EN 1990 GEOTECHNICS, EN 1990 ROAD BRIDGES, EN 1990, EN 1990 TIMBER, GB 50007 GB 50011, GB 50009 GB 50011, GB 50068 GB 50011, GB 55001 GB 55002, IBC, IS 800, NBC, NBC WOOD, NBR 7190 1 TIMBER, NBR 8681, NONE, NTC, NTC TIMBER, SANS 10160 1, SANS 10163 1 TIMBER, SIA 260, SIA 260 TIMBER, SP 20 13330, TSC, TSC STEEL

`LoadWizardStandardGroup` (35): AIJ RLB, ASCE 7, AS 1170, AZDTN 2 1 1, BNBC, CFE VIENTO, CIRSOC, CPCACSV, CR, CTE DB SE AE, DBN V 1 2 2, ECP 201, EN 1991, GB 50009, IS 875, KBC, KDS 41, MS 1553, NBCN, NBC, NBR 6123, NCH 432, NONE, NSCP, NSR 10, NTC, NTE E 020, NZS 1170, SANS 10160, SBC 301, SIA 261, SI 414, TBC, TCVN 2737, TS 498

`DynamicAnalysisStandardGroup` (23): ASCE 7 IBC, ASCE SEI 41, AS 1170 4, AZDTN 2 3 1, CFE SISMO, CIRSOC 103, DIN 4149, DTR BC 2 48, EN 1998, GB 50011, IS 1893, NBC, NCH 433, NCSE 02, NPR 9998, NSR 10, NTC, NTE E 030, P 100 1, SANS 10160 4, SBC 301, SIA 261, TBEC

`SteelDesignStandardGroup` (15): AISC 360, AS 4100, BS 5950, CSA S16, EN 1993 2ND GENERATION, EN 1993, GB 50017, IS 800, NBR 8800, NTC DF, NTC, NZS 3404, SANS 10162, SIA 263, SP 16 13330

`ConcreteDesignStandardGroup` (8): ACI 318, CSA A23 3, EN 1992 2ND GENERATION, EN 1992, GB 50010, IS 456, NTC, SP 63 13330

`TimberDesignStandardGroup` (11): AS 1720, CSA O86, EN 1995 2ND GENERATION, EN 1995, GB 50005, NBR 7190, NDS, NTC, SANS 10163, SIA 265, SP 64 13330

`AluminumDesignStandardGroup` (5): ADM, CSA S157, EN 1999 2ND GENERATION, EN 1999, GB 50429

`CranewayDesignStandardGroup` (1): EN 1993

**Distinct NA bodies across all domains: 42** — BAS=Bosnia-Herzegovina, BDS=Bulgaria, BS=United Kingdom, CSN=Czech Republic, CYS=Cyprus, DIN=Germany, DK=Denmark, DS=Denmark, ELOT=Greece, EVS=Estonia, HRN=Croatia, ILNAS=Luxembourg, IST=Iceland, I_S=Ireland, LST=Lithuania, LVS=Latvia, MEST=Montenegro, MKC=North Macedonia, MS=Malaysia, MSZ=Hungary, NBN=Belgium, NEN=Netherlands, NF=France, NP=Portugal, NS=Norway, OENORM=Austria, PN=Poland, SFS=Finland, SIST=Slovenia, SM=Moldova, SN=Switzerland/SNV (?), SR=Romania, SRPS=Serbia, SS=Sweden, SSH=Albania, SS_SINGAPORE=Singapore, SS_SWEDEN=Sweden, STN=Slovakia, TKP=Belarus, TS=Turkey, UNE=Spain, UNI=Italy
## 3. Sections

`section_database.db` is encrypted, so the complete list of families and manufacturers can't be read
from disk. What is visible:

### 3.1 Library structure (online manual, RSTAB 9 ch. "Cross-Section Library")
Categories: **Standardized** (rolled/welded/cold-formed steel, timber, aluminum ... sorted by
standard, manufacturer, region, manufacturing type), **Built-up** (combinations of standardized steel or
timber sections), **Parametric thin-walled**, **Parametric massive** (solid, concrete), **Composite**,
**Member** (parametric metal member sections and rebars), **RSECTION** import, **Favorites**. There is a filter
for withdrawn standards. The blocks index also names section block categories: Welded Sections, Thin-Walled
(Aluminum Extruded, Others), Massive (Concrete T, Concrete Box), Built-up (Crane Runways), Steel-Concrete Composite.

### 3.2 Rolled series confirmed in `typical_sections.json` (names + size counts only)

Generated by Dlubal from `section_database.sql` (2026-10-14). It holds only I/H, U and T families. Total 37 series,
1 920 sizes.

| Region | Series (sizes) | Standards cited | Public rebuild source |
|---|---|---|---|
| EU | IPE (23), HEA (24), HEB (24), HEM (24), IPN (21), UPN (18), UPE (14), T (21) | EN 10365:2017, DIN 1025-2/-3/-4/-5, Euronorm 19-57/53-62/89, EN 10055 (T) | EN 10365; ArcelorMittal "Sections & Merchant Bars" catalogue (free PDF) |
| UK | UB (149), UC (48), PFC (18) | BS EN 10365, BS 4-1:2005/1993 | SCI/Tata Steel "Blue Book" (free online), BS 4-1 |
| US | W (291), C (32), MC (40) | AISC 16/15 (Manual eds.), ASTM A6 | **AISC Shapes Database v16.0** (free xlsx) |
| US alu | ADM I (32), W (26), WF (18), S (23), C (36), CS (57) | ADM 2015/2020 | Aluminum Design Manual Part V (Aluminum Association) |
| AU | UB (53), UC (25), PFC (16) | AS/NZS 3679.1(-300) | InfraBuild / Liberty OneSteel hot-rolled catalogue (free) |
| JP | H (220), I (20), U (31) | JIS G 3192, JIS A 5526 | JIS G 3192 tables; Nippon Steel / JFE catalogues |
| CN | H (27), HM (15), HN (59), HW (29), W (69), IP (82), I (45), U (41) | GB/T 11263-1998/2005/2010/2017, GB/T 706-1988/2008/2016, GB/T 707, GB/T 50018-2025 | GB/T 11263, GB/T 706 tables |
| MX | IR (183), IE (35), CE (31) | IMCA | IMCA Manual de Construcción en Acero |

### 3.3 Other families/standards seen by name (conversion tables, example models, mapping)
HEAA / IPE A / IPE O / IPEv (DSTV joint series), L (EN 10056-1), LE, T (EN 10055 / ČSN, Ferona),
RHS/SHS (EN 10210-2, EN 10219-2; e.g. "Condesa" manufacturer), ROUND/FL bars, CHS, Z/C cold-formed,
CISC 9 (Canadian W), GOST 8239/8240/8509/8510/26020/19425/30245, CFU (GOST 8278 cold-formed),
ArcelorMittal (2018). Parametric name keys: `I`, `T`, `RHS`, `R_M1`, `CIRCLE_M1`, `SQR_M1`, `OVAL_M1`,
`HALFOVAL_M1`, `TTF_B` ... (name syntax for import mapping, see P10-02).

### 3.4 Rebuild plan / gaps (P4-03, P4-04)
- **Must have (EU + US):** EN 10365 (IPE, IPE A/O, HE AA/A/B/M, HL/HD/HP/W from ArcelorMittal, IPN, UPN,
  UPE), EN 10056-1 angles, EN 10055 T, EN 10210-2 / EN 10219-2 hollow (CHS/RHS/SHS hot and cold), AISC v16
  (W, M, S, HP, C, MC, L, 2L, WT/MT/ST, HSS, PIPE).
- **Next:** UK Blue Book (UB/UC/UBP/PFC/angles/hollow), AU, CA (CISC), IN (IS 808), CN (GB/T 11263/706/6728),
  JP (JIS), MX (IMCA), RU (GOST/STO ASChM 20-93), BR (Gerdau), cold-formed manufacturer series, timber
  standard sizes (EN 336, EN 14080 glulam, NDS/ALSC lumber sizes), aluminum (ADM, EN 755-9 shapes).
- **Manufacturer lists, cold-formed series and per-family counts:** now read from the library dialog, see §3.5
  (UI observation P0-12). Timber/aluminium standardized series are still open (gap).

### 3.5 RSTAB section library as seen in the UI (UI observation P0-12, 2026-12-05)

Names and counts only; no dimension values were recorded.

**Entry dialog "Select section from library"** (book button next to the section name). Its groups and the
number of shape buttons in each:
- Standardized: 20. Rolled steel families, timber rectangle and timber built-up.
- Built-up: 17.
- Composite: 4.
- Parametric thin-walled: 60.
- Bars: 11.
- Parametric solid I: 45.
- Parametric solid II: 25.
- "My sections" (favourites, disabled when empty).
- From RSECTION.
- Stiffness matrix (disabled in RSTAB).

That is 182 shape types in total. A parametric or built-up choice does not open a separate dialog. It switches
the section dialog to a tab (*Parametric – thin-walled*, *Parametric – solid I*, *Built-up – steel*) with:
- a shape palette;
- a parameter tree (groups *Geometry*, *Welds*, *Shear*);
- a sketch with symbols;
- a live drawing.

The section dialog also has these tabs:
- Main data, with options shear-stiffness off, warping off, rotation, hybrid, thin-walled model, US notation,
  cost estimate, CO₂ estimate, optimisation, stress smoothing, design wall-thickness reduction;
- Section values, Points, Lines, Parts, Elements, Stress points, FE mesh;
- Sub-panels EN 1993 and Sub-panels EN 1999.

**Standardized steel ("Select section – Standardized – Steel")** has four parts:
- left: 18 category toggles, single-select;
- filters: Region, Manufacturer, Standard, Manufacturing type, Shape, Section origin, Size range (from/to), Section note;
- series grid with columns *Series · Standard · Manufacturer · Region · Shape · Manufacturing type*;
- section list (sizes) with a note marker, a drawing and a material combo, plus a search box and a favourites set
  ("My sections | Main data").

Values seen: 63 manufacturer values (incl. "--"), 234 standard values, 21 regions.

| # | Category | Series | Sizes | Shapes (series) |
|---|---|---|---|---|
| 0 | I / H | 222 | 10 997 | parallel-flange I 166, tapered-flange I 43, welded I 10, mono-symmetric I 3 |
| 1 | U / C | 200 | 5 586 | hot-rolled 94: parallel- and tapered-flange U, special C. Cold-formed 104: C, U, Σ (sigma), Ω (omega), CL/lipped, double/open variants. Welded 2 |
| 2 | T | 80 | 4 922 | parallel-flange 54, tapered-flange 14, tapered flange + web 11, welded 1 |
| 3 | L angles | 114 | (1 786 in the first 40 series) | hot-rolled equal 47 / unequal 44, cold-formed equal / unequal / lipped 22, welded 1 |
| 4 | Double angles | 39 | n/c | 2L equal, 2L unequal with long legs back to back, 2L unequal with short legs back to back |
| 5 | 60° angles | 1 | n/c | EN 10060 |
| 6 | RHS / SHS | 112 | n/c | hot-finished 16, cold-formed 92, sharp-cornered / special 4 |
| 7 | CHS / pipes | 116 | n/c | hot-finished 23, cold-formed 73, DN pipe 14, NPS pipe 6 |
| 8 | Elliptical | 9 | n/c | EHS 7, semi-elliptical 2 |
| 9 | Z | 35 | n/c | cold-formed Z / lipped Z 30, hot-rolled 5 |
| 10 | Rails | 24 | n/c | crane rails (+ worn) 20, railway rails (+ worn) 4 |
| 11 | Sheeting / decks | 43 | n/c | trapezoidal sheeting positive / negative 37, composite decks 3, non-composite decks 2, sinusoidal 1 |
| 12 | Bars / cables | 74 | n/c | cables 20, flats 14, round 15, square 10, hexagon / octagon 5, bulb flats 6, half-round 2, wide plates 2 |
| 13 | Rebar | 5 | n/c | EN 10080, DIN 488-2, ASTM A615 (imperial / metric), CSA G30.18 |
| 14 | Prestressing bars | 7 | n/c | EN 10138-4 Y1030H / Y1100H / Y1230H, ASTM A722 (plain / deformed) |
| 15 | Prestressing wire / strand | 34 | n/c | EN 10138-2/-3 grades, ASTM A416 / A421 / A910 |
| 16 | Virtual joists | 2 | 5 214 | see §7 |
| 17 | BRB | 1 | n/c | CoreBrace cross-shaped core |

The series total is 1 118. n/c means the sizes were not counted: the per-series sweep was stopped by the host
running low on memory after category 3.

**EN series seen, with size counts:**
- EN 10365:2017, ArcelorMittal (2018):
  - IPE 18, IPE A 18, IPE AA 9, IPE O 13, IPE V 5, IPE 750 5;
  - HE AA / A / B / M 24 each, HE C 12, HE 16;
  - HD 42, HL 35, HLZ 4, J 10, IPN 21;
  - UB 137, UBP 17, UC 46, UPE 14, UPN 18, PFC 16.
- BS EN 10365 (British Steel): UB 94, UC 36, UBP 17, PFC 16, ASB 10, ½UB 68, ½UC 22.
- DIN 1025-1..-5 / Euronorm 19-57, 53-62 generic series:
  - HEA 24, HEB 24, HEM 25, IPE 18, I 20, INP 23;
  - halved T sections: ½HEA / ½HEB / ½HEM 22, ½IPE 15, ½I 17;
  - DIN 1026-1/-2 U 24, UPE 14.
- EN 10055 T sections (NEN, Bouwen met Staal): HEAT / HEBT / HEMT 24 each, IPET 18.
- EN 10056-1 angles: generic DIN EN version 46 sizes, BS EN 39, ArcelorMittal 31.
- Hollow sections: EN 10210-2 and EN 10219-2, generic and manufacturer series (Tata Celsius / Hybox, British
  Steel, V&M MSH, Condesa, Voestalpine, Ferona, ALUKÖNIGSTAHL, SZS RRW / RRK, Continental Steel), plus
  EN 10305-5.
- Several national or manufacturer copies of the same EN tables also exist (Ferona, Özkan, SZS, Macsteel).

**AISC series** (Manual editions 13/14/15/16 and DG27):
- W 274 / 273 / 283 / 289 (DG27: 119);
- HP 11–22, M 16–18, S 28;
- C 31–32, MC 39–40.

**Parametric thin-walled shapes: 49 of 60 read.** Each entry below is the RSTAB name key, the number of
parameters in brackets, and then any symbols read from screen.

- **I and T shapes:**
  - `I` (6): h, b, t_w, t_f, r1, r2
  - `ITF` tapered flange (8): h, b, t_w, t_f, r1, r2, b1, s_f in %
  - `IS` mono-symmetric (8): h, b_t, b_b, t_w, t_f,t, t_f,b, r1,t, r1,b
  - `IU` unsymmetric (12): h, b_t,l, b_t,r, b_b,l, b_b,r, t_w, t_f,t, t_f,b, plus weld sizes
  - `T` (5): h, b, t_w, t_f, weld a
  - `TTF` (8)
  - `TTFTW` (12)
  - `TU` (7)
  - `PI(A)` and `PI(B)`
- **Channels, angles, Z and cold-formed:**
  - `U`
  - `UTF`
  - `UU`
  - `LE` equal angle
  - `LU` unequal angle
  - `LEL` lipped angle
  - `Z` and `ZL`
  - `C`
  - `CU`
  - `CL` (6): h, b, t, r_i, c, d
  - `OMEGA` (5): h, b, t, r_i, c
  - `OMEGASW` (6): h, t, r_i, c, c1, φ_CF
  - `SIGMA` (8): h, b, t, r_i, c, h_e, h_c, b_c
- **Hollow shapes:**
  - `SHS` (3): h, t, r_i
  - `RHS` (4): h, b, t, r_i
  - `RHSU` (6): h, b, t_w,l, t_w,r, t_f,t, t_f,b
  - `RIBHS`
  - `THS`
  - `PHS` polygon (3): n, D, t
  - `CHS` (2)
  - `EHS`
  - `ANSECTOR`
- **Welded and box girders:**
  - `IS2FW`, `I2SF`, `IS1FES`, `IT`, `IS2SS`, `IS2WT`
  - `UUESI`, `UUESOI`, `UUESO`
  - box girders `CAJÓN(A/B/C/AX/BX)`
  - `RHSPO` and `RHSPOI`

The name syntax is `KEY p1/p2/…/flag`, where the trailing letter H/C means hot-rolled or cold-formed.
Screens `c_pt_*.png` and `S_pt_*.png`.

**Parametric solid shapes: all 45 of "Solid I" read.**
- Rectangles and squares: `R_M1` (b, h), `RR_M1`, `RC_M1`, `SQ_M1`, `SQR_M1`.
- T and double-T: `TR_M1`, `T_M1`, `TC_M1`, `TTF_M1`, `TTW_M1`, `TTWC_M1`, `TU_M1`, `TUOF_M1`, `TU2OF_M1`,
  `DT_M1`, `DTC_M1`, `DTT_M1`.
- I shapes: `ID_M1`, `I_M1`, `IC_M1`, `ITF_M1`, `IU_M1`, `IUC_M1` (18 parameters).
- Round and oval: `CIRCLE_M1`, `HCIRCLE_M1`, `OVAL_M1`, `D_M1`, `HALFROUND_M1`, `HALFOVAL_M1`.
- Other profiles: `L_M1`, `Z_M1`, `U_M1`, `UC_M1`, `UT_M1`, `RRO_M1`, `RROC_M1`.
- Polygons, trapezoid and parabolic: `HEXAGON_M1`, `OCTAGON_M1`, `TRRA_M1`, `RPI_M1`, `RPO_M1`, `RPOI_M1`,
  `TPI_M1`, `TPO_M1`, `PAR_M1`.

The parameter count can be read from the default name, e.g. `IC_M1 1000/200/800/250/500/150/75/100/25/50` has
10 parameters. "Solid II" (25: concrete box, double-T, multi-web …), Bars (11) and Composite (4) were not opened.

**Built-up steel: 16 families.** Each family has a list of *combination types*. The partial sections are
picked from the library and the parameters are spacing values plus the shear-connection stiffness t*.
- `2I`: 2 I parallel (with or without interaction), I + ½I or 2×½I in a cross, 3 identical I, I + 2 I, I + I
  in a cross, I + 2×½I on the flanges.
- `2UO`: 2 U flanges out / in (with or without interaction), 2 U with a plate or a U between the webs,
  2 U in a cross.
- `IUD`: I + top U, flanges down / up.
- `I2L`: I + 1 or 2 angles, long or short legs.
- `2LHLO`: 2 equal angles, legs out / in or crossed (with or without interaction, rotated).
- `2LSHLO`: 2 unequal angles in the same variants.
- `I2F`: I + side plates, U + side plate.
- `ICI-MAX`: I + cut I at maximum / minimum depth, I + vertical, horizontal or 2 horizontal plates, I + welded T.
- `CIHF`: cut I + horizontal plate.
- `CIMD`: cut I sections with modified depth.
- `2RB`: 2 rounds, 2 squares, 2 hexagons, 2 flats (horizontal or vertical).
- `2CHS`: 2 CHS, 2 SHS, 2 RHS (vertical or horizontal, with or without interaction).
- `CRIF`: crane-runway I + welded flat, with or without 2 angles.
- `PBF`: plate + 1 or 2 bulb flats or angles.
- `TENDON-S`: tendon in a smooth or corrugated duct.
- `SWB`: sinusoidal-web beam.

Screen `64_builtup.png`.

Not read: standardized timber and aluminium section libraries, sizes for categories 3 (from series 41) to 17
(except joists), thin-walled shapes 50–60, Solid II, Bars, Composite. The raw series list (1 118 rows) stays in
the session scratch folder and is not committed, because it is Dlubal library content.
Bar: P4-03 (parametric families: use the name keys as the import/export mapping), P4-04 (EN / AISC series to
rebuild from public tables), P4-06 (browser filters), P4-08 (built-up / composite).

## 4. Materials

`material_database.db` is encrypted. The material families that each supported standard defines are listed
below (grade names are public, taken from the standards). RSTAB coverage was confirmed in the Material
Library dialog — see **§4.1 (UI observation P0-12)**. Names seen on disk (conversion tables): S235JR, S355-K, S235H, Grade S275, COR-TEN B,
C12/15..C90/105, C30/37 | EN 1992-1-1:2004/A1:2014, C40/50 | SIA 262:2013, Concrete C../.. | DIN 1045-1:2008-08,
B20/B35/B60 and A1000 | SP 63.13330.2018, C345 | GOST 27772-88, S255/S345 | SP 16.13330.2017.

| Family (Bar task P4-05) | Grades expected (public standard) | Primary source |
|---|---|---|
| Structural steel EN | S235, S275, S355, S420, S450, S460 (+ JR/J0/J2/K2, N/NL, M/ML, W weathering, H hollow) | EN 10025-2..-6, EN 10210-1, EN 10219-1, EN 1993-1-1 Tab. 3.1; EN 1993-1-12 (S500..S700) |
| Steel US / CA | ASTM A36, A572 Gr 42/50/55/60/65, A992, A913, A500 B/C, A1085, A53, A588, A242; CSA G40.21 260W..350W/AT | AISC 360 / Manual Tab. 2-3/2-4; CSA G40.21 |
| Steel others | AS/NZS 3678/3679 Gr 250/300/350; GB Q235/Q345/Q355/Q390/Q420/Q460; IS 2062 E250..E450; NBR 7007 MR250/AR350; SP 16.13330 C235..C440; BS 5950 S275/S355; JIS SS400/SM490/SN490; NTC (= EN) | respective national standards |
| Stainless steel | 1.4301, 1.4401, 1.4404, 1.4462, 1.4571 ... | EN 1993-1-4 Tab. 2.1, EN 10088 |
| Concrete EN | C12/15 .. C100/115 (2nd gen), LC lightweight | EN 1992-1-1 Tab. 3.1 / 11.3.1 |
| Concrete others | ACI f'c (psi/MPa generic), CSA, GB C15..C80, IS M15..M60, SP 63 B10..B100, NBR C20..C90, SIA C../.. | ACI 318, GB 50010, IS 456, SP 63.13330 ... |
| Reinforcing steel | B500A/B/C (EN 10080 / DIN 488), A615/A706 Gr 40/60/80, GB HRB400/500, IS Fe415/500, SP 63 A240..A600, CA-50/60 | standards above |
| Prestressing steel | Y1770/Y1860 strands/wires, A1000 bars (SP 63) | EN 10138 (draft), prEN, ASTM A416 |
| Timber EN | C14..C50, T8..T30, D18..D80 (EN 338); GL20h..GL32h/c (EN 14080); LVL, CLT (product ETAs) | EN 338, EN 14080, EN 14374 |
| Timber others | NDS species/grades (Supplement tables), CSA O86 grades, AS 1720 F-grades/MGP, GB TC/TB classes, NBR D20..D60/C20..C60, SIA 265 C24/GL24 etc. | NDS Supplement, CSA O86 ... |
| Aluminum | EN AW-6060/6061/6063/6082/6005A/7020/5083/5754 ... with tempers (T5/T6/O/H..) | EN 1999-1-1 Tab. 3.2a/b; ADM Part A Tab. A.3.3/A.3.4; CSA S157; GB 50429 |
| Glass / others | not needed for RSTAB (no glass design); user-defined isotropic linear-elastic | — |

The temperature-dependent properties for fire come from EN 1993-1-2 Tab. 3.1, EN 1992-1-2 and EN 1995-1-2.

### 4.1 RSTAB material library as seen in the UI (UI observation P0-12, 2026-12-05)

Observed in *New material › library* ("Select material from library") of RSTAB 9.16, names/counts only (no
property values recorded). Library layout: **filter panel** (Region · Material type · Material subtype · Standard ·
Special category I–IV, plus two unlabelled filter toggles whose meaning was not read) | **series grid**
(*Series · Standard · Region · Material type · Subtype*) | **material list** of the selected series with a search
box. The *New material* dialog itself (outside the library) lets the user type a name that is matched against the
library, or define a user material (type, model *isotropic linear elastic* default, values by hand); the
library toolbar has favourite / new / copy buttons (not exercised).

**Size:** 2 015 series. Series per material type (subtypes in brackets):

| Type | Series | Grades counted | Notes / subtypes |
|---|---|---|---|
| Timber | 932 | not enumerated (see gap) | AWC sawn lumber 339, AWC glulam 53, AWC poles/piles 22, CSA sawn 72, CSA glulam 11, CLT 37, AS softwood 54, AS hardwood 152, glulam 21, solid timber 81, LVL 5 + 18 (N. America), solid wood panels 3, plywood 41, MDF 4, hardboard 1, medium board 1, particle board 4, OSB 10, SA pine/poles 3 |
| Steel | 633 | 4 113 | carbon 385, low-alloy 5, stainless 243 series |
| Aluminium | 183 | 969 | EN 485-2 (449 grades), ADM 2020 (256), CSA S157 (124), EN 1999-1-1 (121), GB 50429 (19) |
| Prestressing steel | 61 | 278 | 2-/3-/7-wire strand, compact strand, wire, cold-drawn wire, bars, cables |
| Sheet/membrane ("Lámina") | 30 | – | |
| Reinforcing steel | 30 | 114 | |
| Concrete | 26 | 354 | normal, lightweight, IS ordinary/standard/high-strength, SP fine-aggregate |
| Soil | 22 | – | DIN 18196, EN 1997-1, GB 50007 |
| Glass | 20 | 29 | DIN 18008-1, CEN/TS 19100-1, EN 572-1, EN 1748-1-1, ASTM E1300 |
| Masonry | 20 | – | manufacturer series (brick works) |
| Other metals | 18 | 227 | copper/copper alloys EN 1652 (198), NiCr EN 10095, cables/tie rods (Pfeifer, Jakob, Fatzer, Teufelberger, Lexco, Conex) |
| Gas | 13 | – | |
| FRP | 11 | – | pultruded basalt/carbon/glass, generic FRP |
| Gypsum | 7 | – | Knauf, Rigips, Fermacell, EN 520 |
| Fibre-reinforced concrete | 4 | 56 | C../.. L1/L2 and LC L1/L2 (DIN EN 1992 NA, EN 1992-1-1) |
| BRB (buckling-restrained brace) | 2 | 2 | |
| Plastics | 2 | – | pipe plastics |
| Virtual joist | 1 | 1 | "Virtual Joist Girder (A992)", SJI 100-2020 |

Series per region: USA 788, EU 436, Australia 218, Canada 197, China 86, Russia 75, Germany 54, none ("--") 40,
India 21, Austria 20, Switzerland 19, Brazil 15, South Africa 13, Japan 11, Spain 6, Belgium 4, UK 3, Iceland 2,
Singapore 2, Mexico 2, Portugal 1, Sweden 1, Cyprus 1. The *Standard* filter lists 240 distinct values: product
standards (EN 10025-x, EN 10088-x, EN 10138-x, ASTM, GOST, GB/T, JIS, SANS …), design standards with material
tables (EN 1992/1993/1999, AISC 360-10/16/22, AISI S100-16, ACI 318-14/19/25, CSA, NDS-2018/2024, AS 1720, SP …),
national-annex variants (BS EN, DIN EN, NBN, CYS, SS-Singapore, ÍST, NP …), German approvals (Z-30.3-6 stainless,
Z-14.7 cables, Z-70.3 glass …), ETAs, and manufacturer names (timber products, cables, masonry). Material names
in a series often carry a suffix that says which properties are missing for that grade (e.g. "without R_p1.0,
A_transversal") — the library tolerates incomplete property sets per grade.

**EN grade lists seen (names only, all public in the cited standards):**
- *Structural steel*: EN 1993-1-1:2005 NA variants (BS/CYS/SS) – 53 grades (S235…S460 incl. N/NL, M/ML, W, Q/QL/QL1,
  H hollow per EN 10210-1/10219-1); EN 1993-1-1:2022 – S235…S700 + MC/NC (25); EN 1993-1-12 – S500…S700 Q/QL/QL1/MC (17);
  EN 10025-2 (S235JR…S500J0, 15 + E295/E335/E360 + S185), -3 (N/NL, 8), -4 (M/ML, 10), -5 (weathering W/WP, 19),
  -6 (Q/QL/QL1 S460…S960, 21); EN 10149-2/-3 (MC/NC); EN 10210-1 / EN 10219-1 hollow; EN 10346 coated sheet
  (DX, HX, HCT, HDT, S…GD); NBN EN 1993-1-1 ANB (54).
- *Stainless*: EN 10088-2/-3/-4/-5, EN 10028-7, EN 10216-5, EN 10217-7, EN 10222-5, EN 1993-1-4:2007 and :2025
  (12 series each), DIN EN 1993-1-4/NA; names by steel number family "1.40xx … 1.49xx" with product form (C/H/P,
  bars, strip).
- *Concrete*: EN 1992-1-1:2004/A1:2014 C12/15…C100/115 (15), LC12/13…LC80/88 (13); EN 1992-1-1:2023 C12/15…C100/115;
  BS EN / SS EN NA add C8/10, C28/35, C32/40 (17); DIN EN NA (15 + LC 13); SIA 262 (16).
- *Reinforcing steel*: EN 1992-1-1:2004 B550S/M(A/B), B500S/M(A/B/C), B420S, B450S (14); EN 1992-1-1:2023 B400…B700
  classes A/B/C (18); DIN NA (10); NP NA A400/A500 (5); SIA 262 (4); SAS670 (ETA / Z-1.1-267).
- *Prestressing*: EN 10138-2 wire Y1570C…Y1860C plain/indented; EN 10138-3 3- and 7-wire strand Y1700…Y2160;
  EN 10138-4 bars Y1030H…Y1230H plain/ribbed; EN 1992-1-1 / DIN NA St-grades (wire, strand, bar); DYWIDAG ETAs.
- *Aluminium*: EN 1999-1-1:2007 EN AW-xxxx with tempers (116 + L/T variants); EN 485-2:2016 EN AW-1050A … 7xxx
  by temper (82 series, 449 grades).
- *Timber EN* (series names; grades from the standards): EN 338 softwood C, hardwood D, tension T; EN 14080 GL c / GL h;
  EN 12369-1 OSB/2-4, particle board P4-P7, MDF, hard/medium board; EN 12369-2 plywood (EN 636 classes);
  EN 12369-3 solid wood panels; DIN Z-9.1-679 beech glulam; SIA 265; manufacturer CLT/LVL products.
- *Glass*: CEN/TS 19100-1 (float, drawn sheet, patterned, wired, heat-strengthened, toughened), DIN 18008-1
  (+ borosilicate, chemically strengthened, laminated), EN 572-1 soda-lime silicate.

**Gaps:** timber grade names per series were not enumerated (932 series; a first sweep went out of sync and was
discarded); soil, masonry, gas, gypsum, membranes not opened. Raw lists stay in the session scratch folder (not
committed: they are Dlubal's library content).
Bar: P4-05 (material library), P4-09 proposed (library browser UX).

## 5. Load zones: snow, wind, seismic (P5-09, P5-10, P8-04)

Source: Dlubal Geo-Zone public service, queried through the bundled official client
`dlubal.api.geo_zone_tool.GeoZoneTool().get_load_zone_standards(<ISO-2>)` for all 676 two-letter
codes (no token; only map names were stored). The encrypted `loadzone_database.db` is the offline
copy of the same maps. `loadzone_id_mapping` lists 17 563 parameter names.

**94 countries · 296 maps**: snow 80 maps in 58 countries ·
wind 115 in 92 · earthquake 99 in 78 ·
tornado 2 (US only). Distinct standards: wind 75, snow 35, seismic 71. "(old)" = superseded
edition still offered. Maps can have several layers, e.g. return periods 475/975/2475 yr, subsoil class,
terrain category.

**Rebuild sources:** the maps are published in each NA or national code (EN 1991-1-3 Annex C and NA
snow maps, EN 1991-1-4 NA v_b,0 maps, EN 1998-1 NA zonation). Vector data has to be digitised from the
published PDFs or taken from open national geodata where it exists: DIBt/DIN zone lists by municipality (DE),
ZAMG/GeoSphere (AT), Météo-France/Eurocode departmental tables (FR), INGV hazard (IT, CC BY), SIA 261
municipality list (CH). US: the ASCE 7 hazard data (ASCE Hazard Tool, licensed) or USGS seismic design web services
(public domain) and the ASCE 7-22 snow/wind GIS published by ATC/ASCE. Europe seismic: EFEHR ESHM20 (CC BY).
Canada: NBC Appendix C climatic/seismic tables (NRC, free). Where a zone is assigned per municipality, the lookup table can be rebuilt from the
NA text, which is easier than GIS. Proposed task P5-14.

| Country | Snow | Wind | Seismic |
|---|---|---|---|
| Albania (AL) | — | SSH EN 1991-1-4 | — |
| Algeria (DZ) | DTR-C 2.47 | DTR-C 2.47 | DTR-BC 2.48 |
| Argentina (AR) | CIRSOC 104 | CIRSOC 102:2005 (old); CIRSOC 102:2025 | INPRES-CIRSOC 103 |
| Australia (AU) | AS 1170-3 | AS 1170-2:2011 (old); AS 1170-2:2021 | AS 1170-4:2018 (old); AS 1170-4:2024 |
| Austria (AT) | ÖNORM B 1991-1-3:2022-05; ÖNORM B 1991-1-3:2018-12 (old) | ÖNORM B 1991-1-4:2019-07 (old); ÖNORM B 1991-1-4:2023-04 | ÖNORM B 1998-1 |
| Azerbaijan (AZ) | AzDTN 2.1-1 | AzDTN 2.1-1 | AzDTN 2.3-1 |
| Bangladesh (BD) | — | BNBC | BNBC |
| Belarus (BY) | ТКП EN 1991-1-3 | ТКП EN 1991-1-4 | — |
| Belgium (BE) | NBN EN 1991-1-3 | NBN EN 1991-1-4 | NBN EN 1998-1 |
| Bolivia (BO) | — | NB 1225003-1:2014 (old); NB 1225003-1:2022 | GBDS |
| Bosnia and Herzegovina (BA) | BAS EN 1991-1-3 | BAS EN 1991-1-4 | BAS EN 1998-1 |
| Brazil (BR) | — | ABNT NBR 6123 | ABNT NBR 15421:2006 (old); ABNT NBR 15421:2023 |
| Bulgaria (BG) | BDS EN 1991-1-3 | BDS EN 1991-1-4 | BDS EN 1998-1 |
| Canada (CA) | NBC 2015 (old); NBC 2025 (old); NBC 2020 (old) | NBC 2015 (old); NBC 2020 (old); NBC 2025 | NBC 2015 (old); NBC 2025; NBC 2020 (old) |
| Chile (CL) | NCh 431 | NCh 432 | NCh 433:2012 (old); NCh 433:2026 |
| Colombia (CO) | — | NSR-B | NSR-A |
| Costa Rica (CR) | — | CVCR | CSCR |
| Croatia (HR) | HRN EN 1991-1-3 | HRN EN 1991-1-4 | HRN EN 1998-1 |
| Cuba (CU) | — | NC 285 | NC 46 |
| Cyprus (CY) | CYS EN 1991-1-3 | CYS EN 1991-1-4 | CYS EN 1998-1 |
| Czech Republic (CZ) | ČSN EN 1991-1-3 | ČSN EN 1991-1-4 | ČSN EN 1998-1 |
| Denmark (DK) | DS/EN 1991-1-3 | DS/EN 1991-1-4 | DS/EN 1998-1 |
| Dominican Republic (DO) | — | MOPC B-9 | MOPC R-001 |
| Ecuador (EC) | — | — | CPE INEN 5-1 |
| Egypt (EG) | — | ECP-201 | ECP-201 |
| El Salvador (SV) | — | NTDV | NTDS |
| Estonia (EE) | EVS-EN 1991-1-3 | EVS-EN 1991-1-4 | — |
| Ethiopia (ET) | — | EBCS-1 | EBCS-8 (old); CES 160 |
| Fiji (FJ) | — | FNBC | FNBC |
| Finland (FI) | SFS EN 1991-1-3 | SFS EN 1991-1-4 | — |
| France (FR) | NF EN 1991-1-3 | NF EN 1991-1-4 | NF EN 1998-1 |
| Germany (DE) | DIN 1055-5 (old); DIN EN 1991-1-3 | DIN EN 1991-1-4; DIN 1055-4 (old) | DIN EN 1998-1:2021-07 (old); DIN EN 1998-1:2023-11; DIN 4149:2022-06 (old); DIN 4149:2005-04 (old) |
| Greece (GR) | ΕΛΟΤ EN 1991-1-3 | ΕΛΟΤ EN 1991-1-4 | ΕΛΟΤ EN 1998-1 |
| Guatemala (GT) | — | NSE 2 | NSE 2 |
| Honduras (HN) | — | CHOC | CHOC |
| Hungary (HU) | MSZ EN 1991-1-3 | MSZ EN 1991-1-4 | MSZ EN 1998-1 |
| Iceland (IS) | ÍST EN 1991-1-3 | ÍST EN 1991-1-4 | ÍST EN 1998-1 |
| India (IN) | IS 875-4:1987 (old); IS 875-4:2021 | IS 875-3 | IS 1893-1:2016 (old); IS 1893-1:2025 |
| Iran (IR) | IPS-E-CE-500 (1) | IPS-E-CE-500 (1) | IR 2800 |
| Iraq (IQ) | — | IQ.301 | IQ.303 |
| Ireland (IE) | I.S. EN 1991-1-3 | I.S. EN 1991-1-4 | — |
| Israel (IL) | — | SI 414:2008 (old); SI 414:2022 | SI 413 |
| Italy (IT) | UNI EN 1991-1-3; NTC (old) | UNI EN 1991-1-4; NTC (old) | UNI EN 1998-1; NTC (old) |
| Japan (JP) | AIJ RLB | AIJ RLB | AIJ RLB |
| Jordan (JO) | JNBC-L | JNBC-L | — |
| Latvia (LV) | LVS EN 1991-1-3 | LVS EN 1991-1-4 | LVS EN 1998-1 |
| Liechtenstein (LI) | LL BauV | — | LL BauV |
| Lithuania (LT) | LST EN 1991-1-3 | LST EN 1991-1-4 | — |
| Luxembourg (LU) | ILNAS-EN 1991-1-3 | ILNAS-EN 1991-1-4 | ILNAS-EN 1998-1 |
| Malaysia (MY) | — | MS 1553 | MS EN 1998-1 |
| Mexico (MX) | — | CFE Viento:2020; CFE Viento:2008 (old) | CFE Sismo |
| Moldova (MD) | SM EN 1991-1-3 | SM EN 1991-1-4 | — |
| Montenegro (ME) | MEST EN 1991-1-3 | MEST EN 1991-1-4 | MEST EN 1998‑1 |
| Morocco (MA) | — | CPCACSV | RPS (annex label "u/sek") |
| Myanmar (Burma) (MM) | — | MNBC Part 3 | MNBC Part 3 |
| Nepal (NP) | NBC 106 | NBC 104 | NBC 105:1994 (old); NBC 105:2020 |
| Netherlands (NL) | NEN-EN 1991-1-3 | NEN-EN 1991-1-4:2020-08 (old); NEN-EN 1991-1-4:2023-03 | NPR 9998 |
| New Zealand (NZ) | NZS 1170-3 | NZS 1170-2:2011 (old); NZS 1170-2:2021 | NZS 1170-5 |
| Nicaragua (NI) | — | RNC | RNC |
| Nigeria (NG) | — | NBCN | — |
| North Macedonia (MK) | МКС EN 1991-1-3 | МКС EN 1991-1-4 | МКС EN 1998-1 |
| Norway (NO) | NS-EN 1991-1-3 | NS-EN 1991-1-4 | NS-EN 1998-1 |
| Pakistan (PK) | BCP SP:2021 | BCP SP:2007 (old); BCP SP:2021 | BCP SP:2007 (old); BCP SP:2021 |
| Panama (PA) | — | REP | — |
| Paraguay (PY) | — | NP 196 | — |
| People's Republic of China (CN) | GB 50009 | GB 50009; HK CP Wind | GB 50011 |
| Peru (PE) | — | NTE E.020:2006 (old); NTE E.020:2020 | NTE E.030:2016 (old); NTE E.030:2020 |
| Philippines (PH) | — | NSCP | NSCP |
| Poland (PL) | PN-EN 1991-1-3 | PN-EN 1991-1-4 | — |
| Portugal (PT) | NP EN 1991-1-3 | NP EN 1991-1-4 | NP EN 1998-1 |
| Puerto Rico (PR) | — | PRBC | PRBC |
| Romania (RO) | SR EN 1991-1-3; CR 1-1-3 (old) | SR EN 1991-1-4; CR 1-1-4 (old) | SR EN 1998-1; P 100-1 (old) |
| Russia (RU) | СП 20.13330 | СП 20.13330 | СП 14.13330 |
| Saudi Arabia (SA) | — | SBC 301:2018; SBC 301:2007 (old) | SBC 301:2007 (old); SBC 301:2018 |
| Serbia (RS) | SRPS EN 1991-1-3 | SRPS EN 1991-1-4 | SRPS EN 1998-1 |
| Singapore (SG) | — | NA to SS EN 1991-1-4 | NA to SS EN 1998-1 |
| Slovakia (SK) | STN EN 1991-1-3 | STN EN 1991-1-4 | STN EN 1998-1 |
| Slovenia (SI) | SIST EN 1991-1-3 | SIST EN 1991-1-4 | SIST EN 1998-1:2022-05; SIST EN 1998-1:2009-01 (old) |
| South Africa (ZA) | — | SANS 10160-3 | SANS 10160-4 |
| South Korea (KR) | KDS 41; KBC (old) | KBC (old); KDS 41 | KBC (old); KDS 41 |
| Spain (ES) | CTE DB SE-AE; AN/UNE-EN 1991-1-3 (old) | CTE DB SE-AE; AN/UNE-EN 1991-1-4 (old) | NCSE-02 (old); UNE EN 1998-1 |
| Sweden (SE) | BFS 2019:1 EKS 11 (old); BFS 2024:6 | BFS 2019:1 EKS 11 (old); BFS 2024:6 | — |
| Switzerland (CH) | SIA 261 | SIA 261 | SIA 261 |
| Taiwan (TW) | — | Taiwan SBWRD | Taiwan SSDB (old); TBC 2022 |
| The Bahamas (BS) | — | BBC | — |
| Tunisia (TN) | NV65+N84 | NV65+N84 | — |
| Turkey (TR) | TS EN 1991-1-3; TS 498:97 (old); TS 498:2020 (old); TS 498:2021 (old) | TS 498:97 (old); TS 498:2020 (old); TS EN 1991-1-4 | TBEC |
| Ukraine (UA) | ДБН В.1.2-2 | ДБН В.1.2-2 | ДБН В.1.1-12 |
| United Kingdom (GB) | BS EN 1991-1-3 | BS EN 1991-1-4 | BS EN 1998-1 |
| United States (US) | ASCE 7-22 (global + Alaska), ASCE 7-16 (global + 6 state tables) | ASCE/SEI 7-16 (old); ASCE/SEI 7-22 | ASCE/SEI 7-16 (old); ASCE/SEI 7-22 · tornado: ASCE/SEI 7-16 (old); ASCE/SEI 7-22 |
| Uruguay (UY) | — | UNIT 50 | — |
| Uzbekistan (UZ) | КМК 2.01.07 | КМК 2.01.07 | КМК 2.01.03 |
| Venezuela (VE) | — | COVENIN 2003 | COVENIN 1756-1 |
| Vietnam (VN) | — | TCVN 2737 | TCVN 9386 |

## 6. Accelerograms (P8-05)

`accelerogram_database.db` is plain SQLite and was read via `?mode=ro`. Only counts and names were taken.
- **2 490 records**, **212 seismic events**, **1 172 stations**. Event dates run from 1933 to 2020-07.
  Each record has 3 components (X/Y/Z), sample rate and duration, and site metadata (soil class from 13 descriptions,
  building/free-field type from 6, transducer position from 40).
- Records per event country (top): Japan 834 (3 events: Tohoku 2011, its aftershock, Tokachi-oki 2003),
  Italy 554 (61 events: Friuli, Irpinia/Campano Lucano, Umbria-Marche, L'Aquila ...), USA 245 (25: Landers,
  Denali, Nisqually, Kiholo Bay ...), New Zealand 156, Greece 119, Turkey 105 (Düzce ...), India 47, Iran 46,
  France 45, Georgia 41, Montenegro 39, Armenia 39 (Spitak), Chile 37 (Valparaíso), Taiwan 24, Puerto Rico 23,
  Algeria 23 (El Asnam), El Salvador 16, Germany 15, Costa Rica 14, Canada 12, Austria 10, Romania 9,
  Switzerland 8, China 6, Spain, Liechtenstein, Uzbekistan, Peru, Indonesia, Croatia, UK, North Macedonia,
  Bulgaria, Bosnia (34 countries in total).
- The sources are not named in the DB. From the station codes (IBRH12, MYGH02 = NIED K-NET/KiK-net) and the event set,
  the records look like a compilation of **ESD/ESM (European Strong-Motion / Engineering Strong-Motion DB)**,
  **NIED K-NET/KiK-net**, **PEER NGA-West2**, **GeoNet NZ** and **CESMD/COSMOS**.
- **Rebuild:** download from the same public primary databases under their licences (ESM is CC BY 4.0;
  K-NET/KiK-net needs registration and has redistribution limits; PEER NGA-West2 has terms of use). The
  library should ship only redistributable records and a downloader for the rest (proposed P8-10).

## 7. Joists (P4-04)
`joist_database.db` is encrypted, 12.9 MB. **UI observation P0-12:** the section library category "Virtual joists" has
2 series, both standard **SJI-2010**, region USA:
- **VJ** (virtual joists), 1 236 sizes, named "VJ 20-1" … "VJ 120-18";
- **VJG** (virtual joist girders), 3 978 sizes, named "VJG 20-1" … "VJG 120-78".

The material library has a matching series "Virtual Joist Girder (A992)" (SJI 100-2020) and the member type list
includes *Joist*. So RSTAB models joists as equivalent "virtual" beam sections (depth-weight style designation), not
as trusses. **Source for Bar:** SJI Standard Specification (ANSI/SJI 100) and the SJI virtual joist tables (public
from SJI), plus manufacturer catalogues (Vulcraft, Canam, New Millennium). K/LH/DLH series names were not seen as
separate series.

## 8. Blocks, component series, joint templates, load models

### 8.1 Blocks (P11-01)
`blocks\standard`: 1 184 files, with 1 108 entries in `standard_blocks.xml`: **RSTAB_9 399**, RFEM_6 701,
RSECTION_1 8. 33 are scripted `.rsc` blocks (JavaScript parameterised). RSTAB block categories (count):
Trusses 2D 135 · Mast segments rectangular 34 / triangular 30 · Multi-bay frames 30 · Stairways (steel) 24 ·
Continuous beams 16 · Grillages cartesian 14 · Timber light-frame 13 · Bracing 12 · Curved truss systems 12 ·
Inverted bowstring beams 10 · Frames 3D 9 · Space truss systems 9 · Trusses 3D 7 · Beams others 7 ·
Bridges steel/alu 6 · Tapered frames 5 · Vaults 5 · Single-span beams 4 · Horizontal bracing 4 · Rafters 3 ·
Columns 2 · PV structures 2 · Cantilever, hall, billboard, shelter, sphere, lookout tower 1 each.
Name prefixes: FT (frame trusses), TSR/TST (tower segments), STS (stairs), BC, BG, PFB ...
The full category tree (≈ 60 groups) is in `standard_blocks.json`.
**Rebuild:** author our own parametric blocks (geometry generators) for the top categories. They are generic
geometry, so no external source is needed.

### 8.2 Component series (P9-09 joints / P2-08 special members / new task)
51 series grouped by function:
- **Joist hangers (17):** Simpson Strong-Tie BSNN, BSIL, BSNN-Z, BSS, DJH-Z, GBE, GBI, GSE-4, GSI-4, SBE,
  GLE 2.5, SBG, GERG, GERB (ETA-06/0270, ETA-07/0053), HUSTF, JB, LUS (ICC-ES ESR-2552/2553).
- **DSTV standard steel joints (24):** "Typisierte Anschlüsse im Stahlhochbau" (DSTV/Stahlbau Verlag, 2013),
  per DIN EN 1993-1-8: moment joints IH (S235/S355 × 8.8/10.9), PM; simple joints IS/IW/IG for
  IPE/IPEo/IPEv/HEA/HEB/HEM, PQ.
- **Tension rods (3):** Jacob HMR 750 (ETA-18/0104), Pfeifer UMIX (ETA-18/0878), Halfen Detan-S (ETA-05/0207).
- **Cables / ropes (2):** Fatzer OSS spiral strand, Fatzer FLC full-locked coil (ETA-15/0917).
- **Timber connectors / screws / reinforcement (3):** SHERPA aluminium connectors (ETA-12/0067), HECO-TOPIX-plus
  support reinforcement (ETA-19/0553), "Eurocode 5 screws connections" (EN 1995-1-1).
- **Tension anchors (1):** Würth Type V plus (ETA 14/0274). **Limits (1):** Member Limits.
- **Rebuild source:** the public ETAs (EOTA website, free PDFs), ICC-ES ESR reports (free), manufacturer
  catalogues, and the DSTV Ringbuch (commercial, so values must be recomputed with EN 1993-1-8; only the topology
  list is reusable).

### 8.3 Joint templates (P9-09)
484 templates (`JointsTemplates\0000NN.rf6`, zip RFEM 6.14 models, one joint each). The joints are
unnamed (`JointImpl.name` empty) and **all 484 are steel joints** (no timber). Component usage (number of templates
that use the component): Plate 484, Member 484, MemberCut 469, ElementaryWeld 459, BoltGroup 396, Bolt 289,
PlateCut 282, SectionRounding 202, **base-plate family (ConcreteBlock + AnchorBolt) 177**, BasePlate 167,
PlateEditor 173, AuxiliaryPlane 168, ConnectingPlate 151, Rib 84, Stiffener 71, WithSection 68, EndPlate 47,
MemberEditor 39, PlateToPlate 35, Haunch 25, SplicePlate 22, CapPlate 20, FinPlate 16, Cleat 16,
EndPlateToPlate 9, AuxiliarySolid 2. Typical topologies: column bases (pinned and fixed, with stiffeners), beam-to-column
end-plate moment joints (haunched or not), fin-plate and cleat shear joints, splices, cap plates, bracing gusset joints.
**Rebuild source:** EN 1993-1-8 component method + the SCI/BCSA "Green Books" (P358 simple joints,
P398 moment joints, free PDFs) + AISC Design Guides 1 (base plates), 4, 16, 24, 29 + the DSTV topology
list (§8.2). The component set above is the minimum component catalogue for P9-09.

### 8.4 Load models (P5-11)
62 vehicle load models in 2 standards, with Regions EU/USA and types Vertical/Fatigue, for roadway bridges:
- **EN 1991-2:2003 (57):** LM1 lanes 1/2/3/2+3/other, normal/simplified, with/without UDL (14); LM2 single
  axle (1); LM3 special vehicles 600/150 … 3600/240/240 (18); fatigue FLM1 (13), FLM2 lorry types 1–5 (5),
  FLM3 (1), FLM4 lorry types 1–5 (5).
- **AASHTO LRFD 10th ed. (2024) (5):** HL-93 design truck/tandem with standard lane or orthotropic deck (3),
  fatigue HL-93 design truck (2).
- **Source:** EN 1991-2 §4.3 / §4.6 and AASHTO LRFD §3.6.1 (axle loads and spacings are defined in the standards).

## 9. Content group → public source → Bar task

| Content group | RSTAB size (names/counts) | Public primary source for rebuild | Bar task |
|---|---|---|---|
| Combination rules (EN 1990 + 28 NAs, ASCE 7, IBC, NBC, ...) | 148 editions / 38 groups | EN 1990 Annex A1/A2 + NA tables of ψ/γ; ASCE 7 §2; NBC 4.1.3; AS/NZS 1170.0 §4 | P5-01..P5-05, P5-13, P11-06 |
| Snow/wind wizards (EN 1991 + 37 NAs, 34 national codes) | 86 editions / 35 groups | EN 1991-1-3/-1-4 + NAs; ASCE 7 Ch. 7, 26-31; national codes | P5-09, P5-10, P11-06 |
| Load-zone maps | 94 countries, 296 maps | NA maps / municipality tables; USGS, EFEHR ESHM20, NRC Canada | P5-09, P5-10, P8-04, P5-14 (new) |
| Seismic spectra (EN 1998-1 + 26 NAs, 33 national) | 63 editions / 23 groups | EN 1998-1 §3.2.2 + NAs; ASCE 7 Ch. 11; national codes | P8-04, P8-07 |
| Accelerograms | 2 490 records / 212 events | ESM (CC BY), PEER NGA-West2, K-NET/KiK-net, GeoNet, CESMD | P8-05, P8-10 (new) |
| Steel design (EN 1993 + 33 NAs, AISC 360, CSA S16, AS 4100 ... ) | 62 editions / 15 groups | the standards; AISC 360 (free PDF) | P9-01..P9-03, P11-06 |
| Concrete design (EN 1992 + 34 NAs, ACI 318, CSA A23.3 ...) | 51 / 8 | the standards | P9-04, P9-05, P11-06 |
| Timber design (EN 1995 + 31 NAs, NDS, CSA O86 ...) | 49 / 11 | the standards; NDS + Supplement (AWC free view) | P9-06, P11-06 |
| Aluminum design (EN 1999 + 31 NAs, ADM, CSA S157, GB 50429) | 36 / 5 | EN 1999-1-1; ADM 2020 | P9-07 |
| Craneway (EN 1993-6) | 1 | EN 1993-6, EN 1991-3 | P9-11 |
| Glass | none in RSTAB (combinations only: DIN 18008, ASCE 7 glass) | — | P9-08 → re-scope |
| Rolled steel sections | ≥ 37 I/U/T series, 1 920 sizes seen; full list encrypted | EN 10365, EN 10056-1, EN 10055, EN 10210-2, EN 10219-2, ArcelorMittal catalogue, AISC Shapes DB v16, SCI Blue Book, AS/NZS 3679.1, JIS G 3192, GB/T 11263/706, IMCA | P4-04, P0-11 (new) |
| Parametric sections | categories: thin-walled, massive, built-up, composite, member | geometry formulas (own) | P4-03 |
| Materials | encrypted; families per standard in §4 | EN 10025, EN 1992 Tab 3.1, EN 338, EN 14080, EN 1999 Tab 3.2, ASTM, AISC Manual Tab 2-4 ... | P4-05, P0-11 (new) |
| Joists | encrypted | SJI 100 load tables, Vulcraft catalogue | P4-04 / P9-03 |
| Blocks | 399 RSTAB blocks, ~30 categories | own parametric generators | P11-01 |
| Component series | 51 (joist hangers, DSTV joints, tension rods, ropes, anchors, screws) | ETAs (EOTA), ICC-ES ESRs, manufacturer catalogues, DSTV (topology only) | P9-09, P9-15 (new) |
| Steel joint templates | 484 steel templates, 27 component types | EN 1993-1-8; SCI P358/P398; AISC DG 1/4/16/24 | P9-09 |
| Vehicle load models | 62 (EN 1991-2: 57, AASHTO LRFD 10th: 5) | EN 1991-2 §4.3/4.6; AASHTO LRFD §3.6 | P5-11 |

## 10. Proposed new tasks (not yet in TASKLIST.md)

- [ ] P0-11 Library-dialog inventory via UI observation (REA): section families/manufacturers/series counts, material families per standard, joist series → extend docs/inventory/content.md §3/§4/§7 {w=2}
- [ ] P5-14 Load-zone data pipeline: per-country snow/wind/seismic zone tables or maps digitised from NAs/open geodata (start DE, AT, CH, FR, IT, UK, CZ, US), geocoding lookup {w=3}
- [ ] P8-10 Accelerogram library from public strong-motion databases (ESM, PEER NGA-West2, K-NET/KiK-net, GeoNet) with licence check + downloader {w=2}
- [ ] P9-15 Product component library (tension rods, cables/ropes, joist hangers, timber screws/connectors) from ETAs / ICC-ES reports {w=2}
- [ ] P9-16 Second-generation Eurocodes (EN 1990/1992/1993/1995/1999 2nd gen) as separate standard modules {w=3}

Also re-scope **P9-08** (glass design is not part of RSTAB 9, only glass combination groups) and give
**P11-06** the scope "40 NA countries + 20 non-EN code families per §2.1".

## 11. Method and reproducibility

- DB access: Python `sqlite3.connect('file:<path>?mode=ro', uri=True)`. Six DBs fail with "file is not a
  database" (encrypted), so we stopped there on purpose (no decryption attempts). The accelerogram DB was read for
  counts and names only.
- Standards: regex over the `enum *Standard` / `*StandardGroup` blocks in `base_data.proto`.
- Load zones: bundled `bin\python.exe` + `dlubal.api.geo_zone_tool` (public endpoint, no token),
  loop over AA..ZZ. Only country, standard and annex names and layer counts were kept.
- Folders: zip directory listings, `object.xml` (component series), `standard_blocks.xml/json` (blocks),
  `LoadModels/*.json` metadata, joint templates opened in memory (`JointImpl`, `SteelJoint`,
  `JointComponent*` row counts only).
- Nothing copied from Dlubal files into the repo except names and counts. No proto files, DB rows, previews or
  scripts were copied.
