# Materials & Cross-Sections (Structure › Basic Objects)

Source:
- [Materials](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003295)
- [Material Library](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003337)
- [Cross-Sections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003296)
- [Cross-Section Library](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003338)

Clean-room summary in our own words. Verify concrete values against the RSTAB API oracle.

## Materials

### Identification
- Free-text name. If the name matches a library entry, the library properties are pulled in automatically; typing a partial common grade (e.g. a steel grade string) offers a pick list of matching entries across standards.
- Library materials have locked basic properties; editing requires the **User-defined material** option.

### Categories
- **Material type** (enum, preset for library materials): drives which design parameters/partial factors apply per standard. Families seen in the library: steel, concrete, reinforcing steel, timber, aluminium, glass, buckling-restrained brace core, basic/other (exact enum list → oracle/proto inventory).
- **Material model** (enum):
  - `Isotropic | Linear Elastic` — direction-independent E, G, ν.
  - `Isotropic | Timber | Linear Elastic (Members)` — only for timber type; models panel-type timber (e.g. OSB) in member models with stiffness depending on installation orientation, chosen via two lists in an extra tab (panel position options → oracle).
- Validity constraints: E > 0, G > 0, ν > −1. Relationship E = 2G(1+ν).

### Basic properties
- E (modulus of elasticity), G (shear modulus), ν (Poisson ratio), γ (specific weight, used by automatic self-weight = γ·A·L), ρ (density, used for masses in dynamics), α (coefficient of thermal expansion, used by temperature / temperature-change loads).
- Library materials: G is *derived* from E and ν (keeps the stiffness matrix symmetric/consistent; may differ slightly from code tables).
- **Definition type** (which of E, G, ν is derived) — enum:
  - `E | G | (ν)` — ν computed from E and G (default for user-defined materials).
  - `E | (G) | ν` — G computed from E and ν.
  - `E | G | ν` — all three independent.
- **Material values** tab: complete list of analysis- and design-relevant values (strengths, partial factors, etc.); read-only unless user-defined.

### Options (each adds a tab)
- **User-defined material** — unlocks fields; enables the *Stiffness modification* tab.
- **Temperature-dependent** (requires user-defined) — tabular property-vs-temperature curves.
- **Cost estimation**, **CO₂ emissions estimation**, **User-defined texture** (rendering only).

### Stiffness modification (material)
- Modification type enum: `Division factor for E and G` / `Multiplication factor for E and G`; one factor parameter.
- Only effective when a **Structure Modification** that includes material modification is assigned to the LC/CO being calculated. Never affects design add-ons.
- (Also the partial safety factor of the material per standard lives in this tab and is editable for user-defined materials.)

### Temperature-dependent properties
- Choose a property (e.g. E); table of (temperature, value) rows; Excel import.
- Used for members loaded by temperature / temperature-change loads: the *final* temperature of the respective step is used to look up the property.
- **Reference temperature**: defines the property for members without temperature load (e.g. a reference of 300 °C applies the reduced E from the curve to all members).
- Open: interpolation scheme (assume linear), extrapolation beyond table (assume clamp) → oracle.

### User-defined material library
- Save current material as user template (name, editable properties); import from user library; edit library entry. Library entries shown highlighted (green) in the library browser.
- Library browser: filters (region, material type, standard, show withdrawn standards), material series list (sorted by standard/region/type), material list, full-text search, info view.

### Cost / CO₂ estimation (material level)
- For member objects choose the relevant quantity basis: weight, volume, or area; unit cost (or unit emission) and unit.
- Program reports per material: total weight and its share among activated materials, total cost and share; overall cost = sum over materials. Same structure for CO₂ (total emission, share, overall emission). Currency from model base data.

## Cross-sections

### Identification
- Free name; matching a library name imports properties (typing a common designation such as "ipe 240" offers matches from several standards).
- Library sections: properties locked, **except** shear areas and the b/h dimensions for non-uniform temperature loads.
- Fully user-defined (name not in library) section: user enters all properties manually; usable for analysis, but **not designable** (no stress points).
- Sections may exist unused in the model; **section renumbering is not possible**.

### Main tab
- **Material** (required, one per section; except hybrid).
- **Section type** (preset by library category; user-defined → "Basic").
- **Manufacturing type** (display; drives design choices, e.g. buckling curve of cold-formed hollow sections).

### Options
- **Deactivate shear stiffness** — when off (default: shear considered?) the GAy/GAz shear deformation terms are included. Manual recommends including for solid/timber sections. → verify default via oracle.
- **Deactivate warping stiffness** — only shown when Torsional Warping (7 DOF) add-on active; excludes Iω.
- **Section rotation** — angle α′ applied to *all members* using this section; unsymmetric sections can also be **mirrored**. Library/RSECTION sections import the principal-axis angle automatically; user-defined ones need manual principal-axis handling.
- **Hybrid** — for "Parametric – Massive II" and multi-material RSECTION sections: assign materials to components (built-up timber).
- **Thin-walled model** — for "Standardized – Steel" and "Parametric – Thin-Walled": choose thin-walled analytical formulas vs. massive (FE) method for shear areas and It.
- **US notation** — symbol set (e.g. statical moment S vs Q). Display only.
- **Cost / CO₂ estimation** — per section; "Transfer from material" checkbox (default on if material has data). Quantity basis: weight, volume, surface, length.
- **Stress smoothing to avoid singularities** — smooth shear-stress peaks at component junctions (composite timber); affects stresses for design.

### Section properties (shown/edited)
- A (axial), Ay, Az (shear areas; Ay pairs with Iz, Az with Iy). Warn: tiny shear areas → numerical issues (they appear in denominators).
- It (torsion), Iy (major), Iz, Iω (warping).
- Unsymmetric sections: properties expressed about principal axes u, v; **principal axis inclination** α from tan 2α = 2·Iyz/(Iz − Iy), angle from y to u, positive clockwise. Not editable for library sections (use section rotation instead).
- b, h for non-uniform temperature loads.
- Section-specific factors on A and I can be applied via Structure Modification.
- Full property list in *Section values* tab (parametric sections computed by the section engine). Wy/Wz definitions per vendor FAQ — verify.
- **Statistics** tab: members using the section, total length/weight.

### Geometry tabs (parametric / RSECTION sections)
- Points (definition points, arc control points), Lines (type, length), Parts (lines, material, area, mass/length), Elements (straight/curved, constant thickness, shear thickness, length; needed for thin-walled model and effective sections).
- **Stress points**: coordinates, statical moments, warping coordinates + thicknesses (thin-walled), unit stresses from thin-walled analysis (TWA) and FEM. Display of distributions and FSM buckling shapes.
- **FE mesh**: two refinement factors (<1 finer, >1 coarser). Plastic resistance via simplex method.

### Section library
- Categories: **Standardized** (filtered browse: filter by standard/manufacturer/region/manufacturing type, withdrawn standards toggle, series list, section list, search), **Built-up** (combination types of standardized sections, steel or timber), **Thin-walled parametric**, **Massive parametric** (parametric dimension tab; thin-walled can be preset from a rolled section), **Composite** (combination types + partial sections and materials), **Member sections** (parametric metal member sections and rebar not fitting the other categories), **RSECTION import**, **Favorites** (user "My Sections" with categories, edit favorite list, import from favorites).

## Implementation notes for Bar
- Material object & library: P1-07, P4-05; section engine P4-01..P4-03; library data P4-04; browser UI P4-06; oracle P4-07.
- Shear deformation flag → P2-01 (Timoshenko); warping flag → P6-07.
- Material/section stiffness factors only via structure modification → P6-08.
- Temperature-dependent E with reference temperature → P4-05 (fire) + P2-04 temperature loads.
- Self-weight from γ·A → P2-05; masses from ρ → P8-03.
- Gaps: cost & CO₂ estimation (material/section/member), user material library & section favorites, section mirroring, hybrid sections, stress smoothing, FSM buckling of sections.
- Open questions (oracle): default of "deactivate shear stiffness"; exact material-type and section-type enums; temperature table interpolation/extrapolation; how section rotation α′ combines with member rotation β; how user-defined (non-library) sections behave with tapers.
