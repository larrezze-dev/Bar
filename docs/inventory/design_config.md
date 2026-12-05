# RSTAB 9.16 — Design add-on configuration dialogs (P0-12)

> Clean-room UI observation (UI Automation + window screenshots) of RSTAB 9.16.0009, Spanish GUI, written in
> our own words in English. No binaries analysed, no database read. Screens in `reference/ui/pass2/`
> (git-ignored). Captured 2026-12-05 on (a) a scratch copy of `Steel Structures\Example-01-EN-CEN.rs9`
> (steel ULS/SLS configurations, EN 1993 | CEN | 2015-06) and (b) a throw-away model `BarProbe_noSave` with
> all design add-ons activated (EN groups, CEN annex), closed without saving.
>
> Numbers quoted below are **RSTAB's default settings** (thresholds, limits, method switches) and the
> standard's own nationally-determined parameters as displayed with clause references — they are facts about
> the standard (public) and about default choices, recorded so that Bar can offer equivalent options. Bar's
> values must still be implemented from the standards themselves.

## 0. General structure of a design configuration

- Every design add-on has **configuration objects** per limit state: *ULS configuration*, *SLS configuration*,
  (steel/timber/aluminium/concrete) *fire-resistance configuration*. A new model contains "1 – Default" for ULS
  and SLS; fire configurations are created on demand.
- Configurations are listed in the Navigator (Data › <add-on> › Configurations …) and in input tables
  (*Config No. · Name · Assigned to members · member sets · Options · Comment*). Each member/member set refers to
  one configuration per limit state (table *Members*: ULS / SLS / fire configuration columns).
- Dialog **Edit … configuration | <add-on> | <standard> | <NA> | <edition>**: list of configurations (left,
  new/copy/delete), No., name (combo), *Assigned to* (members / member sets, "All" by default, pick button),
  tabs, comment. The settings are a **property tree** (groups with check boxes, radio groups, value rows with
  symbol / value / unit / note). The title shows the standard edition, i.e. configurations are
  **standard-specific**; switching the design standard in Base data rebuilds the tree.
- Footer: help, units, colour, text, open/save configuration templates, defaults, restore, formula editor.

## 1. Steel design — EN 1993 | CEN | 2015-06 (observed in the example)

### 1.1 ULS configuration (tabs: Main · Stability · Standard parameters)
**Main › Design parameters**
- *General*: perform stability check [✓] · perform advanced plastic design [ ].
- *Stress-ratio limits below which internal forces/stresses are ignored*: tension Nt,Ed/Nt,Rd ηNt = 0.001 ·
  compression ηNc = 0.001 · shear Vy ηVy = 0.001 · shear Vz ηVz = 0.001 · torsional shear stress ηττ = 0.010 ·
  bending major My ηMy = 0.001 · bending minor Mz ηMz = 0.001.
- *Thin-walled analysis*: method for α and ψ in section classification (Table 5.2): ● increase NEd and MEd
  uniformly / ○ fix NEd and increase MEd · max iterations nmax = 3 · max difference between iterations
  δmax = 1.00 % · ignore bending moments due to centroid shift [ ] · consider effective widths per
  EN 1993-1-5 Annex E [ ].
- *Options*: elastic design › elastic design also for class 1 and 2 [ ] · use Eq. 6.1 check for elastic
  design [ ] — plastic design › use linear iterations per 6.2.1(7) for the M+N check [ ].
- *Cold-formed sections per EN 1993-1-3*: perform cold-formed design [✓] › average yield strength fya per
  3.2.2 › forming factor k per 3.2.2(3) = "roll forming (k = 7)" (combo) · user-defined number of 90° bends
  with r ≤ 5t [ ] · use elastic design per 6.1.6 [ ] · consider stiffened web per Tab. 6.1 [ ] · determine local
  transverse web resistance per 6.1.7 [✓] · limit of principal-axis inclination per 6.2.4(2) αlim = 0.00°.
- *Shear buckling per EN 1993-1-5*: perform shear-buckling design [ ].
- *Longitudinal fillet welds*: perform check [ ].
- *Stability analysis with second-order internal forces*: use γM1 for the section check [ ].

**Stability › Design parameters**
- *Design method*: equivalent member method (effective lengths) › structure type per Table B.3: sway y-y
  (Cmy = 0.9) [ ] · sway z-z (Cmz = 0.9) [ ] · always use equivalent member method for fire design [ ] —
  *2D general method (4 DOF)*: enable also for non-I sections [✓] · amplification methods [ ].
- *Include second-order effects per 5.2.2(4) by increasing bending moment about*: major y axis [ ] · minor z
  axis [ ].
- *Load application point of positive transverse loads* (vertical position): ● at the section edge
  (destabilising) · ○ shear centre · ○ centroid · ○ opposite edge (stabilising).
- *LTB parameters*: 6.2.3 determination of LTB curves for 6.3.2 and 6.3.3: ○ always Eq. 6.56 general case
  (conservative) · ● Eq. 6.57 where possible, otherwise Eq. 6.56 · use factor f for modifying χLT per 6.3.2.3(2) [✓].
- *6.3.3(4) interaction factors kyy, kyz, kzy, kzz*: ● method 1 (Annex A) · ○ method 2 (Annex B).
- *LTB of hollow sections*: perform design for doubly-symmetric non-circular hollow sections [✓].
- *Stability of cold-formed sections per EN 1993-1-3*: bending + axial force per 6.2.5(2) or 6.3 [✓].

**Standard parameters** (table *Description · Symbol · Value · Unit · Note*; NA-dependent values)
- General rules › 6 ULS › 6.3.2 LTB › 6.3.2.2 imperfection factors per Table 6.3: αLT,a…αLT,d for curves a–d ·
  6.3.2.3 parameters for ΦLT: λ̄LT,0 and β for rolled and for welded I sections (6.3.2.3(1)).
- Cold-formed EN 1993-1-3 › 3 Materials › reduction factor for steel strip < 3 mm (Tab. 3.1a note 1).
- Stainless steel EN 1993-1-4 › 5 ULS › 5.6 shear factor η (5.6(2)) · 5.4.2.1 imperfection factor α for
  flexural buckling (cold-formed open, hollow, welded open about major / minor axis) and torsional/LTB (all
  components) · λ̄0 for the same cases.
- Plated elements EN 1993-1-5 › 5 shear resistance (η …).

### 1.2 SLS configuration (tab: Main)
- *Serviceability limits (deflections) per 7.2*, separately for design situation types **Characteristic**,
  **Frequent**, **Quasi-permanent** (each a check box ✓) and **Vibration**:
  - deflection in z or resultant axis [✓] and deflection in y [✓], each with *definition type* (relative
    value) · beam relative limit L/ · cantilever relative limit Lc/ — defaults: characteristic 300 / 150,
    frequent 200 / 100, quasi-permanent 200 / 100;
  - vibration: deflection in z (absolute) beam w = 5.0 mm · cantilever wc = 5.0 mm; y deflection [ ].
- *Web breathing limitation*: design as steel bridge per EN 1993-2, 7.4 [ ].
- *Consider precamber in these design situations*: characteristic [ ] · frequent [ ] · quasi-permanent [✓].

### 1.3 Steel check types seen in results (EN 1993-1-1)
SP1100 tension 6.2.3 · SP1200 compression 6.2.4 · SP3100 shear z 6.2.6(2) plastic · SP4100 bending y 6.2.5
plastic · SP6500 bending y + axial + shear 6.2.9.1/6.2.10 plastic · ST1100 / ST1300 flexural buckling about
principal y / z 6.3.1 · ST2100 LTB 6.3.2.1 · ST3100 bending + buckling 6.3.3 · ST4100 general method 6.3.4 ·
SE0100 negligible deflections · SE1100 deflection in z. Check details show material/section properties,
design forces, classification, check values with clause references and η (see ui_features §10.7).

Bar: P9-01, P9-02, P9-13.

## 2. Add-on availability and default standards (Base data of a new model, BarProbe_noSave)

**Base data › Add-ons** (RSTAB 9.16 trial licence, observed 2026-12-05):

| Group | Add-ons | State |
|---|---|---|
| Design | Stress-strain analysis, Concrete design, Steel design, Timber design, Aluminium design, Concrete foundations | available, all activated for the probe |
| Design | Craneway design, Tower design | listed, disabled ("in development") |
| Analysis | Harmonic response | listed, disabled ("in development") |
| Analysis | Wind simulation | not licensed |

There is **no Glass design add-on and no Steel joints add-on** in RSTAB 9.16. Glass appears only as material
series (DIN 18008-1, CEN/TS 19100-1, ASTM E1300 …) and as glass combination groups. This answers the open point in
P9-08.

**Base data › Standards I, defaults for a new model with EN and the CEN annex:**
- EN 1990 CEN 2010-04, combination group "EN 1990 | Base" (the probe used "Base + Timber");
- EN 1991 CEN 2015-09;
- EN 1992 CEN 2014-11;
- EN 1993 CEN 2020-12 (steel and cold-formed);
- EN 1995 CEN 2014-05;
- EN 1997 CEN 2013-08;
- EN 1998 CEN 2013-05 (disabled without dynamic add-ons);
- EN 1999 CEN 2013-12.

The steel configuration observed in §1 came from the example model, which still uses EN 1993 CEN 2015-06. A new
model defaults to the 2020-12 edition. That edition also adds the "Sub-panels | EN 1993 | CEN | 2020-12" tab in the
section dialog.

## 3. Not reached in P0-12 (gap)

- **Concrete, timber, aluminium, foundation and stress-strain configuration dialogs, and the steel fire
  configuration.** The empty probe model has no members. In that state the add-on nodes in the Data navigator have
  no children, and the table "Go to › <add-on> › Input data" offers only design situations, objects to design,
  objects to exclude and effective lengths. The ULS/SLS/fire configuration tables appear only once the model has
  members (seen in the example). Building members through chained dialogs was skipped to keep within the
  safety budget.
- **The AISC 360 variant of the steel configuration.** It was not switched.
- **Proposed follow-up:** reuse the example models instead (Steel Structures, Timber Structures, Dynamic Analysis
  were copied to the scratch folder). For example, open the timber example for the timber ULS/SLS/fire tabs and a
  concrete example (RSTAB ships one under Concrete Structures, if present) for concrete.
