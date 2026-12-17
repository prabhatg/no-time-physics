# Seven triplets give one QCD wall per string

The signed windings fix both dark parity and the QCD wall count. The sign choice is essential. The photon anomaly ratio alone also admits a three-wall alternative. A separate obstacle to a prediction of strings is the explicit phase bias already present at the origin.

[Protocol](design.md) · [Z3 and Arb](phase.py) · [Phase log](phase.log) · [Gauge run](gauge.py) · [Gauge log](gauge.log). Run `bash replay.sh` in this directory or pass the path to the script from elsewhere. Numerical gauge checks use two tolerances, with relative agreement required within 5×10⁻⁹. Arb bounds arithmetic errors in the specified cold and source approximations.

## Count vacua before estimating defects

Inherit [the DUUQQL solution](../../LAW-0264/flavors.md) with one D⁺, two U⁺⁻, two Q⁺⁻ and L⁺, where each superscript gives a unit mass winding. For a colored Dirac pair take left-handed charges 0 and −2s with winding s, so its mass uses Φ for s=1 and Φ* for s=−1. The doublet L and its conjugate have charges −1 each. Their singlet Weyl partner has charge +1 and a Majorana mass from Φ*. H and the SM are neutral. Scalars have no chiral anomaly. Assume no additional fermionic anomaly or odd condensate.

Let u and q sum the U and Q windings. In [the previous normalization](../../LAW-0262/gauge.md), C=1+u+2q, W=1+3q and Y=5+8u+q. The two Q components count separately, so C=1+1−1+2−2=1. The integer phase angle α shifts arg Φ by 2α. A unit QCD instanton multiplies the fermion measure by exp(−2iCα) up to sign convention. The weak coefficient is −2W. Both preserve α=π. The condensate already identifies α and α+π, while that rotation acts nontrivially on the odd fermions. Therefore the QCD potential has |2C|/2=1 distinct minimum per 2π of arg Φ. The unbroken dark parity survives these instantons. This checks two nonabelian anomalies, with no claim for arbitrary ultraviolet breaking.

**Countercheck.** Z3 enumerates the four unit signs and a Cartesian product verifies the answers independently. Requiring (3W+Y)/(3C)=8/3 permits C=−1,1,3. Both U positive with opposite Q retains the photon ratio and the same mass thresholds but triples the QCD wall number. Requiring (C,W,Y)=(1,1,5) leaves only label permutations of the inherited pair signs. A measured photon ratio cannot substitute for that extra assumption.

## Why a symmetric initial field value is insufficient

The [matter coupling](../../LAW-0266/matching.md) A=exp(Im Φ/(√6 M)) preserves the π rotation but explicitly breaks continuous phase symmetry. At the origin its smooth force is already 3H²a along Im Φ, with a=.002030978105 GeV. In a constant-H, constant-force test from rest, solving Y″+3Y′=3a in e-folds gives ΔY=a[1−(1−exp(−3))/3] after one e-fold. At H=5.740×10⁻⁷ GeV this is 15,191 times the reference light-field fluctuation H/(2π). The terminal drift ratio would be 22,234. This is a local stress on a random-phase assumption. It excludes neither a later thermal transition nor nonlinear amplification. The calculation omits the radial and chiral forces, backreaction and spatial correlations.

If phases decorrelate and wind, in the approximate global limit each string acquires one QCD wall, which can pull the network apart as in [Hiramatsu et al.](https://arxiv.org/abs/1202.5851). For canonical kinetic normalization, integration of the gradient energy from the core to an IR radius R gives Gμ≈f² ln(R/core)/(8M²), or 2.89×10⁻¹⁸ for a trial logarithm of 60. The cold cosine-wall tension is 8f√χ=6.89×10⁷ GeV³. A stochastic GW search would need a network history. The explicit decay-constant factor in [Gorghetto et al., Eq. 18](https://arxiv.org/pdf/2101.11007) is suppressed by (f/10¹⁴ GeV)⁴=5.22×10⁻²⁰. Their full spectrum cannot be imported with this radial scale, bias and temperature-dependent QCD mass. Neither formation nor a GW or axion abundance follows.

## Cold tests

Use f²=.938272 M in GeV units, M=2.435×10¹⁸ GeV and χ^(1/4)=75.5 MeV. Then fₐ=f/|C|=1.51152×10⁹ GeV and mₐ=√χ/fₐ=3.77120 meV. With [the low-energy subtraction](https://arxiv.org/abs/1511.02867), |gₐγ|=|8/3−1.92|/(137.036×2πfₐ)=5.737×10⁻¹³ GeV⁻¹. The ±.04 subtraction stress spans 5.430–6.045×10⁻¹³. The C=3 rival gives 11.314 meV and 1.721×10⁻¹² GeV⁻¹.

* The low-mass Primakoff targets of [BabyIAXO](https://arxiv.org/abs/2010.12076) and [the IAXO letter of intent](https://wwwth.mpp.mpg.de/members/raffelt/mypapers/201310.pdf) are approximately 1.5×10⁻¹¹ and 5×10⁻¹² GeV⁻¹. The central coupling lies factors 26 and 8.7 below these design references. The actual reach depends on exposure and solar production.
* For SN1987A take the hadronic example Cₐₚ=−.47 and Cₐₙ≈0, giving |gₐₚ|=.47mₚ/fₐ=2.92×10⁻¹⁰. The mass is about one quarter of the illustrative 15 meV cooling bound in [Carenza et al., corrected version](https://arxiv.org/pdf/1906.11844). This comparison depends on nucleon couplings and the core model. A photon limit for ultralight particles would require separate conversion and coherence calculations.

The complex singlet scalar and Weyl singlet at 9059.320649 GeV are paired with the doublets using K=M†M, including the aligned Higgs mixing. Each complex scalar cancels its Weyl partner in the one-loop static determinant at every background, given the common subtraction. With the [paired origin prescription](../../LAW-0267/gauge/README.md), B=4/(√6 M), W′(1)=2E−W′(0), E=2992.8911105 GeV⁴ and |W′(0)|≤19817.319 GeV⁴, the normalized mixing 2BW′(1)/(mᵣ√χ) is below 7×10⁻¹⁶ in magnitude. At J=W(1)=0 the light range is 52.32466 μm at nominal strength 1/3. The 52.92042 μm value belongs to unpaired matter. Independent finite terms or [radiative drift](../running/README.md) can move the result.

At J=0 and aligned CP phases, the θ-induced neutron EDM vanishes. In the [linear response](../../LAW-0266/cold/README.md), |θ|≈Bf|J|/[χ(1−mixing²)]. Reaching 10⁻¹⁰ takes |J|≈3.205×10⁻⁶ GeV⁴ and gives |dₙ|≈1.52×10⁻²⁶ e cm using [one lattice slope](https://arxiv.org/abs/1902.03254) with about 47% uncertainty. The [PSI bound](https://arxiv.org/abs/2001.11966) of 1.8×10⁻²⁶ e cm corresponds to 3.80×10⁻⁶ GeV⁴ at that central slope alone. Other CP sources remain open.

## Gauge and proton rematch

Use the [D+L scalar assignment](../../LAW-0267/gauge/README.md) at 100,100,30,1.1 TeV for D,U,Q,L. U,Q scalar substitutes are sterile. The extra singlet pair has zero gauge indices. Use unbroken electroweak step thresholds and the [earlier inverse-coupling equations](../../LAW-0262/gauge.md) with T=|y₁|²+|y₂|²=.02549897756² switched on at 9059.320649 GeV. The two Higgs couplings have identical gauge weights. Include the (.3,.5,0)T/(32π³) term and top feedback. Hold T fixed above threshold, then run it at first order in T by retaining the gauge and top terms. Recompute both short-distance factors and the [vector lifetime proxy](../../LAW-0267/gauge/proton.py) with vector mass equal to the first x₁=x₂ crossing μ, xᵢ=αᵢ⁻¹.

| Trace | μ in 10¹⁶ GeV | x₃−x₁ | Lifetime in 10³⁵ yr |
|---|---:|---:|---:|
| Off | 1.551909 | .1329933 | 4.403524 |
| Fixed | 1.551903 | .1329818 | 4.403456 |
| Linear running | 1.551902 | .1329815 | 4.403454 |

The fixed-trace lifetime moves by −15.45 ppm. Moving its switch by a factor of two either way keeps the gap between .1329814 and .1329821, well within the .25 criterion with μ above 10^15.5 GeV. Finite threshold corrections, tiny decay and order Yukawas, full higher-loop running, possible charged mediators of higher-dimensional sterile decay operators, and UV proton operators can dominate this small difference. The crossing remains conditional. Calendar exposure, spatial range and energy calibration all remain external here. A metric rival with the same records survives.

### Additional representation challenge

After the independent check, repeat the fixed-trace calculation replacing sterile U, Q or both by scalars in the actual fermion representations. DLU crosses too early at 1.7353×10¹⁴ GeV with gap −5.179. DLQ and DLUQ have no detected crossing by M. The −1 sentinel in the log is followed by x₁ and x₁−x₂ there, giving residuals 6.920 and 1.290. This reproduces the difficulty in LAW-0267 even with the singlet Yukawa included. It tests a restricted spectrum, with no gauginos or other completion thresholds.
