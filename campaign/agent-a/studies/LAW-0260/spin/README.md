# Can signed spin and recoil fix the pion energy source?

[Force and cooling window](squeeze.md) · [Protocol](plan.md) · [Extension](extra.md) · [Algebra](Spin.lean) · [Lean log](Spin.log) · [Checks](check.py) · [Intervals](check.log) · [Energy integral](pion.py) · [Numerical results](pion.log)

**The matched ratio calibrates one leading isovector coefficient.** Extracting pion energy injection to 10% additionally needs baryon matching, the pion scattering amplitude and the thermal distribution. A common error in a baryon current cancels, which restricts the possible rivals. A second pion operator survives cancellation of the leading current.

## What the experiment must read

For an unscreened common field, subtract the ordinary acceleration and magnetic splitting. With β=1/√6, ε=β f/M, Ω the signed angular frequency splitting, g the additional acceleration, identical spatial and time kernels and a common calibrated axis, the [parent relation](../../LAW-0259/axion/README.md) gives

    R = c_light (Ωₚ−Ωₙ)/g = (Cₚ−Cₙ)/ε.
    δ = (1−z)/(1+z),    D = δ−(u−v),    Cₚ−Cₙ = −g_A D + E.

Here u,v are direct light-quark derivative couplings, z=.48, g_A=1.27, and E groups the isovector matching corrections. At Cₚ=−.47, Cₙ=−.02 and f=1.51152×10⁹ GeV one predicts R=−1.776×10⁹. The [PSI neutron experiment](https://arxiv.org/pdf/2303.18081) reports |gₛgₙ|λ² below 8.3×10⁻²⁸ m² at 95%. The nominal neutron product using gₛ=mₚ/(√6 M), gₙ=Cₙ mₙ/f and λ=37.0 μm is 2.68×10⁻³⁹ m². The gap is 3.10×10¹¹. This comparison constrains one component. It supplies no signed two-spin detection and the neutron coefficient could vanish.

A record of accumulated phase against velocity impulse can eliminate a shared dwell time. A 4.881% differential exposure increase mimics 10% more leading power. Separately, a 1.763 μm smaller spin-probe gap relative to the recoil probe gives that increase in an exponential slab field. The clock and travel monitor therefore need independent comparisons. R remains compatible with fundamental time and metric distance. The thermal energy rate uses calibrated temperature, phase space and a physical volume and time.

## Matched rivals and a restriction

A synthetic derivative coupling of the isoscalar axial source to an isovector baryon bilinear with a mass-difference insertion gives the test E=b X, X=δ mπ². Take b=±2 GeV⁻², mπ=.137 GeV. Compensate with D=(.45+bX)/g_A and hold the spin sum fixed by the singlet coupling. The two D values .364716 and .343946 reproduce both nominal spin readings. Their leading powers have ratio **1.12442**. An extra coefficient has been introduced. This defeats a 10% pairwise agreement criterion. It does not prove that a central estimate cannot lie within 10% of both.

A held-out lattice calculation with X doubled at fixed δ, g_A, b and UV coefficients would separate Cₚ−Cₙ by .02638. It needs a differential uncertainty well below .013 and control of the quark-mass dependence of g_A and the other corrections. Two X values suffice in this linear class. A single X leaves a continuous family.

**Restriction from published matching.** In [Vonk et al., Eqs. 70–71](https://arxiv.org/pdf/2001.05327) the unknown displayed d terms enter identically for proton and neutron. They cancel on subtraction. Their rounded central N²LO correction to the difference is −.010+.030(u−v). Adding this particular correction to the illustrative leading formula at fixed spin readings gives D=.34657 and leading power .95667 times the E=0 inference. This is a sensitivity check using mixed-order inputs. The free b pair is a broader symmetry-breaking EFT challenge. It cannot be attributed to those common d terms or interpreted as a measured QCD uncertainty.

## A separate meson record

Use the vacuum amplitudes in [Wang et al., Appendix C](https://arxiv.org/pdf/2312.15240) for the three channels containing charged pions. Set F=.086 GeV in the chiral-limit normalization there, γ=z/(1+z)², P=mπ², and B=8γδ ℓ₇ P/F². At equal pion mass s+t+u_M=3P, with u_M the Mandelstam variable. Removing the common 1/(2fF), each crossed amplitude has the form

    D (w−P) + D L(w,…) − B (w−2P),    w=s,t,u_M.

L is the remaining one-loop expression from Eq. C.2 with barred ℓ₁=−.36 and ℓ₂=4.31. We extend the non-singlet derivative terms by δ→D and retain the anomaly-induced mass insertion at fixed δ. This assumes two flavors, negligible axion mass, no new meson operators and the stated normalization. The ℓ₇ term is independent of the direct derivative shift in this test.

Drop L to isolate local operators. Since Σ(w−P)=0, summing squared amplitudes gives exactly

    (D−B)² Σ(w−P)² + 3 B² P².

No tuning of D cancels the second term at nonzero B. The same mass insertion predicts the strong charged-neutral pion splitting ΔM²=2ℓ₇ P²δ²/F², so B=4γ ΔM²/(δP). [Bonanno et al.](https://arxiv.org/abs/2512.09880) extract ℓ₇=.00279±.00061 from lattice pion splittings. This gives ΔM²=32.81 MeV² and B=.004361 with input interval [.003407,.005315]. The splitting is a separate record from spin, already used in this lattice calibration. The physical splitting also contains electromagnetic effects. A B²-only rate would need about 5% ℓ₇ precision for 10% power precision, roughly 4.4 times better than the quoted relative uncertainty, before other errors.

## Numerical stress

Use zero incoming axions and a Maxwell–Boltzmann pion bath. With x=√s/T the energy integral weight per channel after removing common factors is x³ K₂(x) bᵢ b_f² times angle-averaged squared amplitude. Here bᵢ=2|pᵢ|/√s and b_f=1−m_final pion²/s. One b_f comes from phase space and one from the share of pair energy. Equal masses reproduce the [parent kernel](../../LAW-0259/axion/README.md). Independent Gauss–Legendre orders 64 and 128 agree within 2×10⁻⁷ relative on these integrals through x_threshold+55. The tail is exponentially suppressed. No exact integration claim.

| T MeV | Leading power above .5 GeV CM | LO + interference | Squared through one-loop amplitude | Interference prescription below .5 GeV only | Physical thresholds, LO |
|---:|---:|---:|---:|---:|---:|
| 20 | .00178 | .9463 | .9743 | .9466 | .9095 |
| 40 | .1743 | .8701 | .9602 | .9014 | .9731 |
| 60 | .5269 | .7482 | 1.0167 | .8803 | .9880 |

Ratios use their own equal-mass E=0 leading denominator, restricted to the same energy cut where specified. Squaring the correction omits two-loop interference. The difference shows why a leading precision forecast fails. The final column uses [PDG masses](https://pdg.lbl.gov/2025/tables/rpp2025-sum-mesons.pdf), 139.57039 and 134.9768 MeV, with the LO neutral-leg subtraction set to the neutral mass squared. Changing the subtraction back shifts each ratio by less than .001. This is kinematics only. At D=0 the isolated B term gives .000155 times reference power at 60 MeV. Tuning D=B lowers the local result to .00000329. Neither is a certified floor for the full plasma. Neutral-only pion scattering, QED vertices, thermal loops, resonances, Bose enhancement and absorption remain outside this test.

Run bash spin/replay.sh or add --skip-lean. Thirteen Lean results verify finite algebra, seven Z3 exclusions and six witnesses test reduced models, and Arb encloses printed-input arithmetic at 128 and 192 bits. The quadrature is numerical. Spin rivals are synthetic and carry no data likelihood.
