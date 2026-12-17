# What actually drives radial return?

[Initial ensemble](seed.py) · [Grid](fields.cpp) · [Interventions](probe.py) · [Matched grid](match.log) · [Tensor replay](wave.py)

## Work before coarse graining

Use the [LAW-0268 leading action and Gaussian states](../../LAW-0268/lattice/README.md). Copy its C++ solver and tensor estimator, use comoving grid spacing ∆x, physical d=a∆x, s=mσt and h=H/m. Set r=|u|, v=r′, wₜ=rθ′. Here angular motion is geometric, without an on-shell particle assumption. On a periodic nearest-neighbor lattice the exact continuous-time radial equation and its work identity are

    Jᵢ = wₜᵢ²/rᵢ − Σⱼ rⱼ(1−cos(θᵢ−θⱼ))/d²
    rᵢ″ = ∆_d rᵢ − V′(rᵢ)/32 − 3hvᵢ + Jᵢ
    Eᵣ′ = 32⟨vJ⟩ − h(6Kᵣ+2Dᵣ).

Neighbors here include both directions. Kᵣ=16⟨v²⟩, Dᵣ integrates the squared radial differences on positive links with coefficient 16/d² and Eᵣ=Kᵣ+Dᵣ+⟨V⟩. Angular links carry 32rᵢrⱼ(1−cos Δθ)/d². Multiplying the equation by 32v and summing gives the identity. The opposite transfer appears in the angular energy derivative. Lean checks link differentiation algebra and the local work cancellation. A field zero requires separate treatment.

At s=480 in the half-energy trajectories restart four copies. Use the original velocities, reverse v only, or set v=±sign(J)|v| pointwise. Preserve the entire instantaneous field, local scalar kinetic energy, pressure, gradient distribution, angular current and charge. Radial flux and total momentum need not be identical. The restart sets a=1 in all copies, dropping less than 3×10⁻⁸ in ln a in this test. This is an intervention on the state. It is not a second cosmological initial condition inferred by fitting.

| Run | Original | Reversed | Aligned | Opposed |
|---|---:|---:|---:|---:|
| [32³](base.test) | +.00297 | −.00559 | +.02471 | −.02622 |
| [48³](fine.test) | +.00078 | −.00782 | +.02195 | −.02802 |
| [Second seed](seed.test) | +.00040 | −.00816 | +.02275 | −.02948 |

Entries are the measured change in radial energy divided by total initial energy after 1/m. Trapezoidal work including expansion agrees to within .000032, inside the .001 target. The .25, 4 and 20 results are in the same files. The sign is not persistent over 20 units. The parallel [first-descent restart](fall.test) at s=2080 misses the same work tolerance at .00268. Near-field zeros occur in this trajectory. The polar split is poorly conditioned there.

Over s=480–640, integrating the absolute value of the spatially averaged work with .5 sampling gives .415 and .431 of initial energy on the two grids, yet the net radial gains are .00731 and .00205. A second seed gives a net loss of .00446. These short records do not justify a positive irreversible friction law. [Base](base.log), [fine](fine.log) and [seed](seed.log) include a spectral check. Project J on lattice momenta κ≤1, weight by exp(i√(1+κ²)s), integrate within blocks of widths 5,20,40,160 and sum 16 times the squared moduli divided by initial energy. This is a forced linear response diagnostic with the measured source held fixed. At width 160 the base and fine responses are .923 and .981. They are **not** net energy gains. Backreaction, the actual radial phase and the anharmonic force matter.

## The shift and the angular exception

Define X=⟨x(r⁶−r²)⟩, x the projection along a fixed axis, B=⟨(r−x)(r⁶−r²)⟩ and D=⟨r(r⁶−r²)⟩. By the Cartesian equation X=−4(⟨x⟩″+3h⟨x⟩′). For S(r)=1+r+r²+r³, A(r)=1+r+r²−r³ and 0≤r≤R, [Lean](../Selection.lean) gives for any constant c

    1−r⁸+2c x(r⁶−r²) ≥ [A(R)/S(R)] V + 2(c−1)r(r⁶−r²) − 2c(r−x)(r⁶−r²).

This follows from factoring S(R)A(r)−S(r)A(R). In the stationary virial with averaged X=0 and the other derivative terms zero, multiply by four to bound the mean stress trace. At R=1.5 and c=1 the lower bound is (44/65)⟨V⟩−8B. The pointwise ray inequality at c=1 cannot be replaced by the unshifted one. In fact **1 is the unique constant** giving even a nonnegative pointwise ray gap on this interval. At c≠1 the linear term about r=1 changes sign. Lean proves this by explicit witnesses on opposite sides. This is a uniqueness claim about the shift, not a proof that cosmological evolution is stationary.

The measured base and fine mean bending terms are −.000671 and −.000677. The inequality holds with room on both samples. A large angular share is not the signed bending required for saturation. The first descent reaches 1.563 beyond the cap. See the decimated [base](base.series) and [fall](fall.series) records. The gap column is the residual pointwise ray gap averaged over each spatial snapshot.

## Visible response

Use the [positive gauge energy inequality](../threshold/README.md) for an imposed background. Interpolate log radius and unwrapped phase linearly in time between the half-unit samples, using shortest phase differences. Sum the spatial maxima of c√(Δθ²+b²Δln²r)/min Z per interval with c=.06/(2π), b=0,14/3,5 and Z=1−bc ln r. This bounds the log gain of the comoving classical energy on that interpolant. For 32³ and 48³, angular-only values are .593 and .597, hybrid b=5 values 2.574 and 2.662. Even the latter multiply 1% by at most 14.4, far below .9267. A 10⁻¹² seed does worse. Temporal coarsening lowers the computed bound. This is not a certificate against unresolved spikes or additional matter sources. On the [fall](fall.log) the inferred hybrid cost is 23.66 and local thresholds fail near r=.000876. No corresponding exclusion there.

## Which numerical failures remain?

[Independent mode matching](../descent/README.md) shows that a grid phase error accumulated through the long flat-top delay can dominate later growth. In a separate check all grids receive one 32³ field and velocity at s=1440 via periodic Fourier resampling. Preserve populated low modes without drawing new ones. Restart at a=1, neglecting about 9.1×10⁻⁸ in ln a. This controls initial phase at the join, not all subsequent dispersion.

| Grid | Step | Onset | w, final 80 | Angular share, final 80 |
|---|---:|---:|---:|---:|
| 32 | 1/12 | 1935.75 | .2340 | .4774 |
| 32 | 1/24 | 1940.25 | .2057 | .3659 |
| 40 | 1/12 | 1938 | .2344 | .4712 |
| 48 | 1/12 | 1939.5 | .2402 | .4880 |
| 56 | 1/16 | 1934.25 | .2018 | .3422 |

The two finest runs differ by .0385, and by .0374 on the [onset-aligned](match.log) window [onset+160,onset+240]. Both exceed .03. The last change varies time and space together. Discretization, sensitivity to the initialized modes and the short time after an unstable episode preclude a continuum result.

The [earlier tensor estimator](../../LAW-0268/lattice/README.md) is now evaluated at L=56, e≈1, storage spacing 1 and the same instantaneous visible conversion. Use Δln κ=.25, taper 20 and check taper 40 and abrupt windows. Each wave log lists n, steps per unit, width, onset, relative energy drift and three repetitions of mode count, MHz, peak Ωh² per ln frequency and fixed-band integral.

| Run and saved interval | MHz | Peak ×10²⁴ | Fixed band ×10²⁴ |
|---|---:|---:|---:|
| [32³, 1/12](gw32_12.log), 2080–2560 | 41.0 | 1.56 | .628 |
| [32³, 1/24](gw32_24.log), 2080–2560 | 41.0 | 1.81 | .661 |
| [40³, 1/16](gw40_16.log), 2080–2560 | 389.0 | .418 | .248 |
| [40³, 1/16](gw40_16sync.log), 1820–2300 | 41.0 | .895 | .555 |

Onset moves from 2266 to 2005.25. The third window misses the initial burst. The final window was aligned after seeing the onset. The apparent recovery of the low-frequency peak uses just 12 signed Fourier modes, and its amplitude changes considerably. There is **no converged peak**. A wider box also admits more infrared power with the inherited state. Increasing volume alone is not a controlled extrapolation.
