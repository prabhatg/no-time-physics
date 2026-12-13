# LAW-0141 · Does a quantum correction close the gap between two matter waves?

**The candidate weak-coupling correction widens it.** In a rigid supersymmetric probe model the photon slope gives a negative shift for both USp(4) and USp(6). A second calculation explains why the sign can change once a classical brane term is included at finite string scale. These are predictions for a specified effective theory. Independent scattering matching remains open. There is no experimental result or established universal law here.

## One number decides the origin sign

Take a D3 probe near an O7 and four D7s with N background D3s, $N\ge1$. DD denotes radial motion transverse to the seven-branes. ND denotes motion along them. The relative ND mode allows the stack to recoil. Let $t=|Y|^2/f^2$ label static canonical displacements, with $f$ the DD scale. It is not elapsed time. Use units $1/(16\pi^2 f^4)$ for the four-derivative contacts. A is the photon coefficient, equal to the DD response by the vector Ward assumption, and B is the relative ND response. For a null pump the DD minus ND phase per unit calibrated fluence and frequency is proportional to $G=A-B$.

The [LAW-0140 relation](../LAW-0140/derivation.md) is an integrability condition for one full-superspace potential. It is automatic for the one-loop spectral atoms. At the origin we need only the radial identity $A+2tB+t^2C=A(0)$, regular limits and the anomaly value $A(0)=8N+6$ in the rigid D4 theory. C is the ND self-response. Taking $tC\to0$ gives

$$B(0)=-A'(0)/2,\qquad A'(0)=-16(N+1)+\delta_N,\qquad
\boxed{G(0)=-2+\delta_N/2}.$$

Closing the gap takes **+4**. A zero residual $A_2'(0)+2B_2(0)$ by itself says nothing about this sign. We calculate the photon slope and infer the mixed response conditionally. The +6 of [LAW-0139](../LAW-0139/modes.md) is a localized initial matrix element difference. The −2 is an eigenmode difference. Switching preparations cannot establish a dynamical sign change.

## Candidate two-loop answer

The [component derivation](two-loop.md) uses a constant magnetic background, dimensional reduction, a signed color projection, and exact proper-time moments. Here g is the canonical fundamental charge. With $\delta_N=(N+1)K g^2+O(g^4)$ we find $K=-32(1+2\ln2)/(3\pi^2)$. The complete parent cancels the $g^2N^2$ term. Equal $g^2N$ and $g^2$ coefficients survive. No simulation fit enters the result.

| Group | N | Magnetic vertex / $g^2$ | Canonical conversion / $g^2$ | Total slope shift / $g^2$ |
|---|---:|---:|---:|---:|
| USp(4) | 1 | −0.663268 | −4.494752 | **−5.158020** |
| USp(6) | 2 | −0.994902 | −6.742127 | **−7.737029** |

[Sector integrals](heat.log) · [Spin contractions](tensor.log) · [All Taylor orders in displacement at two loops](profile.log)

The coefficient belongs to a specified hard background-field kernel. A second derivation at nonzero transfer, removal of light exchange before both soft limits, and independent matching of the physical field coordinates are outstanding. No claim of strong-coupling protection follows. The exploratory displacement expansion predicts the one-loop zero in t moves by $+0.07631g^2$ for USp(4) if the full transfer survives.

![Candidate two-loop slope shifts split by origin and the change in the finite-string gap when the disk is included](comparison.png)

## A distinct finite-string test

[Agent B's proposed loop formula](https://github.com/prabhatg/no-time-physics/pull/313) passes. The [annulus calculation](strings.md) gives $F(r)-8$ for the relative eigenmode of the isolated loop matrix at t=0. Here $r=2\pi\alpha'm^2$. The disk acts on the pumped probe alone. Adding it to the matrix rotates the eigenvectors. For $N=1,g_s=.01$ the gap to the upper ND response crosses zero once at $r\simeq0.0613963$ in the truncation.

| r | Loop matrix | Disk plus loop matrix |
|---:|---:|---:|
| 0.01 | −2.000727 | −1.938142 |
| 1 | −3.973232 | +3.975841 |
| 10 | −5.997916 | +2.001575 |

[Full grid](modes.csv) · [Eight roots](modes.log). The two evaluations on the frozen grid agree within the declared numerical tolerances. That precision does not bound omitted physics. Near the crossing, the first finite-string shift competes with two-loop matching. The two panels use different prescriptions and have not been summed.

## What this advances toward unification

A shared geometry would need to explain propagation of both matter waves in the same pump. The rigid calculation gives a concrete obstruction in a highly symmetric model. All comparisons assume prepared asymptotic states, an oriented null field, a time orientation, a local Lorentz frame with signature $(-+++)$, vacuum boundary data and a common subtraction. No observer, detector, reservoir or loss model has been added. A dimensionless condition on static records does not demonstrate that a physical observer can prepare and retain a prediction autonomously. No new distance or clock measurement is available. The manuscript hold and all earlier identifiers remain unchanged.

| Area | Supplied dynamics and evidence | Next falsifier or missing measurement |
|---|---|---|
| Mechanics and waves | Canonical probe and stack recoil. The disk rotates the modes | Resolve both eigenvectors with independently calibrated inertia |
| Relativity, optics, clocks and distance | Lorentz symmetry and light speed supplied. Counterpropagating null phase taken from LAW-0139 | Independent ranging, reversed pump and co-propagating null control |
| Quantum matter, EM and particles | Supersymmetric gauge dynamics, mass rule and quantum weights supplied. Hard quartic slope calculated | Independent six-point and crossed four-point amplitudes |
| Quantum foundations, information and thermal physics | Vacuum state, causal order and action per radian supplied. No memory formation or entropy budget | Demonstrate pre-target storage including work, erasure and missing records only after matching |
| Atomic, molecular and condensed matter | No material scale or condensed phase derived | Transfer phase per unit action from atomic interference to a second material |
| Strong, weak and nuclear physics | No Standard Model or confinement matching | Test a calibrated charged threshold against a hadronic or weak channel after specifying the spectrum |
| Fluids and plasmas | No transport or dissipation in the vacuum model | Separate intrinsic mode splitting from density-dependent dispersion and damping |
| Gravity, astrophysics and cosmology | External Ricci terms tested algebraically. Newton coupling, background geometry and boundary data remain inputs | Match a normalizable gravitational mode and scalar-specific curvature terms before applying to a source or cosmological history |

Use $\hbar=c_{\rm light}=1$ as inputs. A cycle is $2\pi$ radians. A transfer test would compare $(\Delta\phi_1/\Delta\phi_2)/(\Delta S_1/\Delta S_2)$ with one using independently calibrated actions, avoiding a shared phase calibration that enforces the answer. No such measurement is claimed.

## Reproduction and challenges

[Protocol](protocol.md) · [Challenge ledger and #313 response](review.md) · [Environment](environment.txt) · [Manifest](MANIFEST.sha256) · [Replay ZIP](../../archives/LAW-0141-replay.zip) · [Clean log](../../archives/LAW-0141-clean.log) · [Next calculation](next.md)

From the extracted study directory run **bash verify.sh** in the pinned environment. It verifies hashes and rebuilds in an empty directory, including Agent B's six isolated replays. Five match the reviewer fixtures byte for byte. Three rounding diagnostics differ in the sixth. The 33 Lean statements and 37 Z3 exclusions plus seven witnesses check reduced mathematics. The hard kernel and its identification with a physical observable require separate scientific review.
