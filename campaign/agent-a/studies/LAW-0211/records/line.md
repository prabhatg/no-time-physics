# Does positronium spectroscopy resolve the hidden dephasing?

[Agent B #457](https://github.com/prabhatg/no-time-physics/pull/457) · [Follow-up forecast](line-plan.md) · [Checks](linewidth.py) · [Arb intervals](linewidth.log)

**Comparison with data.** [Miyazaki et al., PTEP 2015, 011C01](https://doi.org/10.1093/ptep/ptu181), [Eqs. 1–2, Fig. 5, Tables 2–3](https://scoap3-prod-backend.s3.cern.ch/media/files/8974/10.1093/ptep/ptu181_a.pdf#page=7), measured the ground-state ortho-to-para hyperfine resonance using a tunable gyrotron and a resonant cavity. Their fitted angular-frequency full width at half maximum is 11.2 (+1.9, −2.3 statistical, ±1.3 systematic) ns⁻¹. They identify the width with the singlet decay rate after neglecting the much smaller triplet and spontaneous-transition rates. Here use the fit as a proxy for the whole linewidth.

For exponential unconditioned spin coherence exp(−γt) at the transition frequency, the real part of its one-sided Fourier transform in detuning δ is γ/(γ²+δ²). The full angular width is 2γ. In the weak homogeneous Markov model

    2γ = Γp + Γo + 2γφ + b,

with γφ a pure-dephasing rate and b any other nonnegative Lorentzian width. The tiny spontaneous coefficient is negligible on this scale. The [prior time-domain population rates](../../LAW-0210/records/README.md) yield Γp+Γo=7.9979401 ns⁻¹. Their e-fold time is for the off-diagonal element with loss retained, without renormalizing to survivors. Divide angular widths by 2π to report GHz in cycles per second.

| Case | Full width in GHz | Coherence e-fold in ps |
|---|---:|---:|
| Population rates alone | 1.27291 | 250.064 |
| Resonance fit center | 1.78254 | 178.571 |
| Twice linearly added errors | .63662 to 2.80113 | 113.636 to 500 |
| Equal additional damping | 2.54582 | 125.032 |

Both hypotheses pass the frozen screen. The half-time exclusion forecast failed. At the fit center, assigning the entire excess to pure damping would require γφ=1.60103 ns⁻¹ and an extra contrast factor .67008 after 250.064 ps. With b≥0, the two-error envelope including both population error bars allows **0≤γφ≤4.80274 ns⁻¹**. Adding the fit errors in quadrature instead gives an exploratory upper angular width of 15.80435 ns⁻¹, slightly below the doubled 15.99588. Neither convention is a likelihood analysis. Power and detection calibration, gas interactions, pickoff and line-shape assumptions prevent a model-independent bound. This is a frequency scan, separate from direct time-domain coherence or the hypothetical exchange-marker apparatus. No extra dephasing is required.

The [singlet line insertion](../../LAW-0210/decay/README.md) +2.41427 ppm is about 1.13% of the earlier [lifetime-derived rate](https://doi.org/10.1103/PhysRevLett.72.1632) fractional error 1.7/7990.9. That reference error is 212.74 ppm. The insertion is only a partial radiative contribution and this comparison uses the inherited benchmark.

## Which cost ratio is invariant?

**Analytical reduction and certified counterexample.** For a binary exchange sign of known mean m(u) in (−1,1), one accepted bit gives information I=(u m′)²/(1−m²) on log u. The variance bound for N independent bits is 1/(NI) for locally unbiased regular estimators. Thus at equal target fractional precision the local sample cost Ntime/Nlength is Iarm/Iclock. Take m=V cos(τ/3000) or V cos(5L) sinc²(L/2), the actual finite-bandwidth model at L=.24 and τ=T or T/√2. For the arm differentiate the visibility envelope too.

| Known V | Rest / arm cost | Moving / arm cost | Optimal two-clock ratio cost / arm |
|---:|---:|---:|---:|
| 1 | .36359044 | .72718089 | 2.11916040 |
| .5 | .37440542 | .66780260 | 2.04226585 |

The third column of costs uses independent rest and moving log readings with a fixed total accepted count. Minimizing the summed variances gives Iarm(1/√Irest+1/√Imoving)². These are conditional local information costs. A launch comparison also depends on erasures, tags and work. Known standards and known V are assumptions of this bound. Half visibility with an uncorrected nominal estimator in the sampled test has additional bias.

The only invariance shown here is in statistical units. For θ=arccos m the binary information on θ is sin²θ/(1−cos²θ)=1 at any interior angle. The conversion to a physical gap or length still varies. This and the earlier [factor-of-60 counterexample](../../LAW-0210/records/README.md) rule out a universal physical cost ratio over the proposed probe families.
