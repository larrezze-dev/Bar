# Load cases, actions, design situations and combinations — functional spec

Source (RSTAB 9 online manual, summarised in our own words):
- [Load Cases and Combinations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003329)
- [Base](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003366)
- [Load Cases](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003371)
- [Actions](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003372)
- [Design Situations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003373)
- [Action Combinations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003374)
- [Load Combinations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003375)
- [Result Combinations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003378)
- [Combination Wizards](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003377)
- [Load Case Relations](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003466)
- Static analysis settings are in [static_analysis_settings.md](static_analysis_settings.md); imperfection cases in [imperfections.md](imperfections.md).

## Overview / data flow
LC (with action category) → Actions (grouping by category, action type) → Design situations (DS, type per standard) → Action combinations (AC, symbolic combination per DS rule) → Load combinations (CO, concrete factored LC sets, solved nonlinearly) and/or Result combinations (RC, superposition of results). A new model contains LC1 "Self-weight". If the combination wizard is off, the user builds COs/RCs manually.

## "Base" settings (global, model-level)
- `Standards for combination wizard and classification` — default ON. Enables action categories per standard. Standard group preset from model base data; selectable; then `National annex | Edition` list.
  - OFF: no categories, COs must be built manually; such COs are not usable by design add-ons.
- `Combination wizard` — default ON; generates ACs/COs automatically when the user advances through the tabs (generation is triggered lazily, on entering AC/CO tabs).
- `Result combinations` — enables the RC tab for manual RCs.
- `Parentheses` (for RCs) — allows nested RC criteria (sub-combinations / sub-results); prerequisite for auxiliary combinations.
- `Combination names according to action category` — naming style: by action names (`1.35 * E1 + 1.50 * E2 + 0.75 * E3`) vs. category symbols (`1.35G + 1.50QI A + 0.75Qs`).
- `Automatically assign corresponding load combinations` — show/link "corresponding" COs (same LCs, other DS factors). Relevant for foundation geotechnics only.
- Statistics panel: counts of LCs, actions, DS, ACs, COs, RCs.

## Load case (LC)
- Fields: No. (auto, gaps allowed via table), Sub No. (generated, for automatic imperfections / equivalent-load method), Name (free text or from predefined list; HTML formatting allowed: sup/sub/bold/Greek; `<`/`>` must be escaped).
- `To solve` checkbox — include in calculation (exclude e.g. wind-only LCs).
- Loads are characteristic, unfactored.
- Main tab:
  - Analysis type: `Static analysis` (others appear only with add-ons: modal, spectral, time history, stability, pushover, …).
  - Static analysis settings reference (SA): geometrically linear (LC default) | second-order P-Δ | large deformations; user can add new SA objects.
  - Self-weight: `Active self-weight` + factor per global direction (default 1.00 in the gravity direction: +Z if Z down, −1 if Z points up). Self-weight computed from material density × section area (and other object properties). Warn the user about double counting when active in several LCs.
  - Action category (required; list depends on standard). Special category `None`: LC not used in any AC (e.g. imperfection/stabilising loads).
  - Options: `Consider imperfection` → imperfection case reference; `Structure modification` → structure modification reference.
  - Special options: `Consider initial state from` → LC reference + initial state settings:
    - `Final state` — the full deformed/stressed state after the referenced LC is used as start state (prestress effects).
    - `Strains` — only member strains of the referenced LC are imposed (deforms, no forces).
    - `Strains with user-defined factors` — per-member scaling factors table.
    - (Possibly further types e.g. "Stiffness" — verify.)

## Actions
- Actions are created per action category used by LCs; each LC is assigned to the action of its category. LCs not assigned to any action are ignored by the generator.
- Action type (enum):
  - `Simultaneously` — any subset of the LCs can act together (all combinations of on/off for each variable LC; permanent ones always).
  - `Alternatively` — at most one LC of the action at a time (e.g. wind directions).
  - `Differently` — each LC gets a group number in the Assignment tab; controls which LCs act together vs. alternatively (LCs in same group act simultaneously, groups are alternatives — verify semantics).
- Wind category is treated as alternative automatically (no exclusion relations needed).
- Assignment tab lists LCs of the action; double click removes.

## Design situations (DS)
- Presets: EN 1990 → 1 ULS + 3 SLS (characteristic, frequent, quasi-permanent); ASCE 7 → strength design (LRFD) + allowable stress design (ASD). More can be added.
- `Active` checkbox — include DS in calculation/generation.
- Design situation type: enum per standard (EN 1990 e.g. STR/GEO persistent & transient (6.10 or 6.10a/b per NA), EQU, accidental, seismic, SLS char./freq./quasi-perm., fire …). An info button shows the combination rule formula.
- Options:
  - Combination wizard reference (default wizard creates COs analysed by second-order theory).
  - `Consider inclusive/exclusive load cases` → load case relation reference.
  - `Different materials` → extra tab replacing a material by another one for this DS (e.g. different stress-strain diagram for ULS vs. SLS).
- Overview tab: all COs of the DS with γ/ψ factors. A DS acts as an envelope over its COs (the design add-ons use the DS envelope; no RC needed).

## Action combinations (AC)
- Generated per DS from the standard's combination rules when the tab is opened (if wizard on and not "user-defined ACs").
- Name: symbolic factors × action symbols (or categories).
- `Active` — whether the AC is used to generate COs.
- Assignment: actions with factors: γ (partial), ψ (combination), ξ (reduction for 6.10b), K_FI (reliability class factor) as applicable; one action flagged `Leading` (= Q_k,1).
- Generated COs: list of CO numbers produced from this AC.
- Semantics: an AC describes all admissible variants; COs are the individual variants. Notation from the manual example (EN 1990 ULS, actions A1 permanent, A2 imposed, A3 snow, A4 wind):
  - AC1 = 1.35·A1/p + 1.50·A2/p + 0.75·A3 + 0.90·A4 (A2 leading)
  - AC2 = 1.35·A1/p + 1.05·A2 + 1.50·A3/p + 0.90·A4 (A3 leading)
  - AC3 = 1.35·A1/p + 1.05·A2 + 0.75·A3 + 1.50·A4/p (A4 leading)
  - `/p` = permanently present in that AC; others optional (included only if unfavourable / as variants).

## Load combinations (CO)
- One CO = one concrete set of LCs with factors, analysed as one big load case (nonlinear effects correct).
- Generated per DS when the CO tab is opened (wizard). Manual creation via "+" or when the wizard is off.
- Name: factors × LC numbers (or categories). `To solve` checkbox.
- Main tab: analysis type (from wizard/LC), SA reference (default second-order for COs), DS reference, imperfection case (inherited from LCs with "consider imperfection", else the auto-assigned unassigned imperfection case), structure modification, initial state from another CO (only valid if its SA matches) with initial state type as for LC.
- Assignment tab: rows (factor, LC, leading flag; factor shown as product γ·ψ·ξ·K_FI).
- Manual definition: pick LCs (multi-select), edit factor per row; `Syntax input` text like `1.35*LC1 + 1.5*LC2` (exact grammar to verify).
- Corresponding CO tab: COs from same LC set in other DS (geotechnical use only).

### Generation algorithm (to implement; verify against oracle)
1. For each active DS, apply the standard's rule set to produce ACs: for each variable action as leading (or none for permanent-only), assign γ, ψ0/ψ1/ψ2 factors by DS type and category; apply standard options (e.g. EN 1990: snow not combined with wind leading under certain conditions, roof imposed load not with snow/wind).
2. For each AC, expand into COs: permanent actions always present (with γ_sup; plus γ_inf variant if `Favorable permanent actions`); for variable actions enumerate inclusion according to action type (simultaneous: each LC on/off; alternative: one of N or none; different: per group), leading action must be present.
3. Apply LC relations (inclusive: LC only together with listed LCs; exclusive: never together) and wind = alternative rule.
4. Optionally `Reduce number of generated combinations`: determine from LC results which LCs produce positive vs. negative effects; combine only all-positive and all-negative sets (needs LC pre-analysis).
5. Remove duplicates; number COs sequentially per DS; attach imperfection cases (duplicate per imperfection case for COs without assigned imperfection, and with/without imperfection if requested), initial state and structure modification per wizard options.

## Result combinations (RC)
- Superimpose results of LCs, COs, and RCs. Intended mainly for dynamic results; NOT valid for nonlinear behaviour (tension-only members, failing supports) — warn.
- Tab available if `Result combinations` checked or a wizard generates RCs.
- Fields: name, `To solve`, DS reference.
- Combination type (enum): 
  - `General` — free criteria in Assignment (always used by wizard-generated RCs).
  - `Envelope – Permanent` — every component present (`/p`) but mutually exclusive (`or`) → envelope of all components (max/min over components).
  - `Envelope – Transient` — components mutually exclusive and only taken if unfavourable; component may be dropped if it does not govern (zero participates).
  - `Superposition` — all components permanent and added (`+`); single result, no max/min.
- Options:
  - `SRSS combination` (user-defined RC only): result = √(Σ Ai²). SRSS sub-options:
    - `Use equivalent linear combination` — produces signed, consistent corresponding values (generally smaller than plain SRSS).
    - `Extreme value sign` options — control which extremes and signs of the components enter (to obtain correctly signed leading and corresponding values) — enumerate via API.
  - `Generate sub-combinations of type Superposition` — every component variant emitted as its own RC to show which combination governs.
- Assignment rows: factor, LC/CO/RC, load type (`Permanent` = always included; `Transient` = only included if it increases the result), operator (`+` additive; `or` alternative — only the most unfavourable of the or-group).
- Manual syntax input: items with factor, optional `/p`, operators `+` / `or`, e.g. `1.35*LC1/p + 1.5*LC2 or 1.5*LC3`. Operator buttons choose the operator applied to newly transferred entries.
- Parentheses / nesting supported when enabled at Base.
- `Auxiliary combinations` (wizard option, needs Parentheses): first one RC per action (combining that action's LCs per action type), then final RCs built from those per AC. Without it, RCs list LCs directly.
- Corresponding combinations tab (geotechnics).

### RC evaluation algorithm
- For each result quantity at each location, compute max and min separately:
  - permanent `+` terms always added (factor × value);
  - transient `+` terms added only if they increase max (positive contribution) / decrease min;
  - `or` groups: choose the single member with the most unfavourable contribution (transient members may also be skipped if none is unfavourable);
  - nesting: evaluate inner groups first producing max/min pairs.
- Corresponding quantities (e.g. N with max My) are taken from the governing component set — needs storing component choice per extreme.

## Combination wizard (object)
- Several wizards possible; assigned to DS. Name auto from generation type + analysis type.
- Main:
  - Generate: `Load combinations` (default) | `Result combinations`.
  - SA reference for generated COs.
- Options I:
  - `Stability analysis` (Structure Stability add-on) for generated COs.
  - `Consider imperfection cases`; sub-option `Generate same load combinations without imperfection case` (both variants).
  - `Consider initial state from` (LC chosen in Initial State tab, with initial state type); option to generate with and without initial state.
  - `Consider structure modification`.
- Options II:
  - `User-defined action combinations` — no automatic ACs; user combines actions manually.
  - `Favorable permanent actions` — distinguish favourable/unfavourable permanent actions (γ_inf vs γ_sup); more COs.
  - `Reduce number of generated combinations` — sign-based reduction (see algorithm step 4).
  - For RCs: `Auxiliary combinations`, `Generate sub-combinations of type Superposition`, `Generate as permanent superposition` (variable actions marked permanent instead of transient).
- Standard options tab: standard-specific simplifications, e.g. EN 1990 neglect of low-probability constellations (snow with wind leading for certain buildings, etc.) — enumerate per standard via API.
- Initial State tab: LC reference + initial state type.

## Load case relations
- Object referenced by DS ("Consider inclusive/exclusive load cases").
- Inclusive table rows: selected LC(s) → "combine only together with" LC list (selected LC appears only in combos that also contain the listed LCs).
- Exclusive table rows: selected LC(s) → "not to combine with" LC list (never together). Used to reduce combination count.
- Wind LCs already mutually exclusive automatically.

## Implementation notes for Bar
- Tasks: **P5-01** (LC, actions, categories, self-weight, SA per LC), **P5-02** (DS), **P5-03** (EN 1990 engine, relations), **P5-04** (ASCE 7 etc.), **P5-05** (CO/RC/AC, RC evaluation), **P5-13** (oracle), P6-06 (imperfection assignment), P6-08 (structure modification), P7-04 (RC envelopes display), P1-04 (standard selection), P11-06 (other NAs).
- Gaps vs TASKLIST: initial state (final state / strains) for LC/CO; sub-load-cases; "Different materials" per DS; corresponding combinations; SRSS/equivalent-linear RC; syntax-input parser; reduction of combinations by sign pre-analysis.
- Keep generator deterministic and pure: (LC list, actions, DS, relations, wizard options, standard coefficient tables) → (ACs, COs, RCs) for golden testing against RSTAB.
- Open questions for RSTAB API oracle:
  - Exact semantics of action type `Differently` (group numbering).
  - CO numbering/ordering and naming strings (needed for byte-equal oracle comparison).
  - When "Reduce number of generated combinations" is on, which result quantities define sign?
  - Default DS type for EN 1990 ULS per NA (6.10 vs 6.10a/b) and default ψ tables per NA.
  - Syntax input grammar (parentheses, `/p`, `or`, `+`, references to CO/RC like `CO3`, `RC2`).
  - Extreme value sign enum for SRSS.
  - Initial-state type enum (more than final state / strains?).
