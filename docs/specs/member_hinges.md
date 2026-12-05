# Member Hinges & Nodal Release Types

Source:
- [Member Hinges](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003312)
- [Nodal Release Types](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003594)

Clean-room summary in our own words.

## Scope
- A member hinge limits what is transmitted between a member end and the node. Only at member ends (start i / end j), never mid-span.
- Blocked for member types with intrinsic releases (truss, cable, tension, ...).
- A nodal release type uses the *same* hinge model, applied to the invisible member created by a nodal release (special_objects.md).

## Coordinate system (enum)
- `Local member axes x,y,z` (default).
- `Global X,Y,Z` — optionally as **scissor hinge**.
- `User-defined U,V,W`.
- Scissor hinges only allowed in global/user systems. Nodal release types: local member/line axes (requires reference member number, which must **not** be one of the released objects), global, user-defined.

## Hinge conditions
- 6 components: translations ux, uy, uz; rotations φx, φy, φz.
- **Checkbox semantics: checked = released (motion free), spring constant set to 0.** Unchecked = rigid. (Opposite of supports.)
- Spring constant per component (design values) for semi-rigid hinge; avoid extreme values — use rigid/released instead.
- **Nonlinearity** per component (enum; options depend on DOF):
  - `None`
  - `Fixed if negative N/Vy/Vz/Mt/My/Mz` and `Fixed if positive ...` — the released component becomes rigid for the given sign of internal force. Example: ux hinge "Fixed if positive N" transmits tension, releases compression. In local system the sign refers to member internal forces.
  - `Partial activity` (tab)
  - `Diagram` (tab)
  - `Friction` — four variants: friction on a translational component proportional to one other component or to the resultant of two (e.g. Vy dependent on N, Vz dependent on N, Vy dependent on N and Vz, ...). Exact enum → oracle.
  - `Plastic` — Bilinear, Diagram, FEMA 356 Rigid, FEMA 356 Elastic (not for φx).
  - `Scaffolding diagram` and `Scaffolding | Nφyφz` (coupled ux with φy, φz).

### Partial activity (negative zone and positive zone separately)
- Type enum:
  - `Complete` — fully released.
  - `Fixed from release displacement/rotation` — free (or spring) until a limit deformation, then locks rigid.
  - `Tearing from release force/moment` — transmits up to a limit, then the component fails (transmits nothing).
  - `Yielding from release force/moment` — transmits up to a limit, then force stays constant while deformation grows.
  - `Spring ineffectiveness` — for spring hinges, the spring is inactive in this zone.
- Most types combinable with **slippage** (dead zone before activation).

### Diagram
- Table of (displacement or rotation, force or moment) points; **Symmetric** checkbox (off → separate negative/positive branches); sort ascending; Excel import.
- Diagram start/end behaviour enum:
  - `Tearing` — beyond max, component fully released (no transfer).
  - `Yielding` — beyond max, force capped.
  - `Continuous` — last segment's stiffness extended.
  - `Stop` — deformation capped; beyond limit becomes rigid.

### Friction
- Transferred hinge force limited by μ × (axial or shear force in another direction), or resultant of two. Implement as stick/slip with limit μ|P|.

### Plastic hinge (pushover)
- Options: `Bilinear`, `Diagram`, `FEMA 356 | Rigid`, `FEMA 356 | Elastic`.
- Normalised diagram: F/F_yield vs δ/δ_yield (or φ/φ_yield); **Antimetric** checkbox (off → different negative/positive branches). Example: My/My,yield = 1.27 means failure at 127% of plastic moment.
- Plastic limit forces derived automatically from section properties.
- Member length enters plastic-hinge stiffness; auto from assigned members or **user-defined member length**.
- **Acceptance criteria** (IO, LS, CP — immediate occupancy, life safety, collapse prevention) as limit values of δ/δ_y; preset per FEMA 356 Table 5-5 for FEMA options, editable via "User-defined"; **component type** primary/secondary. Results colour-coded by acceptance range.

### Scaffolding diagram
- Models tube joint with inner spigot: bending transmitted via outer tube contact (depends on compression) and via inner tube stub. Separate diagram tabs for **inner tube** and **outer tube** (diagram options as above). The `Nφyφz` variant couples axial with both bending rotations.

### Scissor hinge
- For crossing continuous members at one node: assign scissor hinge to one member pair; the pair keeps moment continuity between themselves, but only forces (N, V) are exchanged with the other pair.

### Dynamics
- Modal / time-history (linear) analyses ignore hinge nonlinearity, using the linear spring constant; nonlinear effect approximated via initial-state option.

## Implementation notes for Bar
- Linear release & springs: P1-08, P2-02 (static condensation or extra DOFs at member ends). Nonlinear: P6-04. Plastic/FEMA: P6-03, P8-07. Scaffolding: gap. Scissor hinge: needs node-level DOF duplication grouped per member pair → gap/P2-02.
- Open questions (oracle): exact Friction enum and which component is the normal force; hinge-in-global-system transformation for inclined members; whether rotation hinge at both ends of a beam plus no torsion release triggers singularity warning; plastic hinge stiffness formula using member length; how Partial Activity + slippage interacts (order of dead zone and limit); what "Complete" means for a component that also has a spring.
