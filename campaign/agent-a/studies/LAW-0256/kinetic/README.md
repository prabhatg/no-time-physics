# How many collisions can a measured gauge energy column buy?

**Equal energy, pressure and number histories permit very different pair opacities.** A second test constrains electron relaxation under an explicit thermal closure. Neither test converts a classical field into an observed thermal bath.

[Primary plan](plan.md) · [Frozen columns](columns.dat) · [Pair calculation](check.py) · [Intervals](check.log) · [Extension](extension.md) · [Transport](transport.log) · [Proofs](Opacity.lean)

## Conditioning the test

Take the final rows for **all seven retained histories** of [LAW-0255's gauge line](../../LAW-0255/gauge/paths.log), columns i,t,R,intR,G0. The other three trajectories have no retained column here. Set G=1500 GeV, mI=10.7819495619 GeV, R=ρ_γ/G⁴, J=∫R dz, z=mI t_J. The interval spans −26.8592 to 1000 in a flat proper metric. The finest history 2 gives R=2.03120×10⁻¹⁰ and J=3.79907×10⁻⁸. This includes seed power. None of the seven histories supplies a measured particle occupation or temperature. They are numerical energy budgets. This is a separate diagnostic from any new volume simulation.

Test the additional hypothesis that the partner has the coupling of a photon. For a nearly stationary inflaton, the inherited vacuum width Γ₀/mI=mI²/(64πv₀²)=4.149×10⁻¹³ with v₀=1180484.28888 GeV. Even a constant width acting on rest matter releases only 4.149×10⁻¹⁰ in 1000 z. The line instead evolves a coherent classical gauge field. Do not add the two estimates.

## One probe photon

Use an unpolarized E=mI/2 photon present for the entire history, in a spatially homogeneous prescribed gas of targets of energy Y. Dilute-probe approximation, no depletion of targets or inverse reactions, independent collisions, α=1/137. For v=1−cos θ and mass M=.000511 GeV write s=2EYv and b²=1−4M²/s. The [tree-level Breit–Wheeler cross section](https://arxiv.org/pdf/1108.1720#page=4) multiplied by the relative flux is zero below threshold and otherwise

    K(v)=πα²/(EY) [(3−b⁴)L−2b(2−b²)],    L=ln[(1+b)/(1−b)].

For fixed energies the largest K is head-on. To see this, u=√(1−b²), and atanh b≤b/u by comparison of derivatives from zero, so Lu≤2b. After differentiation of the bracket, multiplying its derivative by 1−b² yields 2+10b²−8b⁴−4b³L(1−b²). Using u≤1−b²/2 gives a lower bound 2(1−b²)[1+b²(6−2b²)]>0. [Lean](Opacity.log) verifies the polynomial reduction. With number column C=G⁴J/(mI E) for monoenergetic Y=E, τ=C K and conversion probability 1−exp(−τ). Angular averaging in an isotropic gas uses v uniform on [0,2]. Arb bounds the integral by 2048 monotone strips.

- In case 2 the head-on τ≤.720885, hence conversion ≤51.37%. With a constant subtraction of the initial G0 the formal signed depth would be .45105. This is only a sensitivity test as subtracted energy may be negative. Cases 0 and 1 give .827 and .729 rounded. Even adding pointlike muons and taus in vacuum gives total head-on depth 1.145 on case 2. Quarks, running, additional interactions, angular correlations and collective fields are outside this bound.
- For case 2 isotropic targets, τ≈.683 and probability ≈49.5%. Keep total number and angular distribution, assigning equal numbers at .05E and 1.95E. The mean energy remains E and the entire isotropic stress history agrees. Now τ≈5.87, probability ≈99.717%. The probe energy stays fixed. This rival is an independently prepared spectrum. It needs no extra energy but cannot be obtained by simply decaying identical parents at rest. Distinguish it using spectral variance .9025 E² versus zero or probe transmission. A dense soft component especially challenges the vacuum cross section.
- A parallel beam is silent. The parent doubled-cutoff case 7 gives τ≈7.20 head-on. Its inherited seed is 16 times larger, so this success does not isolate a dynamical amplification. The 90% gate concerns first conversion only. Kinetic equilibrium also requires momentum redistribution.

## Number, entropy and transport

At the final energy 1028.29 GeV⁴, the assigned photon density is 190.74 GeV³. A free, massless one-Dirac-species e±γ plasma at zero chemical potentials would have

    ρ=a T⁴,   a=5.5π²/30,   T=4.883 GeV,
    n_eq=5ζ(3)T³/π²=70.88 GeV³,   s_eq=4ρ/(3T)=280.81 GeV³.

In an isolated box at this energy, two-to-two processes conserve total quanta and charge. Reaching this ordinary equilibrium requires removing **62.84%** of particles net. Number-changing processes, exchange with a reservoir or macroscopic occupation outside the smooth equilibrium distribution must be considered. Kinetic relaxation at fixed number is distinct from chemical equilibration. The entropy is an equilibrium ceiling in this ideal-gas model. No entropy production has been measured.

Use a different diagnostic that grants this ideal plasma energy at each instant. At the endpoint its [Debye mass](https://arxiv.org/pdf/hep-ph/9508280#page=3) eT/√3≈.854 GeV and plasma frequency eT/3≈.493 GeV, e²=4πα. A rest inflaton cannot emit two transverse poles once the plasma frequency exceeds mI/2, at T≈53.40 GeV in this model. Finite widths, scattering, hard momenta, other species and Landau damping can bypass this criterion. Replacing M in K by eT/2 as a constant regulator stress lowers the primary isotropic electron depth to .134. That substitution is not a thermal collision integral.

The [leading-log electron transport estimate, Eq. 18](https://arxiv.org/pdf/0810.0909#page=5) gives Γ_tr=cT with c=e⁴ ln(1/e)/(3π×19.3), at the cited thermal s≈19.3 T². Let D=1026.8592/mI and T₄=[G⁴J/(a mI D)]^(1/4). Average 4T₄³T≤T⁴+3T₄⁴ to obtain

    ∫ Γ_tr dt_J ≤ c D T₄.

At **any** temporal shape of case 2's column this is ≤.016784. Constant filling saturates the bound, half- and quarter-time pulses give .00998 and .00593. A linear relaxation model would require ~179 times the rate for three relaxation times. Even case 7 gives <.030. This conditional result tests a proposed rapid equilibrium response. The near-equilibrium estimate is only logarithmically accurate and cannot bound far-from-equilibrium interactions. Nor is it a bound along an especially dense ray in a spatially varying region.

## Thermal crossings and scope

The separate [standard plasma thresholds](../../LAW-0254/branch.log) at .155 and 170 GeV require 4.83×10⁻⁶ and 2.80×10⁷ times the final case 2 gauge energy respectively. Even the supplied seed exceeds the QCD threshold in energy. Equating the seed to heat would start the calculation already above QCD, erasing the upward crossing by assumption. A thermal subcomponent could reach QCD with little energy if scattering populated the standard plasma. No such transfer is established. There is no measured cooling crossing either. Redshifting at conserved comoving entropy requires an independent equilibrium epoch and its entropy normalization. The rest-pole estimate above would block that channel before either electroweak crossing on heating. It cannot decide how the other channels populate the bath, the cooling history, baryon production or BBN.

All time and length scales use the inherited background metric, particle masses and prescribed columns. A fundamental metric with the same records survives. No observed likelihood. Run bash replay.sh with the parent Lean environment or bash replay.sh --skip-lean. Sixteen Lean results check algebra including the monotonicity reduction, matched moments, number obstruction and concavity. Z3 checks three exclusions and four algebraic witnesses. The calculus, ideal-gas integrals and collision assumptions are external. Arb at 128 and 192 bits checks the formulas with ±2×10⁻⁹ relative stresses on rounded gauge inputs, excluding trajectory uncertainty. The replay uses the frozen input columns directly.
