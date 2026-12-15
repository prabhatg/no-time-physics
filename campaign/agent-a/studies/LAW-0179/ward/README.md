# Static charge, transport and a battery that actually participates

**Conditional success.** In the harmonic model the charged rings fix the long-range electrostatic coefficient that the transverse inertia predicts. They do not select how the apparatus moves an endpoint. A finite-range rival agrees on the static force, all closed impulses and elementary mean work. Two parallel steps on each of two opposite paths cost **6 versus 5.3663097** in the supplied J units.

Internal physical audit. I received the parent Hamiltonian, canonical convention and previous checkpoint, and wrote the [static and transport test](probe.py) independently. The [prescore protocol](protocol.md) preceded those scores. The [paired experiment](extension.md) was added after seeing the first results and the parent's reduced modal implementation, using a different full-corner matrix calculation. This is synthetic response theory with no laboratory observations.

## Why the static force agrees

Write d for the oriented vertex gradient, C for copying vertices to every incident ring followed by subtraction of the ring mean, and Lf for the block cycle Laplacian. The parent B maps ring corners to successive differences and R extracts oriented edges. Then $BC=Rd$, $R^†R=4N I$. Under $θ→θ+Cα$, the eliminated connection $A_* = R^† B θ/(4N)$ shifts by $dα$. Thus $C^† n$ generates these transformations and commutes with the ring Hamiltonian. To impose local Gauss neutrality include external charge $q_{ext}$ and require $C^† n+q_{ext}=0$. The ring coordinates have zero mean on each cycle. The external charge sums to zero on the torus. The charge sector $ρ=-q_{ext}$ is imposed, with no dynamical charged population inferred from it.

The minimum over $C^† n=ρ$ uses
$$
 S=C^† L_f^+ C,\qquad n_*=L_f^+ C S^+ ρ,\qquad E_{min}=Jρ^† S^+ρ.
$$
Indeed any allowed increment has zero cross term against $L_f n_*$, and the phase cost is separately nonnegative with zero attainable. Shifting momenta by this minimum leaves all charge-neutral oscillator frequencies unchanged. The same expression is therefore the ground energy difference. This is a comparison of separately prepared sectors, not a fast protocol for attaining the minimum.

On a ring the inverse on the mean-free subspace has circulant first row $(5,-1,-3,-1)/16$. Each side is shared by four faces and each diagonal by one. For $x_i=4\sin^2(k_i/2)$, the Fourier symbol is
$$
 S(k)/N=s(k)=\tfrac14\sum_i x_i+\tfrac{3}{4}\sum_{i<j}(1-\cos k_i\cos k_j)
 =\sum_i x_i-\tfrac{3}{16}\sum_{i<j}x_i x_j .
$$
On the entire band $\sum x_i/4≤s≤\sum x_i$. The unique zero is uniform. The leading small-k term is $|k|^2$. In the effective Lagrangian obtained by eliminating n the temporal term is $(\dot θ-Ca_0)^† L_f^+(\dot θ-Ca_0)/(4J)$. The scalar potential kernel at zero frequency is therefore $S/(2J)$. Its small-k electric coefficient $N/(2J)$ equals the parent transverse inertia. With supplied primal units and magnetic stiffness NJ/8 this gives speed J/2. This comparison uses the same J and state, with no extra force constant.

For opposite unit charges separated by r the excess is $2J[G(0)-G(r)]/N$ with G the inverse Fourier transform of $1/s$ excluding zero. On the infinite array the leading separation-dependent term is $-J/(2πN|r|)$ by the Coulomb singularity. Thus for well-separated charges much closer than the periodic size, $E(2r)-E(r)$ should approach $J/(4πN|r|)$. [Full static records](probe.log) include a direct side-five assembled inverse and larger Fourier sums. The table gives ratios to this prediction at J=N=1.

| Displacement | Side 16 | Side 64 | Side 256 | Side 256, screened |
|---|---:|---:|---:|---:|
| (4,0,0) | .69714 | .99276 | .99587 | .24366 |
| (5,0,0) | .25458 | .99109 | .99726 | .15310 |
| (3,4,0) | .67578 | .99505 | 1.00091 | .15542 |

Side 16 includes strong finite-size effects and wrapping. All three large-volume 5% gates pass. The screened column adds 1/4 to s, preserving the gradient coefficient. It is a phenomenological control requiring extra compressible degrees of freedom or a changed constraint. Gauge-invariant dynamical plasma screening has not been calculated.

## What an open impulse must change

The insertion $W(j)=\exp(i j^† A_*)$ shifts n by $u=B^†Rj/(4N)$. Exactly $C^†u=d^†j$. In this orientation a unit edge creates positive ring charge at its head and negative at its tail. The source or battery must change by $-d^†j$. Assigning opposite charges to one actuator state and using W in the transition preserves Gauss at every vertex. An open path acting on ring matter alone fails. In the ground state the excess work is $J u^† L_f u$. One edge contributes four copies per N of the cycle difference norm 6 divided by $(4N)^2$. Turning a corner on the same square replaces two costs 6 by a single cost 4. An immediate reverse undoes the translation. A complete square cancels on its own face and leaves twelve neighbors at cost 6 each.

**Microscopic failure.** The site occupation inferred from the linearized shift reaches $1/4-e/(4N)$ for a single directed hop. At N=1 charge one reaches the phase-coordinate singularity and charge two predicts a negative occupation. At larger N the mean may be admissible, but a nonzero constant shift of a bounded number operator cannot be unitary on its entire spectrum. A physical number transfer with occupation-dependent matrix elements changes the calculation. No independent mass, recoil energy or velocity for a mobile source follows.

**Fixed-harmonic correction.** A single directed segment has nonzero total current. It shifts the uniform momentum, excluded by the parent. Its unprojected numbers in [probe.log](probe.log) are costs per route before harmonic restriction. To preserve fixed harmonics, take two routes of opposite orientation by negating the translated current eight cells away along z on side 16. Their signed totals vanish. Their instantaneous work adds because the shift supports are disjoint. Use the paired numbers below for a test within the fixed sector. This asks for a correlated external actuator across two locations. The same values arise per route on an infinite lattice as the harmonic weight of a fixed path vanishes.

**Rival.** At N=1 write $H_C=C^†C$, $L_v=d^†d$ and $K=L_f C H_C-4C L_v$. Since $C^† L_f C=4 L_v$ and the two vertex convolutions commute, $C^†K=0$. Replace u by $u+λK d^†j$. This allowed source preserves every closed insertion and changes no free Hamiltonian. The nontrivial root λ=−33/2752 of the one-edge work equality is fixed before the other paths. It adds a local neutral cloud at the endpoints. A complete measurement of the launch cloud or even the elementary work variance provides more calibration than this rival matches.

## Autonomous two-state source, extended control

Let $H_0$ be the neutral ring Hamiltonian with vacuum energy removed, $H_1$ the final charge sector with the **same** subtraction, and let the prepared actuator release b units when it hops. Its two orthogonal states incorporate the compensating charge distributions as well as the energy levels. Supply a real contact g and use
$$
 H_{tot}=\begin{pmatrix}H_0&gW^†\\gW&H_1-b\end{pmatrix}.
$$
This constant Hamiltonian conserves the joint Gauss operator and total energy. From the neutral ground and ready actuator, the ring energy change plus interaction energy equals $b P_{hop}(t)$. A nonzero interaction term cannot be discarded. A projective readout or switching off the interaction can itself supply work. This is an autonomous coupling with an externally chosen observation time, not a free exact kick. Its two states model actual energy exchange but have no recoil coordinate. A local construction of the extended hopping operator remains open.

For the prepared sector-changing vector $v=W|0⟩$ define $m=⟨H_1⟩_v$, $V=\operatorname{Var}_v H_1$ and F=$H_1-b$. The hopped vector through cubic order is $-igt v-gt^2 Fv/2+igt^3(F^2+g^2)v/6$. The probability per preparation is
$$
 P_{hop}(t)=g^2 t^2-\frac{g^2t^4}{12}\left[4g^2+V+(m-b)^2\right]+O(t^6).
$$
The matrices can be chosen real in the momentum representation, making the probability even. The other outcome has probability $1-P_{hop}$ with no postselection. At small t scanning the battery release for least quartic suppression measures m independently of optical phases. Precision requires a time reference and control of extrapolation, g and b. No finite-time measurement precision is assumed. The gap between paired two-step predictions requires absolute error less than .316845 in J units if calibrated without other errors.

The [paired evaluator](paired.py) uses the four-corner canonical transform $θ=(2J L_f)^{1/2} q$. In the normal modes the squared shifted momentum divided by two gives each contribution to m. The zero-frequency piece equals the constrained minimum computed independently using s. Nonzero oscillators are displaced vacua with variance equal to mode frequency times their respective contributions to m. The [full records](paired.log) check the floor, total and quartic coefficient, with all other parameters fixed.

| Opposite paths, N=1 | Minimum | Mean | Rival mean | Variance | Rival variance |
|---|---:|---:|---:|---:|---:|
| One step | 1.04140 | 3 | 3 | 4.67149 | 4.57423 |
| Two straight | 1.16506 | 6 | 5.36631 | 10.93428 | 9.21055 |
| Two bent | 1.08199 | 5 | 5.00973 | 9.05539 | 8.91606 |
| Three straight | 1.21543 | 9 | 8.35596 | 17.19780 | 15.45411 |
| Square | 0 | 9 | 9 | 21.55536 | 21.55536 |
| Immediate reverse | 0 | 0 | 0 | 0 | 0 |

Use `bash replay.sh` with the parent dependencies. [Lean](Ward.lean) checks nine cleared scalar identities and implications. [Z3](guards.py) checks ten exclusions and two satisfiable examples. The witnesses include saturation at the corner and two equal-probability energy pairs (1,5) and (2,4) with identical means but different variances. The proofs do not certify the analytic force limit, oscillator quantization or the physical implementation of the actuator.
