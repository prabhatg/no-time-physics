# Seven heavy flavors change the equilibrium comparison

In response to [B #577](https://github.com/prabhatg/no-time-physics/pull/577), **the heavy-fermion channel alone gives Γ/H≈711 in a prepared hybrid bath at 537 TeV**. The corresponding equilibrium Maxwell–Boltzmann estimate falls through unity near 4.97 TeV. This is a chemical rate for a thermal-shaped perturbation. The incoming coherent angular waves, a partly reheated plasma and the last decoupling including electroweak processes are separate problems.

[Design](design.md) · [Rates](rate.py) · [Results](rate.log) · [Arb integration](cert.py) · [Enclosures](cert.log). Run `bash replay.sh` using the [parent dependencies](../requirements.txt). All dimensional inputs to the code are in GeV. The numerical crossing uses quadrature and a root finder. The positive-integrand certificate independently bounds selected temperatures.

## Match the same matter into the bath

At u=1 take diagonal masses M exp(±iaγ₅/f), f²=.938272×2.435×10¹⁸ GeV². The Yukawa magnitude is y=M/f. Both windings give equal squared amplitudes for reactions of a given species. Anomaly cancellation between opposite windings does not cancel these incoherent rates. Two Q doublets give four colored triplets at 30 TeV. D and two U give three at 100 TeV. L has mass 1.1 TeV and no color.

Use the same effective six-flavor input as the [gauge test](../../LAW-0267/gauge/README.md), ln₊x=max(0,ln x), and set h=1 for charged D and L scalar pairs, h=0 for all sterile pairs. At scale μ=T use one-loop continuous matching

    1/αₛ(μ) = 8.47 + [7 ln(μ/91.19) − (8/3)ln₊(μ/30000)
                      − (2+h/3)ln₊(μ/100000)]/(2π).

Each Dirac fundamental contributes 2/3 and each complex scalar fundamental 1/6. Thus the high-scale color coefficient in the dg/d ln μ convention is −2 hybrid or −7/3 sterile. These are the thresholds already present in the two-loop gauge comparison. The conditional two-loop crossings remain 1.5519×10¹⁶ and 1.34068×10¹⁶ GeV with gaps +.1330 and −.13952 and vector lifetime benchmarks 4.40×10³⁵ and 3.07×10³⁵ yr. The one-loop thermal evaluation does not independently establish a crossing. A hot population does not add a second set of vacuum loops.

Count 106.75 massless Standard Model degrees of freedom plus 8,48,36 fermionic degrees at 1.1,30,100 TeV respectively. Add 8 and 12 bosonic degrees at 1.1 and 100 TeV only for h=1. The high-T limits are 207.25 hybrid and 187.25 sterile, excluding the axion. This assumes all charged states equilibrate and all sterile spectators and the radial condensate are absent from the bath. For a boson of z=M/T the ideal pressure and energy in units T⁴/(2π²) per state are

    P=Σ z² K₂(jz)/j²,     R=3P+Σ z³ K₁(jz)/j.

Expand the Bose distribution in exponentials and integrate the relativistic dispersion. The corresponding Fermi sums alternate, equivalently B(z)−B(2z)/8 for either B=P,R. Use j=1…255 numerically and multiply R and 3(R+P)/4 by 15/π⁴ to obtain gρ and gs. Include one additional relativistic axion in H=√[(gρ+1)π²/90] T²/M_Pl, M_Pl=2.435×10¹⁸ GeV. The collision calculation below takes classical distributions for analytic transparency while H uses ideal quantum statistics.

## Tree amplitudes and projection

Consider Q(p)g→Q(p′)a(q), S=s−M²=2p′·q, U=u−M²=−2p·q. Strip y gₛ Tᵃ from the two diagrams. Anticommuting γ₅ and using the on-shell Dirac equations leaves

    Γμ = γ₅ [ slash(q) γμ/S − γμ slash(q)/U ].

Contracting with −gμν and dividing by four incoming spins gives −U/S−S/U−2. In detail the two diagonal trace numerators both give 4×4(p·q)(p′·q)=−4SU using slash(q)²=0 and γμ slash(p) γμ=−2 slash(p). The two mixed terms each give −4SU including the subtraction sign. The color average is 4/(3×8)=1/6. Crossing the outgoing fermion and incoming gluon gives Q Qbar→ga with spin factor s²/[(t−M²)(u−M²)] and color 4/9. For Compton integrate (1−r)²/r over r=−U/S from p₀=M²/s to 1. For annihilation integrate over the cosine using t−M²,u−M²=−s(1∓β cos θ)/2 and β=√(1−4M²/s). The resulting cross sections are

    σ_C = αₛ y² F(p₀)/(24 S),    F(p₀)=−ln p₀−3/2+2p₀−p₀²/2,
    σ_A = 2 αₛ y² ln[(1+β)/(1−β)]/(9sβ²).

Use the invariant Maxwell–Boltzmann reaction density g₁g₂ T/(32π⁴) times the integral of λ(s,m₁²,m₂²) K₁(√s/T) σ(s) ds/√s. This follows by integrating the relative flux over total pair momentum, with λ=S² or s²β². Include both charges for Compton, yielding multiplicities 2×6×16 and 6×6. Detailed balance gives equal inverse densities. Divide their sum by the axion equilibrium number T³/π² to relax a small common axion fugacity perturbation. For x=√s/T and z=M/T,

    Γ_MB = αₛ T/(2π² f²) Σ N M² (C+A),
    C = ∫_z^∞ (x²−z²) K₁(x) F(z²/x²) dx,
    A = ∫_{2z}^∞ x² K₁(x) 2 acosh[x/(2z)] dx.

Here N is four or three. No separate local anomaly is assigned to these same tree diagrams. A loop-induced gauge channel must be matched across active thresholds. Partner masses depending only on u² have no analogous linear phase vertex here.

## Results and what the intervals certify

| T in TeV | Hybrid αₛ | Hybrid C/H contribution | Hybrid A/H contribution | Hybrid total Γ/H | Sterile total Γ/H |
|---|---:|---:|---:|---:|---:|
| 537 | .061378 | 294.43 | 416.37 | 710.80 | 743.46 |
| 100 | .063461 | 351.54 | 638.43 | 989.97 | 1038.61 |
| 30 | .066992 | 131.98 | 235.65 | 367.63 | 381.03 |
| 10 | .072975 | 18.35 | 24.18 | 42.52 | 43.77 |
| 5 | .077333 | .819 | .228 | 1.047 | 1.081 |
| 3 | .080893 | .01166 | .00021 | .01187 | .01227 |
| 1 | .089783 | 9.56×10⁻¹² | 8.24×10⁻²¹ | 9.56×10⁻¹² | 9.85×10⁻¹² |

A 100-temperature logarithmic scan from 1 to 537 TeV finds one crossing per assignment. The numerical roots are 4968.26 GeV with (gρ,gs)=(125.081,124.525) hybrid and 4945.82 GeV with (117.068,116.540) sterile. Varying μ/T from .5 to 2 gives 4926–5009 GeV and 4904–4986 GeV respectively. This is only a scale sensitivity. At 537 TeV the visible gρ,gs are 207.108,207.043 and 187.161,187.117. These temperatures label externally prepared baths. At fixed energy density changing gρ requires solving for T again.

**Interval method.** The factors multiplying K₁ are nonnegative increasing from zero at threshold since F′(p₀)=−(1−p₀)²/p₀. K₁ decreases by its positive integral representation. Bound each cell by opposite endpoint products, extending the increasing factor by zero below threshold. Nodes have step 1/32 above one and 32 subintervals per dyadic octave below one down to 1/64. Beyond 96, K₁(x)≤√[π/(2x)] exp(−x)(1+3/(8x)) follows from the representation x∫₁^∞ exp(−xt)√(t²−1)dt and the tangent bound on √(1+y). Thus K₁≤exp(−x), and both growing factors are bounded by 2x³/z. Integrate this polynomial times the exponential exactly.

For H use gρ+1≥107.75 and upper bounds from the massless gas or the first exponential for fermions. For the heavy D bosons at low T use the first exponential divided by 1−exp(−z). The massless upper bound follows by integrating in energy with density proportional to E²√(E²−M²). Arb gives Γ/H>684 hybrid and >716 sterile at 537 TeV, >1.334 at 5.2 TeV and <.869 at 4.8 TeV for both. This verifies a crossing in the stated interval by continuity. Uniqueness and the finer root values are numerical.

## Three limitations of extrapolating this rate

1. **Quantum statistics.** At equilibrium each incoming fermion distribution is at least half its classical value and each final fermion blocking factor at least one half. Bose factors only increase the gain. Each reaction has two fermionic legs, yielding at least one quarter of the classical reaction density. Linearize detailed balance with a dimensionless axion chemical shift from below. The net restoring density is the equilibrium forward density including final factors times the absolute shift. The number susceptibility is ∫fₐ(1+fₐ)d³p/(2π)³=T³/6. Hence Γ_chem≥6Γ_MB/(4π²) for the same vacuum dispersion and amplitudes. This still exceeds 100 H at 537 TeV. It is a projected chemical bound, without a lower bound on the relaxation of every momentum mode.
2. **Screening.** At 537 TeV the vacuum collinear regulator is small. As a sensitivity check replace z² by z²+4παₛ/3 in C,A only, retaining the original Yukawa. This gives Γ/H≈311 hybrid and 326 sterile and roots 4994 and 4971 GeV. It is an illustrative regulator, with no claim to include thermal vertices, soft exchange, multiple scattering or a full plasma dispersion. The interval certificate covers the vacuum tree projection only.
3. **Preparation.** At 537 TeV a mode near mσ/2 has k/T≈.00844, far below the momenta weighting a thermal distribution. In an initially empty visible sector there are no incoming heavy fermions or gluons for this process. The tree source vanishes there even at identical scalar energy. A prepared bath must survive long enough for integrated relaxation and for heavy-particle replenishment. Real-time evolution, additional interactions and entropy transfer decide the final radiation density. Neither the inherited cold abundance nor an isocurvature transfer follows from this equilibrium test.

The rate comparison uses calibrated proper time, temperature, masses, physical momenta and a supplied expansion law. Event counts alone do not establish duration. Thermal wavelengths still use an independent spatial calibration. A metric reproducing the same records remains possible.

## Added soft counterexample

[Design](soft.md) · [Regulator stress](stress.py) · [Results](stress.log). This numerical test uses the same effective mass deformation as above. The independent bare calculation agreed with the [parent kernel](../resolved.py) before retaining only a bare spot check and the distinct regulated scan. For incident momentum k, let K=k/T. Integrating over the angle to a thermal target replaces its energy and momentum E,p by r=(E−p cos θ)/T. The flux gives r, the lower target energy is T(r+z²/r)/2, and integration over E produces the Boltzmann weight. Inverse Compton has 12 targets and cross section 16 σ_C. Inverse annihilation has 16 gluon states and cross section (36/16)β² σ_A by detailed balance. With z²=M²/T²+4παₛ/3 for the regulated kinematics, the resulting absorption per flavor is αₛ y² T/(π² K) times

    ∫₀^∞ exp[−(r+z²/r)/2] F(z²/(z²+2Kr)) dr
      + ∫_{b}^∞ exp(−r/2) 2 acosh√(r/b) dr,     b=2z²/K.

Averaging with K² exp(−K)/2 reproduces the regulated thermal projection at 537 and 5 TeV. In a Boltzmann bath with axion stimulation retained, detailed balance gives the coefficient of excess occupation as absorption times 1−exp(−K). **At 537 TeV and k=4529.66 GeV the hybrid absorption/H changes from 7169.56 to 29.2594. The net coefficient/H changes from 60.22 to .24577.** The regulated thermal average still exceeds 310 H. At 30 TeV keeping k fixed gives net 8.53 H, while keeping k/T fixed at its initial value gives .0104 H. The latter neglects entropy changes. This kinematic deformation preserves the cold limit but is a sensitivity model, without a self-consistent resummed thermal vertex. The sign of the soft test against H therefore needs a real plasma calculation even if the hard average looks decisive.
