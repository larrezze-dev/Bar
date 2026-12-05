# Nodal Supports & Nodal Links

Source:
- [Nodal Supports](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003271)
- [Nodal Links](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/005987)
- [Types for Nodes](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003288)

Clean-room summary in our own words.

## Nodal support – basics
- Type object assigned to nodes. A supported node must restrain ≥1 DOF (fixed or spring) and must belong to a member.
- Warn about double hinges (support release + member hinge on same DOF → mechanism).
- Imposed nodal deformations only allowed on nodes supported in that DOF.
- Predefined presets: `Pinned`, `Fixed`, `Roller`, `Roller in X'`, `Roller in Y'` (exact DOF patterns → oracle; likely pinned = ux,uy,uz fixed; roller = uz only; roller in X' = free in X').
- Graphic symbol shows restrained DOFs; nonlinear supports drawn in a different colour.

## Main tab
- **Coordinate system**: local support system default parallel to global; or user-defined coordinate system; or **Specific direction** (option tab).
- **Support conditions**: translational uX', uY', uZ' and rotational φX', φY', φZ'.
  - **Checkbox semantics: checked = DOF blocked (rigid).** Unchecked → spring constant (0 = free; >0 = elastic, design value).
- **Nonlinearity per component** (list depends on DOF):
  - `None`
  - `Failure if support force/moment negative` / `... positive` — that component alone drops out when the force acting *on the support* (not the reaction) has the forbidden sign; other components remain. Sign from global axes (e.g. Z down → self-weight gives positive PZ).
  - `Failure all if negative/positive` — whole support fails once that component would be ineffective.
  - `Partial activity`, `Diagram`, `Stiffness diagram` (rotational), `Friction` (4 variants, translational), `Scaffolding hinge` (φX & φY jointly).
- **Options**: Specific direction; Stiffness via fictitious column.

## Specific direction
- Direction type enum: rotation about X′, Y′, Z′ (sequence of angles); directed to one node; directed to two nodes; parallel to member. Object pick graphically.
- Reactions evaluable in global or local support system.

## Stiffness via fictitious column (recommended for point supports in 2D models)
- Elastic support whose springs are computed from an unmodelled column below/above.
- Inputs: column head shape rectangular or circular (dimensions, optional rotation); column height; column section ("same as head" or library/custom section) and material; head and base conditions each `Pinned`, `Semi-rigid` (restraint degree in % at base), `Rigid`; consider shear stiffness (default on).
- Output: list of derived translational/rotational springs, transferred to Main tab.
- Formulas to derive (classical column stiffness): axial EA/h, lateral 3EI/h³ or 12EI/h³ depending on end fixity (with shear correction), rotational 3EI/h or 4EI/h etc. → verify with oracle.

## Partial activity (per zone: negative / positive)
- Type enum:
  - `Complete` — fully effective.
  - `Fixed from support displacement/rotation` — spring effective up to a limit deformation, then rigid.
  - `Tearing from support force/moment` — effective up to a limit force, then fails.
  - `Yielding from support force/moment` — force capped, deformation continues.
  - `Failure` — component not effective in this zone.
- Most combinable with **slippage** (effective only after a gap displacement/rotation).

## Diagram (force–deformation)
- Points (displacement/rotation → force/moment); Symmetric checkbox; sort; Excel import.
- Start/end behaviour: `Tearing` (fail beyond max), `Yielding` (cap), `Continuous` (extend last stiffness), `Stop` (beyond deformation limit rigid).

## Stiffness diagram (rotational supports)
- Spring constant as a function of a support-force component chosen in "Stiffness dependent on": PX, PY, PZ or resultant |P|.
- Table (force → spring); Symmetric; start/end: `Tearing`, `Yielding`, `Continuous` (no Stop).

## Friction (translational components)
- Four variants: support force in a direction limited to μ × compressive force in another direction, or μ × resultant of two simultaneous support forces (e.g. friction in X dependent on Z, in Y dependent on Z, in X&Y dependent on Z combined, ...). Relation P_support = μ · P_normal.
- If horizontal demand exceeds μ·N, the model can become unstable (no other restraint) → solver should report.

## Scaffolding hinge
- For rotational φX and φY together; M–φ working diagram (scaffold base jack behaviour).

## Dynamics
- Modal and (linear) time history ignore support nonlinearities, using linear spring constants; nonlinear behaviour approximated via initial-state settings.

## Nodal links (node option "Link to nearby objects")
- Purpose: automatically connect free nodes to the nearest node or member within a radius by generating **rigid-type members** (e.g. IFC imports, mast attachments).
- Assigned to: list of origin nodes.
- **Allow linking to**: checkboxes `Nodes`, `Members`.
- **Search condition**: nearest object (smallest distance) within radius.
- **Parameter**: search radius r.
- **Connection type**: rigid by default; optional member hinge type at start and end of generated member.
- Generated member direction: always from origin node to the found object (on a member: presumably creates a node on that member).
- Options: **Exclude objects** (tab with node/member lists, import from object selections; origin nodes are excluded automatically); **Include related objects** (by default definition nodes of members etc. are skipped; check to include).

## Implementation notes for Bar
- Linear supports & springs, local/specific direction: P1-08, P2-02. Imposed deformations: P2-05. Nonlinear (failure, partial activity, diagram, friction): P6-04; tension/failure iteration loop shared with P2-08.
- Gaps: stiffness via fictitious column; stiffness diagram (force-dependent spring); scaffolding hinge; nodal links (generation logic + rigid member creation).
- Open questions (oracle): exact preset DOF patterns; friction variant enum names; behaviour of "Failure all"; whether failed supports can re-engage in later iterations; fictitious column formulas; whether nodal link to a member splits it or creates an on-member node.
