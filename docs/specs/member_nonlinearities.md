# Member Nonlinearities

Source:
- [Member Nonlinearities](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/003317)
- [Members › Main (tension/compression/buckling/cable types)](https://www.dlubal.com/en/downloads-and-information/documents/online-manuals/rstab-9/004143)

Clean-room summary in our own words.

## Scope
- A member nonlinearity is a type object defining a nonlinear relation between **axial force N and axial deformation ux** of the member.
- Assignable only to member types `Beam`, `Rigid`, `Truss`, `Definable stiffness`. (Tension/compression/buckling/cable members already carry built-in nonlinearity.)

## Type enum
Parameters: slippage ux (gap), tension limit Nt, compression limit Nc.
| Type | Tension side | Compression side |
|---|---|---|
| `Failure under tension` | none (fails) | unlimited |
| `Failure under compression` | unlimited | none |
| `Failure under tension with slippage` | none | carries after gap ux overcome |
| `Failure under compression with slippage` | carries after gap ux | none |
| `Slippage` | carries after gap ux | carries after gap ux |
| `Failure with limit value under tension` (Nt) | up to Nt then member fails | unlimited |
| `Yielding under tension` (Nt) | capped at Nt, deformation continues | unlimited |
| `Failure with limit value under compression` (Nc) | unlimited | up to Nc then fails |
| `Yielding under compression` (Nc) | unlimited | capped at Nc |
| `Cracking` (Nt, Nc) | fails at Nt | fails at Nc |
| `Yielding` (Nt, Nc) | capped at Nt | capped at Nc |

Notes:
- "Fails" = member drops out of stiffness (whole member, as with tension members) — confirm whether only axial stiffness or all stiffness is removed for Beam members.
- Built-in member type analogues: `Tension` (failure under compression), `Compression` (failure under tension), `Buckling` (compression capped/failing at Euler Ncr = π²EI/Lcr²), `Cable` (tension-only with large-deformation analysis).

## Solution behaviour (from member-type description)
- Iterative: solve linear system, check each nonlinear member's N, change state (remove/limit), re-solve until no state changes. Failure may cause a kinematic system → instability error.
- Yielding: force held constant at limit — implement as secant/Newton update with internal axial force cap.
- Slippage: zero stiffness inside ±ux gap.
- Structure modification can deactivate member-type/member nonlinearities globally (test only).

## Implementation notes for Bar
- P2-08 (tension/compression-only iterative), P6-03 (member nonlinearities full set), P6-05 cable. Disable via structure modification: P6-08.
- Open questions (oracle): does a failed Beam member lose bending stiffness too; reactivation rules (can a failed member come back in later iterations?); slippage sign convention (ux in strain units vs length); max iteration count / convergence messages; how buckling member behaves after Ncr (constant force vs failure); interaction with 2nd-order analysis.
