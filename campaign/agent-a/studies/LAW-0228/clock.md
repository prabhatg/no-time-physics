# Time, distance and phase from the same crossing

[Design](followup.md) · [Count calculations](order.py) · [All cases](order.log) · [Finite aperture](annulus.md) · [Angular calculations](annulus.py) · [Results](annulus.log)

## Local records

Use two flat four-dimensional regions joined by a single impulse

    ds²=2du dv−dX²+2f(X)δ(u)du²,    f=4GE F.

A null crossing has v_in=v_out+f. Choose the geodesic through the central tag as reference and remove constant and linear terms by matching the two frames. The measured double difference cancels them anyway. An incident wave exp(−ip v) acquires phase φ=−p f. This assumes minimal propagation and a phase reference. Consider two paths containing one ray at each opposite point versus two through the center. Remove known free propagation phases, recombine coherently and record the sine quadrature of the phase difference. No preparation or erasure device has been built.

Tips P,Q at u=−h,+h on the axis bracket three marked crossings at 0, ±r on one transverse line. The two proper halves on the axis are τ. For each waist tag at x and arbitrary incoming v read

    U=T(P,M)²=2h(v−vP)−|x|²,   V=T(M,Q)²=2h(vQ−v+f(x))−|x|².
    C=U+V,   g=2r,   ω=p τ/(2h).
    φ₊+φ₋−2φ₀ = −(ωτ)[C₊+C₋−2C₀+g²]/τ².

The beat uses dv/dτ=τ/(2h) on the flat axis. The longitudinal offsets cancel separately even for moving tags. The observer needs a calibrated local beat ωτ and a guarantee that the central event is the transverse midpoint on the same impulse. No equality of the v labels is assumed. [Lean](Transfer.lean) checks the cancellation and conversion.

**Duration.** For a flat Poisson order, each wing count has mean proportional to the fourth power of the chord time. Take fourth roots of count ratios for duration ratios. This measures intervals between named events. It does not integrate the proper time of an unobserved moving clock.

**Length.** Two tags on the common null plane have squared spacelike interval g² even when their v labels differ. Read the shared count of the two incoming intervals in addition to their sizes. With the same normalization of volume and U=U₊, W=U₋, the [overlap construction](../LAW-0227/markers/README.md) gives

    J₀=z²[1+2(U−z)(W−z)/(UW−z²)],     g²=(U−z)(W−z)/z.

Invert on 0<z<min(U,W). The gap increases with each squared duration and decreases with the overlap. No wavelength or propagation time is substituted for the transverse gap. Removing overlap admits, for example, a flat sum mimic with r² reduced by the factor 1−κ/2 at h=1. Both readers assume labels, uniform sampling, flat wings and dimension. Absolute units still require calibration. The independent [trajectory attack](markers/README.md) shows that even finite energy can hide durations .8 to 1 and midpoints .7 to 1.3 behind identical endpoint tags. Its refined certificate needs 257 subintervals and 10¹⁵ reference exposure in the hardest reported passing design.

## Precision and false positives

With τ=h=1, r=.25, f=κx²/2, κ=0,±.25 and ωτ=16 the predictions are 0 and ∓.5 radians. Test opposite shifts 0,±.05. All seven count means exceed .1λ for reference expectation λ. A Poisson union bound gives relative tolerance √(30 log(560)/λ) at joint failure ≤.025, including dependent overlaps. Monotone inversion and interval propagation give worst bounds at λ=10¹² of 6.890×10⁻⁶ relative duration, 4.873×10⁻⁵ relative length and .001224 radians in inferred phase. These are design bounds per case.

Independently missing outcomes scored zero, efficiency η=.8, give a sine estimate after dividing by η. At M launches its additional .025 failure radius is √(2 log(80)/M)/η. At M=10⁶ the total sine residual bound is .004924 at ≥95% joint coverage. Ten thousand attempts fail the .01 precision gate even at perfect geometry. The .01 radian goal locally near ±.5 is met at the larger design by the inverse sine derivative (<1.16 over the error interval). The output column total_01 tests the sine residual itself. Dephasing, selective loss or an independently generated phase can erase or imitate the signal. A sine cannot distinguish φ from π−φ. A second quadrature still leaves 2π aliases. With visibility V and independent loss the Fisher information per trial is ηV²cos²φ/(1−V²sin²φ) at regular points. A free additive phase makes the two-parameter information singular.

## Exterior curvature and the failed weak probe

Average the opposite-point test over a circle of radius a=.25 about a point at impact b. With 4GE=1 and p=32 the angular mean of log distance is log b. For [the proposed exchange](transfer.md) the residual is

    2p∫ K₀(√s b)[I₀(√s a)−1] dν(s).

The sign reverses for negative exchange. It vanishes for a harmonic exterior. The sampled phase must be unwrapped before averaging. For N evenly spaced points the five-mass alias error is bounded by

    2p[−log(1−(a/b)ᴺ)/N + (2a/b)ᴺ 25/(B(b/2)²)].

Only multiples of N remain. The positive series gives Iₙ(ma)≤(2a/b)ⁿIₙ(mb/2). Bound the sum of absolute massive harmonics by K₀(mb/2) at the closest point of that enlarged circle. Use ∫ K₀(√s d)ds=2/d² and the density bound. Unrestricted external harmonic tides can mimic a finite stencil.

| b | Five masses | Single pole | Massless leakage with four points |
|---:|---:|---:|---:|
| 2 | .342448 | .498953 | .003907 |
| 4 | .0009933 | .0002423 | .0002441 |
| 10 | 3.299×10⁻⁹ | 4.87×10⁻¹⁴ | 6.25×10⁻⁶ |

At b=2 sixteen points bound aliasing below 2.1×10⁻⁷. At b=10 the massless leakage alone can dominate the target. The previous count precision used a quadratic local profile. It is not a measured noise floor for this circular experiment.

**Resource failure.** In this frame E=1/(4G) and p/E≈435.1. Even allowing the rms packet width to reach a, transverse momentum spread divided by p is ≥1/(2ap). Multiplying by p/E gives a floor of 27.19 independent of p. Thus reducing p (including choosing h=τ larger at fixed beat) cannot simultaneously give a weak spectator by this momentum criterion and a narrow angular distribution. This is a single-packet, fixed-scale screen. A many-probe scheme would need a new energy and coherence audit. No backreacting solution or feasible detection follows. A fundamental impulse metric with the same sampling and propagation gives identical records.
