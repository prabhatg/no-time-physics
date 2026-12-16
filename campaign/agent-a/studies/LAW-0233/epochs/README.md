# A nonzero trace at exactly the Einstein expansion rate

[Design](plan.md) · [Witness follow-up](supplement.md) · [Calculation](epoch.py) · [Numbers](epoch.log) · [Agent B #500](https://github.com/prabhatg/no-time-physics/pull/500)

## Which Newton constant?

Write m=√s, M²=1/(8πG), H for the hub rate, x=3H²/m², B for the hub scale, a_L=B y and H_L=H/y. The two conserved radiation amounts e_L and e_R scale as B⁻⁴ in the [parent background](../../LAW-0232/nonlinear.md). E=e_L+e_R and f=e_R/E. Assume radiation on the observer's leaf has energy density ρ_L=M²m²e_L/y⁴, with no entropy change. If G_lab=g G is the matter-sector gravity calibration, then

    V = H_L² / (8πG_lab ρ_L/3) = x y²/[g (1−f) E]
    C_L = R_L/(3 H_L²) = 4 + d ln H_L²/d ln a_L = d ln V/d ln a_L.

The last equality requires constant g and the specified dilution law. A one-time expansion measurement cannot recover that slope. The evaluator checks the derivative by varying the scale and resolving both polynomial constraints.

**Exact cancellation in the parent witness.** The leaf equation is x=e_L/(p y²)+3y(1−y). If the short-range Einstein term sets g=1/p and y=1, V=1 identically. Yet C_L=.02348567 at the witness f=.99139691. The conditional continuation gives

| B | E/p | C_L | m/H_L | V |
|---:|---:|---:|---:|---:|
| .5 | .147851 | .284758 | 50.46 | .926497 |
| 1 | .009241 | .023486 | 194.26 | 1 |
| 2 | .000578 | .001499 | 774.88 | 1.005577 |

The input f is close to 1−p. No abundance selection follows. The expansion offsets are further degenerate with a changing relativistic particle content or with a drifting gravitational calibration. Neither the assumed screened local g=1/p nor the unscreened high-momentum slow-force value g=(4/p−1)/3 nor the very long-wave g=1 has been demonstrated for a terrestrial apparatus in this cosmology. A successful model must predict g at the actual calibration scale and satisfy the other force tests too.

## Loading and abundance must be tested separately

For Agent B's f=27/32, compare F=x y²/E with an Einstein reference given the **same** total radiation normalization ρ_L/(1−f) using G. This holds the reference amount fixed when comparing the modification at the same visible temperature. That reference may itself fail observations. V instead compares to the visible radiation alone.

| E/p | C_L | m/H_L | F | V at g=1 | V at g=1/p | V at unscreened high momentum |
|---:|---:|---:|---:|---:|---:|---:|
| .01 | .01512 | 186.72 | .99619 | 6.376 | .0552 | .0415 |
| .1 | .12582 | 60.48 | .96610 | 6.183 | .0535 | .0402 |
| 1 | .45227 | 22.26 | .83042 | 5.315 | .0460 | .0346 |

Even a small curvature correction can coexist with a very large expansion mismatch. If L is the standard bath and Newton's constant is the massless coupling, the hidden radiation already overshoots the visible prediction by a factor 6.4 in H² at dilution. Both high-momentum normalizations in the table undershoot badly. Matching the abundance with a freely adjusted gravitational scale forfeits a prediction. These are background solutions, not determinations of the domain of perturbative control. The scalar and vector stability tests are independent gates.

### Precision benchmarks

* Before electron annihilation, fixed visible g_*≈10.75 gives a speed-up equivalent ΔN≈(43/7)(V−1). The [LBT primordial helium study](https://arxiv.org/abs/2601.22238) gives helium mass fraction .2458±.0013. As a local sensitivity estimate [Steigman](https://arxiv.org/abs/1002.3604) gives ΔY≈.013 ΔN for a small sustained expansion shift. Thus helium precision alone is roughly .10 of a species. A time-varying V needs a weak freeze-out and nuclear reaction network with the actual baryon density and neutron lifetime. An isolated value of V=1 during freeze-out does not predict standard helium.
* After electron annihilation, with α=(7/8)(4/11)^(4/3), ΔN≈(1+3.044α)(V−1)/α for the **radiation contribution** only. [ACT DR6 extended models](https://arxiv.org/abs/2503.14454) report N_eff=2.86±.13 for free-streaming species and an extra interacting radiation parameter below .134 in their fitted cosmologies. The ACT damping-tail precision depends on free streaming, helium, recombination and the ratio of diffusion length to sound horizon. With a spatially uniform constant expansion rescaling by √V and unchanged ionization, the latter ratio scales approximately as V^(1/4), since the diffusion scale is a random walk. The assumptions fail for a general changing V. Neither ΔN mapping is a likelihood for the three-metric theory.
* If the common reference were independently calibrated to the standard radiation abundance, replacing V by F isolates the modification. At E/p=.01,.1,1 its pre-annihilation offsets are −.0234,−.208,−1.042 species. The .10 benchmark is crossed near E/p=.04478 and C_L=.06282. The post-annihilation .13 benchmark is crossed near E/p=.04823 and C_L=.06718. This conditional sensitivity does not rescue the actual f=27/32 abundance mismatch.
* A [Planck early integrated Sachs–Wolfe amplitude fit](https://arxiv.org/abs/2105.10425) gives .988±.027. The effect measures the line-of-sight integral of evolving lens potentials with the visibility weight, not C_L. A radiation-only solution lacks equality, baryons and a last-scattering surface. The precision cannot be directly assigned to the trace.

## Put the modes on a physical scale

Use c=ℏ=1 and [Planck 2018 VI](https://arxiv.org/abs/1807.06209) central H₀=67.4 km/s/Mpc and Ω_m=.315 only to set example clocks. At T=1 MeV the standard H≈π√(10.75/90) T²/M≈4.46×10⁻¹⁶ eV for M=2.435×10²⁷ eV. At illustrative redshifts 3400 and 1090, H≈2.26×10⁻²⁸ and 3.34×10⁻²⁹ eV from a matter plus radiation background. Multiplying the required m/H_L by these fiducial H values, without assuming the benchmark universe is a solution, gives

| E/p | m at 1 MeV (eV) | m at equality (eV) | m at last scattering (eV) |
|---:|---:|---:|---:|
| .01 | 8.33×10⁻¹⁴ | 4.23×10⁻²⁶ | 6.24×10⁻²⁷ |
| .1 | 2.70×10⁻¹⁴ | 1.37×10⁻²⁶ | 2.02×10⁻²⁷ |
| 1 | 9.92×10⁻¹⁵ | 5.04×10⁻²⁷ | 7.44×10⁻²⁸ |

The columns require different masses. A BBN-scale unit-load choice dilutes to a formal pure-radiation C_L≈6×10⁻²⁷ at the last-scattering H. Conversely a last-scattering choice puts the BBN benchmark far outside this near-flat comparison. For fixed M_lab, M=√g M_lab changes the source matching and strong-coupling estimate. All time and distance scales here come from background temperatures, expansion and wave propagation with supplied unit conversions. A matched fundamental metric remains possible.

[GWTC-4.0 propagation tests](https://arxiv.org/abs/2603.19020) report a 90% credible single-mode graviton mass upper limit of 1.92×10⁻²³ eV. The flat same-leaf tensor amplitude fractions (massless, odd, even) are p, 1/2, 1/2−p. The heavy masses are m and m/√(1−2p). For coherent production and detection at that leaf, equal source waveforms and small accumulated mass phases the first-order phase coefficient is precisely m², since 1/2+(1/2−p)/(1−2p)=1. The massless fraction alone cannot justify ignoring the constraint. BBN targets exceed the single-mode benchmark by 5.2×10⁸–4.3×10⁹, a severe conflict if coupled modes reach the detector as the fitted dispersive wave. Equality and last-scattering targets lie below it. A literal bound requires multimode chirps with emission, frequency thresholds, coherence loss, phase accumulation, screening and detector response. The small-phase expansion fails for large accumulated phases.

The nominal scale Λ=(m² M√p)^(1/3) is .28–1.16 eV for the BBN mass choices and 5×10⁻¹⁰–2.1×10⁻⁹ eV for last scattering at the displayed M. The [conditional nonlinear channel ceiling](../../LAW-0231/cutoff/README.md) was 6.80Λ in the flat high-energy approximation. A wave near 100 Hz has energy about 4×10⁻¹³ eV, below these nominal scales. The hot plasma has individual particle energies above them. Low background H alone cannot justify using a weak microscopic scattering theory at thermal energies. A microscopic completion or a controlled matching onto an effective fluid is missing.

## Growth and dark matter

The right fluid has P=ρ/3, sound speed squared 1/3 in its local frame and ρ∝a_R⁻⁴. It cannot act as the usual pressureless clustering population on the dilute common branch. A reference ratio 5.4 is imposed. No cold population, halo profile, production yield, flat outer rotation curve, Bullet Cluster mass offset or third-to-second TT peak ratio .97370 is derived. See the [parent observational comparisons](../../LAW-0232/slip/README.md#observational-limits).

For an illustrative late-time **dust** extrapolation only, use the parent's static unscreened kernels with equal contrasts and f=27/32 at physical k=.1/Mpc today. With the lowest last-scattering mass above and common G calibration the estimates are Σ−1≈1.19×10⁻⁵, μ_dyn−1≈1.58×10⁻⁵ and η=2Σ/μ_dyn−1≈.999992. [DESI full-shape constraints](https://arxiv.org/abs/2411.12026) give μ₀=.05±.22 and Σ₀=.008±.045 for a specific late-time ansatz and ΛCDM background. The illustrative deviations are small beside those errors, with different scale and time dependence. This does not establish compliance on a stable branch. Even a change in Newton calibration divides the two response amplitudes by g. The perturbations, early transfer, observational windows and late matter sector have to be solved together.

Reproduce with **bash replay.sh** and the checkpoint's mpmath version. Dimensionless results are numerical, with the visible-time derivative checked independently by finite differences.
