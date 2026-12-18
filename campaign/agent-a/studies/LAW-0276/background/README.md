# Can the same fields drive acceleration and prepare the compensated wave?

**Independent background test.** A light, initially stationary massive field can power acceleration on the chosen branch. Its distances barely distinguish it from a cosmological constant. But preparing equal and opposite homogeneous velocities today by free evolution since the early universe requires a separate hierarchy. An apparatus which launches the wave locally must account for that preparation independently.

[Before scoring](design.md) · [Expansion code](test.py) · [Numerical scores](test.log) · [Kinetic test](budget.py) · [Intervals](budget.log) · [Lean](Bounds.lean) · [Axioms](Bounds.log)

## Zero-source evolution

Use signature −+++ and reduced Planck mass M. The canonical fields have V=m²σ²/2 and no bare offset. Include ordinary dust (baryons plus cold matter), radiation, no curvature and no cosmological constant. Define

    μ=m/H₀,    x=mσ/(√6 M H₀),    y=−σ̇/(√6 M H₀),
    f=φ̇₀²/(6 M² H₀²),    R=1/3400,    Ω=Ωₘ₀,    E=H/H₀.
    E²=Ω(a⁻³+R a⁻⁴)+f a⁻⁶+x²+y².
    x′=−μ y/E,    y′=μ x/E−3y,    (x²+y²)′=−6y².

Prime is d/d ln a. The exact shift symmetry of φ gives a³φ̇ constant. For the distance fit choose f=0, positive x and y=0 initially at a=10⁻⁸. Tune xᵢ to E(1)=1 using the sensitivity equations for ∂(x,y)/∂xᵢ. The field energy has been calibrated. μ→0 at fixed x is the limiting U history. Exactly massless fields with finite displacement cannot yield it. μ≤1 corresponds to a sensor span H₀⁻¹ in units with c=1. This scale choice alone cannot transfer a flat-space Green function out to a curved Hubble radius.

For a solution normalized today E≥1 throughout the past. The polar angle of (x,y) obeys θ′=μ/E−3 sin θ cos θ, directed inward on [0,π/4] for 0<μ≤1. Hence x stays positive and decreases. For short elapsed time Δt after release, σ/σᵢ=1−(mΔt)²/2+O(m²HᵢΔt³+m⁴Δt⁴) at a finite smooth starting point, requiring HᵢΔt and mΔt small. The energy derivative vanishes initially. Treating the displacement as a permanent constant misses the eventual roll.

## Distance and clock comparison

At Ω=.30 the f=0 numerical outputs are

| μ | σᵢ/M | wσ today | q today | ż/H₀ at z=1 | H₀ DM/c at z=1 |
|---:|---:|---:|---:|---:|---:|
| U | — | −1 | −.54982 | .23894 | .77135 |
| .1 | 20.514 | −.99855 | −.54830 | .23860 | .77119 |
| .2 | 10.289 | −.99419 | −.54372 | .23757 | .77071 |
| .5 | 4.207 | −.96371 | −.51173 | .23026 | .76733 |
| 1 | 2.271 | −.85560 | −.39822 | .20294 | .75526 |

At fixed calibrated Ω and H₀, the monotone energy implies E(z)≥E_U(z). The comoving redshift drift (1+z)−E(z) in H₀ units and the transverse distance integral are both reduced. At z=2.33 and μ=1, drift is −.12555 versus −.10345 for U. The drift needs repeated spectra, a calibrated proper-time clock and peculiar acceleration control. The distance measurement needs source geometry and a ruler for absolute lengths. The scale factor and a fundamental metric already enter the dynamics. No inference of emergent time or length follows.

[BAO pairs](pairs.dat) and [SN and acoustic conventions](constraints.py) are unchanged from LAW-0275. Sources are [DESI DR2 II Table 1](https://arxiv.org/html/2503.14738v2), [Riess et al. Table 6](https://arxiv.org/pdf/1710.00844#page=8) and [Planck VI Table 2](https://arxiv.org/pdf/1807.06209#page=16). The primary priors are uniform Ω=.15–.50 and B=c/(H₀r_d)=20–40. Integrate the Gaussian in B analytically using the reported within-pair covariances and independent bins. Fit five pairs with z=2.33 reserved, then all six. Add the correlated six inverse rates and finally the acoustic angle linearized in B at fixed r⋆/r_d. These are retrospective compressed tests. They omit a full CMB, perturbation and early plasma calculation. U has Ω,B. The thawing template adds μ with the positive displacement fixed by flatness and the decaying modes set to zero.

| Prior on μ | Training ln ratio | All BAO | Reserved predictive | BAO + SN | BAO + SN + acoustic |
|---|---:|---:|---:|---:|---:|
| Uniform [0,1] | +.42586 | +.32982 | −.09604 | −.10732 | −.22252 |
| Uniform [0,.2] | +.01625 | +.01552 | −.00073 | +.01406 | +.01454 |

All ratios are relative to U. The likelihood shows little discrimination. Widening Ω to .1–.6 and B to 15–45 changes the displayed ratios by less than 10⁻⁶. The change from (220,9) to (360,14) Gauss nodes for (Ω,μ), tightening the DOP853 tolerances at the same time, moves scores by less than 10⁻⁶. The flatness residual is checked below 2×10⁻¹¹. This is numerical stability, without a rigorous integration bound. No search over perturbation amplitudes, kick times or initial velocities enters these ratios.

## Homogeneous compensation costs

Now allow f>0. Suppose one needs φ̇₀=−σ̇₀ for an equal kick to leave kinetic energy unchanged to first order. Require the background to obey the same free equations throughout the past and take the regular massive solution with lim a³y=0 at the bang. This extends the release toward zero. Since matter, radiation and canonical fields have total w≤1, E(a)≤a⁻³ for 0<a≤1. Using the positive decreasing branch,

    y₀=μ∫₀¹ a² x(a)/E(a) da ≥ μ x₀/6.

With a finite release at aᵢ the right side is multiplied by 1−aᵢ⁶. The bounds below refer to the regular bang limit. Balance requires f=y₀². Put T=1−Ω(1+R)=x₀²+2f. Then

    f ≥ μ² T/(36+2μ²).

At Ω=.30 allow at most one tenth of reference radiation as φ kinetic energy at aₑ=10⁻⁹. This is a stress criterion, not a nucleosynthesis likelihood. It requires f≤.1 Ω R aₑ²=8.824×10⁻²⁴ (rounded up). Thus **μ<2.131×10⁻¹¹ and σ₀/M>9.61×10¹⁰**. The kinetic terms add even when velocities cancel. Requiring exact radiation domination back to the bang forces f=0. Conversely a local late preparation, a different source orientation, or interactions changing either momentum can avoid this bound. The required apparatus and energy then enter the model.

A small-mass loophole is genuine for the finite early budget. At μ=10⁻¹² take xᵢ∈[.8,.9], f∈[0,.1 Ω R aₑ²]. From E≥√Ω a⁻³ᐟ² and the regular integral for y,

    0≤y(a)≤μ xᵢ a^(3/2)/(4.5√Ω),
    0≤xᵢ−x(a)≤μ² xᵢ a³/(13.5 Ω).

These bounds close by continuity before any possible first zero. The map
(xᵢ,f) ↦ (√(T−f+xᵢ²−x₀²−y₀²), y₀²)
takes the rectangle into itself. Indeed the squared displacement correction xᵢ²−x₀²−y₀² is nonnegative by energy loss and at most 2μ² xᵢ²/(13.5 Ω), and y₀²≤1.34×10⁻²⁵. For any finite launch from rest the map is continuous and Brouwer supplies a fixed point satisfying flatness and balance. Taking a subsequence of launches to zero preserves the identities by the uniform early bounds and continuous dependence on compact later intervals. This example still passes through a stiff era at earlier scales and requires an enormous initial displacement. No UV protection of that excursion is derived.

Lean proves the kinetic squaring, flatness substitution and tolerance implication. Arb bounds the threshold constants and Z3 checks the reduced inequalities, including two SAT controls which by themselves do not imply dynamics. The integral, existence and monotonicity arguments are analytic. Run bash replay.sh for all checks.
