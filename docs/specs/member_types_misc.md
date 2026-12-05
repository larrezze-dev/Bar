# Types for Members (misc.): Eccentricities, Supports, Stiffeners, Stiffness Modifications, Definable Stiffness, Result Points, Springs, Design Supports, Shear Panels, Rotational Restraints, Member Connections

Source:
- [Types for Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003290)
- [Member Connections](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006263)
- [Member Eccentricities](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003313)
- [Member Supports](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003314)
- [Member Transverse Stiffeners](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003315)
- [Member Stiffness Modifications](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003316)
- [Member Definable Stiffnesses](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003318)
- [Member Result Intermediate Points](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003319)
- [Member Springs](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004139)
- [Design Support](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003467)
- [Member Shear Panels](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003802)
- [Member Rotational Restraints](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003803)

Clean-room summary in our own words.

## Member eccentricities
- Model offset connections (member end ≠ node). Implemented as a **DOF transformation of the element stiffness matrix** (rigid arm), not as extra members.
- **Eccentricity type** enum: `Relative to section` (offset derived from the section's alignment point; updates when section changes) / absolute ordinates (presumably `Absolute`; and possibly relative-and-absolute combined → oracle).
- **Absolute ordinates**: ex, ey, ez at start and end in reference system: local xyz, global XYZ, or user-defined UVW.
- **Section alignment**: 3×3 grid of section points (top/centre/bottom × left/centre/right); the chosen point is placed on the node axis (e.g. top-centre → beam top flush with node).
- Options:
  - **Transverse offset** — offset relative to the section of another referenced member; choose that member and an axis-offset point of its section (grid checkboxes).
  - **Axial offset from adjoining member** — shortens member by the adjoining member's section geometry (e.g. beam connects to column flange face).
  - **Hinge location at node** — off: member hinge sits at the eccentric (shifted) end; on: hinge at the node.
- Limitation: rigid arms are not updated for large node rotations; use Coupling members if that matters.

## Member supports (elastic bedding along member)
- Only for `Beam` and `Rigid` members.
- Components: translational (cu,x, cu,y, cu,z), shear (cs,x? / sx, sy, sz) and rotational (cφ,x). Checkbox = blocked; otherwise spring (0 = free). Units: per unit length (N/m² for translational).
- Foundation beam: cu,z = subgrade modulus × section width (local z usually downward).
- **Nonlinearity on uz**: `Failure if negative contact stress in z` / `... positive` — no support where member moves opposite to +z (or along). If z-support fails at a location, the other components there are inactive too. Decided by local-z orientation, not by display.
- Shear springs: sx relates to axial stiffness; sy, sz = ν_soil × cu,z (Pasternak-like shear coupling).
- Rotational: torsional restraint about x. Add-on-specific nonlinearities: `Shear panel in y/z`, `Rotational restraint about x` (steel/timber/aluminium design or 7-DOF).
- Option **Support dimensions** (when y or z support exists) — geometry for future contact-stress output.
- Note: manual wording about checkbox for member supports is ambiguous; treat as same as nodal supports (checked = blocked). Verify.

## Member transverse stiffeners
- Only with Torsional Warping (7 DOF), Steel Design or Aluminium Design add-ons. Affect internal forces only in warping-torsion analysis (end plates/stiffeners add warping restraint). Details in add-on manuals.

## Member stiffness modifications (type, assigned via Structure Modification)
- Analysis only, never design.
- **Modification type** enum (from dialog):
  - `Multiplier factors – total stiffness` — whole element matrix × k.
  - `Multiplier factors – partial stiffnesses, weights and masses` — separate factors for EA, GAy, GAz, GIt, EIy, EIz, self-weight / mass (setting self-weight factor 0 removes member self-weight).
  - `ACI 318-19 / CSA A23.3` — component type `Columns` or `Beams`; flexural and axial factors from the standard (e.g. 0.70 / 0.35 for cracked sections).
  - `AISC 360-16 / CSA S16` — direct analysis method: 0.8 reduction on EI and EA for all members, plus τb on flexural stiffness of stability-relevant members. Options: determination of τb (iterative / τb = 1?) and analytical method (LRFD / ASD). Iterative τb uses AISC eq. C2-2a/b, updated with axial force until convergence.
- **Material stiffness modification** and section stiffness factors also exist (see materials_sections.md, special_objects.md).

## Member definable stiffness (type for member type `Definable stiffness`)
- No section; user enters stiffness terms directly: EA, GAy, GAz, GIt, EIy, EIz (and possibly coupling terms) — exact list → oracle.
- Parameters for self-weight (mass, mass/length or γ and A), principal axes orientation, thermal expansion coefficient and section dimensions (b, h for temperature gradients).

## Member result intermediate points
- Extra output stations for tables/printout only; do not influence extremes or diagrams (those use the member division settings).
- Not for constant-diagram types (truss, tension, coupling...).
- Options: **Uniform distances** + number of divisions (generates relative ordinates); otherwise user ordinates, optionally **absolute** distances. Ordinates must be ascending.

## Member springs (type for member type `Spring`/`Damper`)
- Axial spring along local x; defined directly as Cu,x (equivalent to EA/L).
- **Definition type** enum: `Partial activity` / `Diagram`.
- **Self-weight parameters** enum: `Mass` (total), `Mass/length`, `Specific weight` (+ area).
- Partial activity, per negative and positive zone: `Full`, `Fixed as of release displacement ux` (becomes rigid "stop"), `Failure as of release force N`, `Yielding as of release force N`; all combinable with slippage ux,s.
- Diagram: displacement → force table (stiffness per segment computed automatically); Symmetric checkbox; start/end behaviour `Failure`, `Yielding`, `Continuous`, `Stop`.
- Damper adds damping coefficient (Kelvin-Voigt).

## Design supports / shear panels / rotational restraints
- Types present only when the relevant design add-on is active (design supports: concrete/steel/timber/aluminium; shear panels: steel/timber/aluminium/7-DOF; rotational restraints: steel/timber/aluminium). Defined in add-on manuals — out of scope of this group; shear panels and rotational restraints can also feed 7-DOF analysis via structure modification.

## Member connections (angle–angle bolted)
- Generates an internal submodel (nodal releases + rigid members) so that angle-section bracing connected to a corner post (towers/masts) gets its hinge at the bolt shear plane and correct eccentricity, causing secondary moments from N.
- Connection type: `Angle-Angle` only.
- Corner post determination: `Largest cross-section` (largest connected angle); **excluded members** list.
- Arrangement: `Inside` / `Outside` of the corner post leg.
- Bolts: number (1 or 2), diameter, edge distance — only used to check the bolt fits within the post leg (warning otherwise).
- Option: **Generate eccentricity automatically** (angles touch exactly at the shear plane). Existing member hinges respected.

## Implementation notes for Bar
- Eccentricities: P1-08, P2-02. Member supports (Winkler bedding with element matrix contribution, nonlinear lift-off): P1-08 + P2-02 linear; nonlinear lift-off → P6-04 (gap: not explicitly listed). Stiffness modifications: P6-08 (ACI/AISC τb: gap). Definable stiffness & springs: P2-08; nonlinear springs → P6-04. Result intermediate points: P7-05. Transverse stiffeners/shear panels/rotational restraints: P6-07, P9-01. Design supports: P9-xx. Member connections: gap.
- Open questions (oracle): eccentricity type enum; whether "relative to section" uses the section bounding box or shape points; member support shear spring units and formulation; definable stiffness full term list; AISC τb options enum; result-point behaviour on tapered members.
