# Nodes, Members, Member Sets & Representatives

Source:
- [Structure](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003285)
- [Nodes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003298)
- [Members](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003300)
- [Members › Main](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004143)
- [Members › Cross-Section](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004144)
- [Member Representatives](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003412)
- [Member Sets](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003305)
- [Member Set Representatives](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003413)

Clean-room summary in our own words.

## General object conventions
- Structural objects = anything entering the analysis (nodes, members, supports...), as opposed to helpers (dimensions, grids).
- Two tiers: **basic objects** (materials, sections, nodes, members, member sets, ...) and **types** (reusable property sets: nodal supports, member hinges, eccentricities, nonlinearities, ...). A basic object references types by number; types can be created inline from the basic object's dialog or assigned graphically.
- Every object has a free **comment**; comments also act as **tags** (`#Columns`, several separated by spaces) that other features (e.g. load assignment) can use to select objects.

## Nodes
- Number auto-assigned but editable; gaps allowed, order irrelevant. Tools: renumber, round coordinates (to decimals or a step).
- **Node type** enum:
  - `Standard` — free coordinates.
  - `Between two nodes` — on the straight line between two reference nodes at a distance (relative or absolute).
  - `Between two points` — same but between two arbitrary points (coordinates).
  - `On member` — lies on a member at a distance (relative/absolute) **without splitting the member**; used e.g. for intermediate lateral supports. (Member sets chapter also mentions "Node on line" — RFEM legacy; treat as alias of on-member/verify.)
- **Reference node**: coordinates relative to global origin (`--`), to another node, or to the `Previous` node.
- **Coordinate system**: global XYZ or user-defined (all right-handed).
- **Coordinate type**: Cartesian (X, Y, Z); cylindrical (distance along axis, radius, angle — variants about each axis); polar/spherical (radius + two angles). Global Cartesian coordinates are always displayed; changing type converts values.
- Node options: assign **nodal support**, **nodal release**, **link to nearby objects** (nodal link type) — see nodal_supports.md / special_objects.md.

## Members – general
- A member connects a start node i and end node j; direction i→j defines local x; "Reverse member orientation" swaps.
- Members connect **only at shared nodes**; crossings without a common node transfer nothing.
- Stiffness comes from section (+ material).
- Graphical creation variants: single (simple/advanced), perpendicular / parallel to work plane, continuous polyline (simple/advanced), member set; advanced mode supports reference node and offsets ("member at distance").
- Object properties panel shows member type, section, material, geometry (length, etc.).

## Member types (enum) and behaviour
| Type | Behaviour |
|---|---|
| `Beam` | Full 6-DOF-per-end bending member, no end hinges, accepts all load types. |
| `Rigid` | Very stiff coupling-like member; may carry hinges (with springs/nonlinearity). Stiffness scaled to member length ℓ (SI): EA = 10¹³·ℓ, GIt = 10¹³·ℓ, EI = 10¹³·ℓ³, GAy/GAz = 10¹⁶·ℓ³ (if shear active). Results shown only when "results for couplings" enabled. |
| `Truss` | Beam with moment hinges at both ends plus torsion release φx at the start; bending/torsion from member loads along the member *are* displayed. |
| `Truss (only N)` | Axial stiffness EA only; reports nodal forces only, linear N distribution; no moment diagram from self-weight/line load (loads converted to nodal forces). Cannot deflect transversally → no member buckling effect. |
| `Tension` | Truss (only N) that fails under compression; iterative: solve, remove members with N<0, re-solve until no further failure; may lead to instability. |
| `Compression` | Mirror of Tension (fails under tension). |
| `Buckling` | Truss (only N): unlimited tension, compression limited to Euler critical load Ncr = π²EI/Lcr² (manual names "Euler mode 2", i.e. pinned-pinned, Lcr = L?). Useful to avoid instabilities in 2nd-order/large-deformation runs. |
| `Cable` | Tension only; solved with large-deformation analysis capturing axial and transverse effects (cable chains). |
| `Buckling-Restrained Brace` | Steel core (flat or cruciform) in concrete-filled RHS/CHS; only certain section series with BRB material type; stiffness from core only, self-weight includes casing + fill. |
| `Joist` | US SJI Open Web Steel Joist via "Virtual Joist" equivalent W-section (chord area, effective I, weight); choose series then joist designation; from library. |
| `Definable stiffness` | No section; user stiffness matrix terms via Member Definable Stiffness type (see member_types_misc.md). |
| `Coupling` | Virtual very stiff member; four end-condition combos: rigid-rigid, rigid-hinge, hinge-rigid, hinge-hinge. Same stiffness assumptions as Rigid. |
| `Spring` | No section; requires member length only; axial behaviour from Member Spring type (linear/nonlinear). |
| `Damper` | Spring + damping coefficient (Kelvin-Voigt: spring ‖ dashpot); used by time history analysis. |

Constraints:
- Hinges are blocked for member types with built-in releases (truss, cable, ...).
- Member supports only for Beam and Rigid; member nonlinearities only for Beam, Rigid, Truss, Definable stiffness.
- Result intermediate points not for constant-diagram types (truss, tension, coupling ...).

## Member options (Main tab; each adds a tab)
- **Nodes on member** (segments without splitting).
- **Hinges** at start i / end j (member hinge type).
- **Eccentricities** at start i / end j (member eccentricity type).
- **Support** (member support type, along full length).
- **Transverse stiffeners** (affect warping stiffness; 7-DOF only).
- **Nonlinearity** (member nonlinearity type).
- **Result intermediate points** (table output only; no effect on extremes/diagrams).
- **End modifications** (display only, no analysis effect): extension Δ at start/end (negative = shortening); slope (bevel) angles about local y and z, positive clockwise about positive axis.
- **Deactivate for calculation** — member and its loads ignored in analysis but kept in model.
- **Cost / CO₂ estimation** per member.

## Section tab
- **Section distribution** enum: `Uniform` (default), tapered variants (linear at start/end/both, with internal point k, "offset" variants, saddle/haunch), and glulam beam shapes: curved, pitched cambered (constant height), pitched cambered (variable height?), fish beam. Exact enum → oracle/proto.
- Distances to define the distribution regions (relative or absolute); sections assigned "At start i", "At end j", "At internal point k".
- **Alignment** (for non-uniform): top, centre, bottom edge alignment (3 options).
- Taper rules: start/end sections must be compatible (plausibility check rejects incompatible types); for parametric/RSECTION tapers, corresponding parts must differ in angle < 0.1 rad; RSECTION end section must be a topological copy of the start (no added/removed points/elements). Design only possible if taper renders linearly.
- Glulam beams: "Section I" tab (layout, asymmetric, cantilevers) + "Section II" tab (dimensions, inclinations, curvature radius, grain orientation); sections derived, not entered.
- Single uniform material even for tapered members.

## Member rotation & local axes
- Local x = centroidal axis i→j; y, z (or u, v for unsymmetric) are principal axes; right-handed system.
- Default orientation: y ⟂ x and parallel to global XY plane; z by right-hand rule with its component pointing *in gravity direction* regardless of whether global Z points up or down. Vertical member: y parallel to global Y, z by right-hand rule.
- **Rotation type** enum:
  - `Angle` β — positive rotates y,z clockwise about +x.
  - `Help node` — plane `in x-y` aligns y toward node, `in x-z` aligns z toward node; help node must not lie on the member axis.
  - (TASKLIST mentions "surface" — RFEM only; not in RSTAB manual. Verify.)

## Member sets
- Group members to act as one unit (load placement, LTB, continuous beam design). Created via dialog or context menu on a multi-selection.
- **Type** enum: `Continuous members` (chain end→start, no branching, orderable, reversible), `Group of members` (connected, may branch; limited design since no effective lengths).
- Options: **Discontinuous torsional warping** (7-DOF add-on: warping release at each member end inside the set), **Member transverse stiffeners** (7-DOF, steel or aluminium design add-ons).
- Member list; reverse order button changes set direction.

## Member representatives / member set representatives
- Activated in Model Base Data › Settings and Options. Generated **automatically**, not drawn.
- Member grouping criteria (defaults): material, section, line type, member type, member length. Member-set grouping adds member set type and member orientation.
- A wizard (base data tab) refines criteria. Each representative lists its members; only governing member's results are used in evaluation/printout. Shows assignments, analytical info, summary (total mass). Colour-coded in graphics to spot inconsistent input.

## Implementation notes for Bar
- Tasks: P1-05 nodes (add between-two-points, coordinate types, reference node); P1-06 members/types/sets/rotation; P2-01/P2-08 element formulations; P1-09 plausibility (incompatible taper sections, help node collinear); P11-04 representatives; P6-05 cable; P2-08 tension/compression iteration.
- Gaps: tapered/variable section distributions (element stiffness integration & section interpolation), glulam beam shapes, buckling member type, BRB type, joist type, damper type (dynamics), end modifications (display), deactivate member for calculation, comment tags as selectors.
- Open questions (oracle): rigid/coupling constants exact and whether ℓ-scaling holds in 2D; Buckling member Lcr definition (member length?) and behaviour post-buckling (constant Ncr or failure?); tension-member iteration count limits and re-activation of failed members; truss φx release location; default local-axis rule for members whose x is parallel to gravity in models with Z up; taper interpolation law of I (linear in height vs. linear in I).
