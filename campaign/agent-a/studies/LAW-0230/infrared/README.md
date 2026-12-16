# A finite observer and a light mode

[Protocol](plan.md) · [Checks](check.py) · [Output](check.log) · [Replay](replay.sh)

**An independent challenge to the [parent force test](../../LAW-0229/force.md).** Even access to the entire noisy causal record, including switch-on, cannot uniformly limit the distant force in the class below. A second, absolutely calibrated mixed channel can. A rise of finite duration with a matched receiver gives a positive bound at every mass, with no Euclidean continuation of noisy data. The instrument remains an idealized linear probe.

## 1. What adaptive record drives cannot do

Keep the [one-metric linear transfer](../../LAW-0229/action.md), unit massless residue and fixed g²=13.2910390806844. Write D=∂ₜ²+k² on a spatial mode and Gₛ=(D+s)⁻¹ with zero retarded data. Assume the observable is the raw X channel alone. All source-only responses are calibrated except the local slope c₁. Add a positive massive state of weight w at squared mass s>0 and shift c₁ by −w. With causal drives extended by zero before launch, the exact change is

    ΔX = w D² Gₛ − w D = −w s I + w s² Gₛ.

This distributional cancellation includes the contact **during** the drive and the entrance transients. The suppressed term acts on the drive itself, even for large spatial momenta or rapid changes. The kernel of Gₛ at each k is θ(t) sin(t√(k²+s))/√(k²+s), bounded by t on t≥0. Young's inequality on [0,T] and spatial Parseval give

    ‖ΔX f‖₂ ≤ a ‖f‖₂,      a=w s(1+sT²/2).

Take smooth enough drives that both individual outputs are defined. A common cutoff or finite shared baseline suffices. Allow adaptive feedback based on previous increments, fresh preparations, stopping and any resolved orthonormal spatial channels. Charge total realized squared drive norm ≤E over all launches. Each interval lasts at most T, with memory across launches charged as one longer interval. The measurement model is

    dY = (X f)dt + σ dB

with independent standard Brownian innovations per resolved channel. Other known additive drifts can be subtracted. This models a finite-noise continuous linear meter. It excludes noiseless differentiated observations, side channels measuring the source itself, uncontrolled initial field populations or an unbounded collection of cost-free copies.

At a common history the policy selects the same drive for both likelihoods. The Gaussian drift likelihood gives KL ≤ a²E/(2σ²), since its expected log ratio is half the integrated squared drift difference in noise units. The pathwise energy bound also bounds the exponential-martingale compensator. This assumes well-posed nonanticipating feedback. Random seeds can be conditioned upon. In a discrete acquisition the same result follows by the conditional Gaussian chain rule for orthonormal time-bin measurements. Filtering and decision records cannot increase this divergence. The local Fisher information for w along the compensated direction is ≤s²(1+sT²/2)² E/σ². Pinsker gives equal-prior optimal error at least

    max(0, 1−a√E/(2σ))/2.

This is also a minimax lower bound. At any fixed finite b the kick change tends to g²w as s→0 because z K₁(z) tends to one. Thus for any fixed target change, one can choose w and then s small enough to make the observation laws arbitrarily close. If w and c₁ are unrestricted, every upper limit with uniform 95% coverage over this class must be infinite with probability at least .95 at the baseline. Indeed for each threshold L choose alternatives exceeding L with total variation tending to zero, transfer the coverage probability to the baseline, and take L to infinity. A finite prior range for c₁ limits this conclusion to the allowed shifts. Large kick ratios require reducing source energy to stay in the linear regime.

| Squared mass | Horizon | Lower testing error, w=σ=1, E=10⁶ | Added kick at b=20 | At b=10¹² |
|---:|---:|---:|---:|---:|
| 10⁻⁸ | 10⁶ | .4874975 | 13.29086 | below 10⁻³⁰⁷⁰⁹²⁵⁵ |
| 10⁻¹⁶ | 10¹² | .49999874 | 13.29104 | below 10⁻³⁰⁶⁹ |
| 10⁻²⁸ | 10¹² | .5−2.51×10⁻²⁶ | 13.29104 | 13.28757 |

The full grid includes an inconclusive lower bound zero. Extremely small kicks use zK₁(z)≤2 exp(−z/√2) from the [heat integral](../../LAW-0228/transfer.md). Matching the full input-output law here means arbitrarily close under the stated finite resources, never exact at fixed nonzero s. A common spectator of the same mass can be present in the baseline to equalize free particle counts, with its coupling switched off. No thermodynamic measurements are included. Each added pole can have a positive rank-one joint residue, so that constraint does not resolve this problem.

**Control.** If c₁ is independently fixed, adding this same pole restores the wD term. At k=0 a unit-norm sin²(πt) drive on [0,1] has ‖Df‖₂=4π²/√3. The response change has norm at least w times this value minus a, even as s→0. An in-pulse fit of a slope under an assumed spectrum is weaker than this independent calibration.

## 2. A gap-free mixed experiment in finite duration

Now allow a second response, M/g=D Gₛ per unit spectral weight, with **known** sign, normalization and contact convention. The readout includes the physical feedthrough during a drive. Put

    L(s)=∏ₐ(1+a²s),   a=1,2,4,8.
    pₐ(t)=exp(−t/a)/[a(1−exp(−5))] on [0,5a], zero elsewhere.

Convolve the four densities to obtain p supported on [0,75]. Drive with f(t)=∫₀ᵗ p(τ)dτ through 75, then return to zero outside the measured interval. Read the weighted signal

    Y = 2∫₀⁷⁵ p(t) (M f)(t) dt / g.

The matched weighting converts retarded propagation to a squared Fourier magnitude. A unit step at k=0 gives cos(√s t). Averaging over the rise and the read maps the two ordered times to the full square by symmetry. At arbitrary k write v=s+k². The step output is k²/v+(s/v)cos(√v t). Therefore the single-state kernel and its transform factors are exactly

    Hₖ(s)= k²/v + (s/v) |p̂(√v)|²,
    |p̂(√v)|² = ∏ₐ [1+r²−2r cos(5a√v)]/[(1−r)²(1+a²v)],    r=exp(−5).

The exponential tilt prevents zeros. Each numerator lies between (1−r)² and (1+r)². Since F=1/L is convex (its logarithm is convex), F(s)≤(k²/v)F(0)+(s/v)F(v). Thus for every s>0

    1/L(s) ≤ Hₖ(s) ≤ k²/s + coth(5/2)⁸/L(s).

Integrate over the positive spectrum. For the continuum, first use finite bands and then the nonnegative integrated kernels. Existence of the physical mixed response with this subtraction is assumed. The [parent Bessel envelope](../../LAW-0229/force.md) gives for clearance b≥20

    0 ≤ A(b)−1 ≤ g² Y.

This upper limit requires no lower mass cutoff and no independent c₁. It does require that the mixed coefficients follow the same positive measure as gravitational exchange. The mixed signs of unrelated modes cannot be arbitrary.

**Spatial control.** In a scalar projected channel drive and receive on the same real unit L² spatial profile ψ. Parseval averages the above kernel with nonnegative weights |ψ̂|². The bound survives without a single exact Fourier mode. Set K²=∫|∇ψ|². On a cube of side ℓ, a normalized product of cos²(πxᵢ/ℓ) on centered intervals and zero outside has K=2π/ℓ. Spatial coordination and final readout are external resources. This example does not construct an exactly transverse compact tensor source, nor require information to cross the cube within the rise. A physical implementation would need prearranged drives, delayed data collection, a stress ledger and a return stage.

## 3. Precision and removal tests

For design only, the [five-mass calibration](../../LAW-0229/slope.log) gives ∫dw/L≤2.44129×10⁻⁷ (rounded up). The integral C(0)=∫dw/s=.6492127684 follows by integrating the parent threshold weights in the speed variable. Thus Y≤Y₀=coth(5/2)⁸×2.44129×10⁻⁷+K²C(0). These inputs set the expected benchmark size. Neither is needed to convert a measured Y to an upper bound. All three light poles in the grid instead contribute more than .999999 per unit weight for the selected single modes.

With four-path coefficient 4.004 log 8, require Y<τ=.01/[4.004 g² log 8]=9.03650×10⁻⁵. For independent unbiased attempts with unit sub-Gaussian error proxy, a 95% radius is h=√(2 log 40/n). Report the upper endpoint of the interval, requiring Y₀+2h<τ for joint coverage and success at the benchmark. Counts below are sufficient, without claiming optimality.

| K | Upper bound on Y at benchmark | Phase allowance in radians | Sufficient attempts |
|---:|---:|---:|---:|
| 0 | 2.72×10⁻⁷ | .0000301 | 3,635,812,853 |
| .001 | 9.22×10⁻⁷ | .000102 | 3,688,784,227 |
| .01 | 6.52×10⁻⁵ | .007215 | 46,575,291,005 |
| .1 | .006493 | .71847 | Inconclusive |

These are normalized analog readings. A bounded sign instrument would require a justified dynamic range and a saturation control. A fixed absolute uncertainty of 10⁻⁴ alone exceeds the entire signal budget. At known squared mass, unit Gaussian reports give Fisher information n Hₖ(s)² for an added weight with fixed baseline. A free additive offset is exactly confounded in this single statistic. More generally, an independent local term cI in M/g shifts Y by c since 2∫p f=1. Choosing c=−w cancels the leading contribution of a light state, leaving −wsGₛ in the mixed transfer. Its norm is at most wsT²/2 on every finite interval. The same finite-resource argument then defeats both records together. This is why the mixed contact calibration is decisive.

The [checks](check.py) use four Z3 exclusions and one satisfiable contact control plus Arb calculations. The operator, statistical and Fourier arguments are analytical. Durations, drive synchronization, spatial profiles and impact are background inputs. No count clock or emergent ruler is established here. A fundamental metric with the same records is allowed.
