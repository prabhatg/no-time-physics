# A moving charge leaves part of its energy in vibrations

**Within the harmonic model**, the elementary move at unit charge retains an elastic amplitude of .753418 on side 64. The speed .376709 obtained by keeping only neighboring ground clouds is a projected matrix element. It does not give the interacting band dispersion at hopping J/4. An independent dynamical check on a single active bond finds a nonzero probability of leaving a vibration behind. There is a different charge coupling with the same static force, all closed insertions and every open string mean work. Its vibrational output distinguishes it.

Internal physical review. The [frozen design](protocol.md) used the common model, the proposed spin hopping and [prior static work](../../LAW-0179/ward/README.md). The eigenproblem was implemented independently using twelve corners and nine mean-free coordinates. The parent six-mode approach to the earlier study was known. The new overlap scores were compared after computation. The order, orientation, J, ℏ, initial ground preparation, uniform compensator and Hamiltonian observation time are supplied. J=ℏ=1 throughout the computations.

## Gauss changes and cloud overlap

Use B for successive ring differences, R for restricting links to oriented sides, C for copying vertex phases minus each face mean, d for the vertex gradient, and $L_f=B^†B$. At N=1 the eliminated connection is $A_*=R^†Bθ/4$, $BC=Rd$ and $R^†R=4I$. The sector of a defect at x has ring charge $C^†n=e(δ_x-1/V)$ with V sites. The opposite source plus background has charge $-e(δ_x-1/V)$. This fixes the sign convention for the positive Wilson exponent. Reversing both charges leaves the probabilities invariant.

Take a link current j from x to y and remove its spatially constant component on each axis, yielding j₀. The unitary $W=\exp(i e j₀^† A_*)$ shifts the ring momenta by $u=e B^†Rj₀/4$. Its divergence $C^†u=e(δ_y-δ_x)$ exactly cancels the change in source charge. Thus $iJσ_i |y⟩⟨x| W/4$ and its adjoint preserve the total Gauss law. This is a move between charge sectors, not the overlap of two orthogonal charge states without the connecting operator. The subtraction implements the fixed harmonic constraint. It spreads a small compensating current over the torus.

Write $A=(2L_f)^{1/2}$, $θ=Aq$, $p=An$ on the mean-free subspace. Then the squared-frequency matrix is
$$
 M=\tfrac12 A B^† (I-RR^†/4) B A.
$$
The Gauss direction has zero frequency. Its momentum component fixes the static ground of each charge sector by orthogonal minimization. A ring translation takes the static ground energy at x to the identical value at y. Thus the work above ground for the mobile move is the squared kick in **positive modes only**, divided by two. If $f_a$ is the corresponding component of $Au$, the coherent state in the translated sector has
$$
 μ_a=|f_a|^2/(2ω_a),\quad
 Z_{amp}=\exp(-\tfrac12\sum_a μ_a),\quad
 m=\sum_a ω_aμ_a,\quad
 \operatorname{Var}(H)=\sum_a ω_a^2 μ_a.
$$
The zero-mode cost of the *difference* is subtracted from the bare quadratic work. It is not an extra energy released during a physical hop. The projected nearest-neighbor Hamiltonian has bare matrix element multiplied by $Z_{amp}$. This projection discards all other oscillator channels and the higher internal orbitals.

**Infrared check.** In each nonzero momentum block let E be the space of side gradients, U=R/2 the isometry from links, and F the isometry for normalized circulations (four amplitudes 1/2). Then $F^†U$ is curl divided by four, with singular values $|d(k)|/4$ twice and zero. Since $P_E=I-FF^†$, $U^†P_EU$ has eigenvalues 1 and $1-|d(k)|^2/16$ twice. Consequently $P_E(I-UU^†)P_E$ on E has positive minimum $|d(k)|^2/16$. The map $BA/\sqrt2$ onto E has singular values 2 and 4. Comparing the output Gram operators gives $ω≥|d(k)|/2$ on positive modes. The per-block kick before volume normalization is bounded, so the exponent is bounded near zero by an integrable constant times $1/|k|$ in three dimensions. Away from zero the positive-mode quadratic form varies continuously. The omitted central cell and its neighboring lattice sum have vanishing integrated weight under refinement in k. The overlap therefore stays finite and nonzero in the large-volume limit at fixed charge, though repeated motion can still produce infrared singularities.

## Independent matrices and a matched rival

[Implementation](spectral.py) · [scores](spectral.log). In centered side coordinates each face in plane i,j has two side-difference channels and one alternating channel. Up to a diagonal phase in the latter, its kick map Q= $AB^†R/4$ has three rows acting on edge amplitudes v,
$$
 \cos(k_j/2)v_i,\qquad \cos(k_i/2)v_j,\qquad
 \sqrt2[\sin(k_j/2)v_i+\sin(k_i/2)v_j].
$$
The corresponding bare squared frequencies are 4,4,16. Subtract $2QQ^†$ on the full nine coordinates. Reflection multiplicity is used for scalar spectral sums. A second construction forms the full complex R for all momenta and the twelve-corner matrix M. The four scalar moments agree to 1e−8 on sides 8 and 16. The static component also agrees pointwise with $|d_i|^2/s(k)$ in [the static notation](../../LAW-0179/ward/README.md) for unit charge. Joint scores in J units and squared J units are

| Side | Elastic amplitude | Elastic probability | Mean | Variance |
|---:|---:|---:|---:|---:|
| 8 | .756870 | .572852 | .977727 | 2.335565 |
| 16 | .754246 | .568887 | .978850 | 2.335691 |
| 32 | .753584 | .567889 | .978992 | 2.335699 |
| 64 | .753418 | .567638 | .979009 | 2.335700 |

**Rival with more control.** At each k split the kick into three orthogonal pieces. Keep the static projection and projection onto the image of divergence-free currents. They are orthogonal by Gauss. The remaining map h vanishes on every transverse input and hence has rank at most one. Send its range isometrically to a frequency-two direction D orthogonal to every column of Q. To find D choose two of the six frequency-two rows that use the same link component and cancel their coefficients, or take a zero row. This vector is also perpendicular to the static mode. Choose conjugate maps at opposite momenta, using a real basis at self-conjugate momenta. Either sign of the replacement gives exactly the same spectral sums because D is an eigenvector orthogonal to Q. The code therefore uses positive norm for the one representative input in each block. For general inputs the signed or complex coefficient must be linear in the longitudinal current, not its absolute value.

The map preserves the norm of **every** kick, all cross terms by polarization, every divergence and all closed kicks. It agrees on the mean sudden work in arbitrary translated static ground sectors, including the previous paired two-step cost 6 on side 16. It also leaves the free state and static forces unchanged. It is spatially extended and is not required to preserve all point symmetries or one-hop variances. On side 64 it yields .738400 amplitude and 2.099977 variance. One work variance or a sufficiently sensitive inelastic measurement can distinguish it. This freedom goes beyond the specified local Wilson operator, and does not imply that operator is mathematically ambiguous once postulated.

## Delayed motion without freezing the field

[Time calculation](dimer.py) · [all charges and times](dimer.log). Open only one projected x bond at g=J/4. Use the left ground cloud, any spin, and sum both spin outputs. Closing all other bonds, initializing and observing are apparatus operations. The coupling is an off-diagonal g times a unitary including $iσ_x$. The interaction-picture Dyson expansion reaches the right only at odd orders. Its first-order right probability is
$$
 P_1=2g^2\int_0^t(t-s)\Re\exp\left[\sum_a μ_a(e^{-iω_as}-1)\right] ds.
$$
The elastic part is $(gt Z_{amp})^2$, with all other right vibrations contributing the difference. For total, elastic and inelastic projections separately, the exact amplitude norm is within $\sinh(gt)-gt$ of the corresponding first-order norm by summing absolute odd orders from three onward. The intervals below use this bound and are rounded out. They are conditional on the floating-point mode inputs. Every preparation contributes, with left probability one minus total right probability. No timing postselection, retries or revocations enter the calculation.

| L=16, Jt=1 | Right probability | Right and vibrationally excited |
|---|---:|---:|
| Wilson | [.05162, .05403] | [.016581, .017955] |
| Matched rival | [.05181, .05422] | [.018144, .019579] |

Only the inelastic intervals separate. The claimed gap assumes absolute systematic errors below half the gap, enough repetitions and measurement of the full charged vibration subspace. These projections are not local site clicks alone. At Jt=2 the Wilson upper bound .20024 is below the uncharged .22985. At Jt=4 the bounds are too broad to settle the ordering. For zero charge the exact total is $\sin^2(gt)$ and the inelastic probability vanishes. For g=0 there is no hop. Reversing e preserves all the dimer probabilities. Exact reversal by the full inverse restores the initial vector, whereas tracing vibrations or reversing just the spin need not. The inverse is a control assumption, not a predicted spontaneous return.

For quadrature use a 640-node Gauss–Legendre rule checked against 96 nodes to 1e−11. The total Poisson mean is below three over the tested charges. Multiplicity above 35 has probability below 1e−24. Below that cutoff, frequency at most 140 and t at most four give a centered Taylor phase argument at most 280. Degree 1278 before multiplication by the linear weight leaves error at most $280^{1279}/1279!$ for a unit exponential. Positive weights bound the integrated remainder, and the weighted polynomial is integrated exactly in ideal arithmetic. Amplitude comparisons include 1e−10 numerical padding, not a machine rounding certificate.

**Work ledger.** The static energies are equal. Immediately activating the coupling has zero mean work in the left-only preparation. During the evolution the increase of free vibrational energy equals minus the interaction expectation and is bounded by g. A sudden decoupling or an unread site projection must supply that increase on average. The shift work m above belongs to a compulsory insertion, not to every run of the autonomous dimer. The finite single-occupation translation obstruction of [LAW-0179](../../LAW-0179/ward/README.md) remains. No quantized battery, support recoil or gravitational tensor follows from this controlled test.

Run `bash replay.sh` with the parent environment. [Lean](Shift.lean) checks nine elementary integer implications. [Z3](guards.py) checks ten exclusions and two consistency witnesses, one finite two-port assignment and two equal energies with different inverse-frequency weights. The Hilbert-space, spectral and Dyson bounds are analytical. No physical motion was observed.
