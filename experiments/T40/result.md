# T40 · A path analyzer distinguishes opposite spinor amplitudes

A simulated interferometer sent every unpolarized launch to its plus port with two empty arms. Four pulses about two perpendicular axes in arm A switched every launch to its minus port. In both preparations the complete spin polarization map on each arm was the identity. The paths were balanced, the marker states coincided and the analyzer phase was zero. A prediction made solely from the final pair of spin maps therefore has worst-case absolute probability error at least 0.5 on these two preparations. The complete arm history and a calibrated phase reference distinguish them. [Equal-input comparison](equal_map_witness.csv)

## Detector results

The pulse areas come from T28. Its H and M rows give spinor half-angles π/4 and π/2 when transferred to the specified axes. A symbol such as Mx means a Bloch-vector π rotation about x. Words run from left to right. The complex contrast Γ collects the two measurable fringe quadratures and has magnitude equal to visibility. The values below are rounded.

| Arm operation or control | Initial spin | Γ | P+(0) | P+(π/2) |
|---|---|---:|---:|---:|
| Empty arms | Unpolarized | 1 | 1 | 0.5 |
| 2π x rotation in A | Unpolarized | −1 | 0 | 0.5 |
| 4π x rotation in A | Unpolarized | 1 | 1 | 0.5 |
| Mx My −Mx −My in A | Unpolarized | −1 | 0 | 0.5 |
| Mx My versus My Mx | Partially polarized | −1 | 0 | 0.5 |
| Hx Hy versus Hy Hx | Polarized +z | 0.5+0.5i | 0.75 | 0.25 |
| Hx Hy versus Hy Hx | Partially polarized | 0.5−0.05i | 0.75 | 0.525 |
| Hx Hy versus Hy Hx | Unpolarized | 0.5 | 0.75 | 0.5 |
| Mx My versus My Mx, orthogonal path marks | Polarized +z | 0 | 0.5 | 0.5 |
| Same π turns, marker overlap 0.6 | Polarized +z | −0.6 | 0.2 | 0.5 |

Partial polarization means a Bloch vector (0.2,−0.3,0.4). For the empty unpolarized control, the initial path density gives the full fringe directly. Its zero-phase reading was evaluated explicitly in the equal-input comparison. The primary empty-arm phase scan used +z polarization. [Inputs](cases.csv) · [All 96 primary phase readings](observations.csv)

## Where the sign enters

For the M pulses, the unitaries are X=−iσₓ and Y=−iσᵧ. Pauli anticommutation gives YX=−XY, and the four-pulse commutator equals −I. The two maps on spin density matrices are identical because conjugation by U or −U gives the same density. On two arms, the minus sign changes the relative amplitude. The transferred half-angle rule also gives (−iσₓ)²=−I and (−iσₓ)⁴=I. These identities reproduce the limiting probabilities without numerical propagation.

Choosing the canonical representative of each final spatial rotation predicted P+(0)=1 for the commutator, against the observed 0. The same verdict holds for opposite orders of the π pulses and for both tested spin polarizations. Appending the same z quarter-turn to the two quarter-turn words changed the measured fringe by at most 2.22×10⁻¹⁶. An unread orthogonal path marker removed the interference for the π-pulse order pair. Reducing its distinguishability to overlap 0.6 recovered visibility 0.6. [Full single-arm tomography](spin_tomography.csv) · [Post-interaction joint density matrices](joint_density.csv)

## Verification and interpretation

A quaternion calculation generated the locked predictions. An independent calculation exponentiated complex Pauli matrices, propagated an eight-dimensional path–spin–marker density and evaluated both path projectors. Over the 96 phase settings the greatest port probability discrepancy was 2.22×10⁻¹⁶. The largest discrepancies for the complex contrast and arm tomography were 3.19×10⁻¹⁶ and 4.90×10⁻¹⁶. All 279 checks passed the frozen thresholds, including normalization, positivity and the physics controls. [Checks](checks.csv) · [Frozen protocol](protocol.md) · [Lock hashes](locks.json)

Rauch and colleagues used a perfect-crystal neutron interferometer and a magnetic spin rotation to observe the 4π spinor periodicity. T40 reproduces the sign change in a finite circuit and extends the numerical comparison to ordered rotations, mixed inputs and tunable path records. It supplies the SU(2) spin law, the axis calibration, pulse areas and relative phase stability. A separate π phase bias in one arm would exchange the ports as well. The simulated detector alone cannot identify the physical source of that phase, establish particle statistics or supply a duration for a pulse. [Rauch et al., Physics Letters A 54, 425–427 (1975)](https://doi.org/10.1016/0375-9601(75)90798-7)
