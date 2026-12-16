# A thermal discriminator for reciprocal replicas

[Agent B #478, item 1](https://github.com/prabhatg/no-time-physics/pull/478) · [Forecast](plan.md) · [Frozen inputs](inputs.json) · [Lean](Thermal.lean) · [Axioms](Thermal.log) · [Checks](check.py) · [Log](check.log) · [Replay](replay.sh)

**Decision.** The open response does not force unit multiplicity. A thermal measurement can distinguish the rivals under additional hypotheses. The annihilation test constrains one light entropy combination. There is no measured mapping from the scalar tilt to an electron weight. The temperature, expansion clock and volume are background inputs. Nothing here excludes a fundamental metric with identical records.

## What reciprocity buys

**Proved in Lean.** For any finite set of groups g and port pairs i,j, give each group positive weight w and scale both reciprocal vertices by 1/√w. The summed response is unchanged for every matrix element since w(1/√w)Rᵢⱼ(1/√w)=Rᵢⱼ. Any common function of this response, including feedback through the same ports, agrees. For a positive partition function Z(T), replacing it by Z(T)^w multiplies F=−T log Z by w. Differentiating gives the same multiplier for S=−F′ wherever F is differentiable, holding w fixed.

**Analytical assumptions.** The [reciprocal model](../../LAW-0221/swap.md) has exactly these scalings for degenerate integer replicas with independent free determinants and an unchanged coupled block. Orthogonal spectators need to thermalize for equilibrium comparisons. A fractional determinant coefficient is a hypothesis. Rescaling the reciprocal port is distinct from changing the gauge charge. Access to individual fields, interactions beyond the common block or independent charge-current loops need separate treatment.

## Electron annihilation

**Analytical inputs and Lean reduction.** In a massless plasma at instantaneous neutrino decoupling, photons contribute two entropy degrees and a Dirac electron pair contributes 4(7/8)w. Thereafter the electromagnetic sector conserves comoving entropy and three neutrinos cool freely. After annihilation only photons remain in the heated bath. Thus (2+7w/2)Tν³=2Tγ³. Lean proves the cube ratio 4/(4+7w). With the usual definition of radiation in units of one neutrino species at the standard instantaneous temperature, this gives

    N(w) = 3[11/(4+7w)]^(4/3).

Lean proves strict decrease, N(1)=3, N′(1)=−28/11 and w=[11(3/N)^(3/4)−4]/7 on the model image.

**Certified in Arb from published numbers.** The following are endpoint maps at one and two quoted errors. The last column substitutes the [SM transport benchmark 3.044](https://arxiv.org/abs/2008.01074) for 3 as a sensitivity test. That rescaling does not recompute transport.

| Radiation constraint | w, one width | w, two widths | w, two widths with 3.044 |
|---|---|---|---|
| [Planck + BAO](https://arxiv.org/abs/1807.06209) 2.99±.17 | .93994–1.07464 | .88169–1.15322 | .89765–1.17216 |
| [ACT DR6 combined](https://arxiv.org/abs/2503.14454) 2.86±.13 | 1.00394–1.11518 | .95445–1.17804 | .97120–1.19725 |

Both two-width envelopes include unity. A hypothetical w=.44679 gives 5.35048, outside both. This value of w is the approximate *integrated* scalar weak-trace ratio used as a stress test only. These analyses overlap and assume a cosmological model. The maps are neither independent likelihoods nor posterior intervals for altered microphysics.

**Certified controls.** Z3 verifies that an extra 7(1−w)/2 electromagnetic entropy degrees at decoupling which later disappear into photons restore the standard ratio for 0<w≤1. Even without extra heat an altered heavy group can escape. In equilibrium at zero chemical potential a unit Dirac group's s/T³ is

    (2/π²) ∫₀∞ x²[log(1+exp(−E))+E/(1+exp E)] dx,
    E=√(m²+x²),   m=mass/T,   x=momentum/T.

For m≥30 use .8m+.6x≤E≤m+x and bound the bracket by (1+m+x)exp(−.8m−.6x). The envelope decreases with m. Integrating at 30 bounds the contribution below 1.67×10⁻⁹ standard electron pairs per unit weight. This presupposes equilibrium annihilation, without delayed out-of-equilibrium decays or large relic densities. Radiation alone cannot determine the other groups.

## Helium tests a different combination

**Numerical model, arithmetic certified in Arb.** The [PDG](https://pdg.lbl.gov/2025/reviews/rpp2025-rev-bbang-nucleosynthesis.pdf) shortcut ΔY≈.013ΔNν for extra radiation would give dY/dw≈−.03309. Changing the pair density also changes the energy *before* annihilation. The shortcut can even miss the sign. Use [Pitrou et al.](https://arxiv.org/pdf/1801.08023) Y₀=.24709±.00018 as an illustrative standard calibration and hold nuclear thresholds and neutron lifetime fixed.

    G=(29+14w)/43,   c=(7/4)(4/11)^(4/3),
    H=√[(2+cN(w))/(2+3c)],
    r=[Y₀/(2−Y₀)] exp{−1.7[κ^(1/3)G^(−1/6)−1]−.2[1/H−1]},
    Y=2r/(1+r).

G is the pre-annihilation radiation density ratio including the neutrinos. Equating a weak rate proportional to κT⁵ to expansion proportional to √G T² gives T_f/T_f₀=G^(1/6)κ^(−1/3). Use Q/T_f₀=1.7 for the neutron-proton mass difference, and approximate the subsequent neutron decay exponent by .2 divided by the late expansion ratio H. The helium fraction assumes all surviving neutrons enter helium.

| w | Y at κ=1 | Y at κ=w | κ restoring Y₀ |
|---|---:|---:|---:|
| 1 | .24709 | .24709 | 1 |
| .9 | .24584 | .25884 | .98987 |
| 1.1 | .24834 | .23671 | 1.01028 |
| .44679 | .24036 | .34248 | .94726 |

At fixed κ=1 the local slope is +.01253. [LBT IV](https://arxiv.org/abs/2601.22238) gives .2458±.0013, [EMPRESS XV](https://arxiv.org/abs/2506.24050) gives .2387 (+.0036, −.0031). With one quoted width plus the calibration width, LBT admits w=1 and .9 among the tested values, EMPRESS admits only .44679. Even at w=1 the corresponding allowed toy κ intervals are [.99845,1.02285] and [1.03835,1.10026]. These are sensitivity diagnostics. A helium constraint on w needs the electron mass dependence, weak rates, neutrino transport, nuclear network and observational systematics. Changing κ independently is a degeneracy test, without a microscopic weak model.

## An independent scalar pressure sum rule

[Separate forecast after the electron test](moment.md) · [Checks](moment.py) · [Log](moment.log)

**Analytical, with certified algebra and tail bounds.** Return to the [complex scalar](../../LAW-0220/stress/README.md) of squared mass t and common charge. Assume an ideal equilibrium ensemble at zero chemical potential with the same nonnegative determinant measure dν used for the vacuum trace, and subtract the zero-temperature pressure. In natural units the two charge states give

    P(T) = T/π² ∫ dν(t) Σ_{n≥1} (1/n) ∫₀∞ p² exp(−n√(p²+t)/T) dp.
    J = ∫₀∞ P(T) dT/T⁹ = [96ζ(8)/π²] ∫ t⁻² dν(t).
    lim_{b→0} Θ/b⁴ = 7 J / [138240 ζ(8)].

Indeed positivity permits Tonelli exchange. For E=√(p²+t) substitute u=nE/T. The thermal integral of T⁻⁸exp(−nE/T) is 6!/(nE)⁷ by repeated integration by parts. For t>0 substitute y=p/E. [Mellin.radial](Mellin.lean) proves the full radial improper integral in Lean by differentiating (y³/3−y⁵/5)/t² and taking the infinite cutoff limit. The radial integral of p²/E⁷ becomes t⁻² times the integral of y²−y⁴ from zero to one, giving 2/(15t²). The last equality uses the inherited magnetic trace normalization. A massless atom contributes pressure proportional to T⁴ and J diverges at zero. Finiteness requires the inverse moment.

**Finite band.** In tower units use dν=t²dμ and tilt (1+t−r)dν with r=M₃/M₂ and Mⱼ=∫tʲdμ. Both have total mass M₂<.066. Above 100 the massless pressure bound P≤.066π²T⁴/45 controls the tail. Below .001 use dμ/dt≤C=8.386 from the [current certificate](../../LAW-0221/current/check.log), multiplied by 1.3 for the tilt. Extend the majorant to infinity and change variables to p=yE, t=(1−y²)E² with Jacobian magnitude 2E². Integrating 2y²(1−y²)² gives 16/105, and integrating E⁸ exp(−nE/T) gives 8!(T/n)⁹. Thus P≤6144Cζ(10)T¹⁰/π². The low tail in J is bounded by this coefficient times .001²/2.

Using the [prior moment enclosures](../../LAW-0220/stress/check.log), J is 9.766493395 for the base and 4.36352321 for the tilt. The missed fractions are below .000268 and .000779 respectively. The finite-band gap exceeds 5.40035. Z3 checks the transformed algebra, exact rationals the polynomial factors and Arb the propagated bounds. The Bose expansion, inverse-temperature and joint substitutions and interchange are analytical. A thermally isolated spectator, other unknown pressure components, or an independent temperature-dependent regulator would invalidate this cross-channel identification. There is no measured tower pressure here.
