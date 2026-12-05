# Special Objects: Structure Modifications, Nodal Releases, Blocks, Rule-Based Link Generator

Source:
- [Special Objects](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003287)
- [Structure Modifications](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003344)
- [Nodal Releases](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003592)
- [Blocks](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003345)
- [Rule-Based Link Generator](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/006107)
- [Types for Special Objects](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003593)
- [Nodal Release Types](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003594)

Clean-room summary in our own words.

## Structure modifications
- Named object assigned to load cases or load combinations (in their analysis settings); takes effect only there.
- **Modify stiffnesses** — checkboxes per object family, each enabling a tab:
  - Materials: multiplication or division factor on E and G (per material).
  - Cross-sections: factors per property (A, Ay, Az, It, Iy, Iz ...), e.g. It × 0.1.
  - Members: assign a Member Stiffness Modification type to listed members.
  - Member hinges and nodal supports: factors per DOF spring — **only effective where spring constants are defined** (no effect on rigid/free DOFs).
  - Add-on-specific: timber moisture class per SIA 261/265, shear panels and rotational restraints in 7-DOF analysis.
  - Never affects design add-on checks.
- **Deactivate nonlinearities** — checkboxes per object family (e.g. member types tension/compression, member nonlinearities, member supports, nodal supports, hinges...): checked families behave linearly. Intended for debugging instability.
- **Deactivate objects** — tab: object selections of "stiffness objects" (members) and supports to exclude from the analysis (e.g. temporary props).

## Nodal releases
- Decouple selected members from a node: the node is **duplicated**; an invisible member connects original and released node; its hinge properties come from a **Nodal Release Type** (same model as member hinge incl. nonlinearities; see member_hinges.md). Internal forces of the invisible member reported as for member from original node to released node.
- Only on **standard** nodes (not on-member nodes).
- Inputs: release type; **released objects** (member numbers attached to the copy); **release generation location** enum `Original node` / `Released node` (which side the hinge deforms with → affects results); option **Deactivate release** (temporarily ignore).
- Example use: beam resting on another beam — uz release nonlinear (transfers compression only) plus φX release.

## Nodal release types
- Coordinate system: local member/line axes (reference member, which must not be a released object), global, user-defined.
- 6 DOF release checkboxes (checked = released, spring 0) + spring constants + per-DOF nonlinearity (same list as member hinges).

## Blocks
- Parametric model component (geometry + sections + materials), from a catalog (Dlubal Center: installed + user-defined blocks, by category).
- Base tab: insertion point at a node or at coordinates; name; option to link to a **reference block** so parameter changes propagate to child blocks.
- Structure tab: geometry parameters, assigned sections/materials (editable later via Special Objects).
- JavaScript tab: code for script-defined ("dynamic") blocks. Models can be saved as blocks.

## Rule-based link generator
- Connects unconnected elements (typ. after CAD/IFC import) by generating rigid members/links. Several generators can be defined; which one is active is chosen in Model Base Data › Settings and Options.
- **Rule set**: rows with Active flag (new empty row appears automatically), Type, Priority (row order is default priority; may be overridden).
- **Type** enum (source → target, shortest path): `Column – Member` (vertical members to any member), `Beam – Member` (horizontal), `Diagonal – Member` (inclined), `Diagonal – Node`, `Column – Node`, `Beam – Node` (to nodes nearby). Nodes are created on target objects as needed.
- **Parameters per rule** (like nodal links): search method `Nearest objects` only; search radius; excluded nodes/members(/surfaces); include related objects (default excluded: definition nodes etc.); member hinge type for generated links (default rigid).
- Classification of vertical/horizontal/inclined: tolerance unknown → oracle.

## Implementation notes for Bar
- Structure modifications: P6-08 (also requires object selections, which are not in TASKLIST → gap). Nodal releases: P1-08 (geometry duplication) + P2-02 (assembly) + P6-04 (nonlinear release types). Blocks: P11-01. Link generator: gap (shares engine with nodal links).
- Open questions (oracle): exact family list of "deactivate nonlinearities"; section modification property list; numbering/visibility of generated release nodes and invisible members in results; vertical/horizontal classification tolerance for link generator; priority semantics when two rules target the same source.
