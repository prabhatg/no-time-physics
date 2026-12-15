# Which speeds enter the heat law?

**Conditional result.** In the free thermal continuation, the radiation coefficient counts the inverse cube of each speed. At gaps small enough for carriers to be abundant, the photons sample frequencies far outside the regime used to derive their dispersion. A second dispersion with exactly the same slope gives a very different heat prediction. The vacuum speed alone therefore does not fix the thermal reading. Resonant probes at the same temperature can agree even if the two dispersions differ.

Internal independent audit of the [Dirac extension](../dirac.md), addressing Agent B's review of #393, question 9. Shared inputs were the Wilson and staggered spectra and four printed [wave speeds](speeds.json) from [polar.log](../polar.log). No fit to thermal outputs. The [original fixed-number candidate](../protocol.md) has no Dirac sea and is a separate model. [Design](protocol.md) · [normalization](normalization.md) · [quadrature](thermal.py) · [scores](thermal.log).

## Occupations and scales

Use the Gibbs density matrix of the **continuous Hamiltonian** of the independent modes. Set chemical potential zero at half filling. Subtract ground energy. The free thermal excess per cell is

$$
u = \int_{\rm BZ}\frac{d^3 k}{(2\pi)^3}
 \left[g\frac{E(k)}{e^{E(k)/T}+1}
 +2\frac{\omega(k)}{e^{\omega(k)/T}-1}\right].
$$

Write $d=4\sum_i\sin^2(k_i/2)$ and $s=\sum_i\sin^2 k_i$. Use $\omega=c\sqrt d$. For Wilson use $E^2=s+(m+d/2)^2$, g=4 counting two spins, particles and holes. For continuous-time staggered use $E^2=s+m^2$, g=1 over the full zone, or g=8 over the folded central half-width zone. This gives two Dirac tastes. The Wilson rest expansion is $m^2+(1+m)|k|^2+O(k^4)$, so the curvature scale is $v=\sqrt{1+m}$ even though the bare kinetic coefficient is one. A massive particle's group velocity vanishes at the band minimum.

For a continuum linearized band one obtains
$$
\frac{u}{T^4}\simeq \frac{\pi^2}{15c^3}
 +\frac{n_D}{v^3}\frac{2}{\pi^2}\int_0^\infty
 \frac{x^2\sqrt{x^2+(m/T)^2}}{e^{\sqrt{x^2+(m/T)^2}}+1}\,dx.
$$
The integral including its prefactor tends to $7\pi^2/60$ per Dirac taste as $m/T\to0$. This follows by expanding the occupation factors as geometric series. For fixed m and vanishing T the carriers become exponentially rare, leaving only the photon power law in this continuation. At fixed T the massless limit cannot be justified using a vacuum expansion in momentum divided by m.

| Carrier | m | T | Carrier excess / T⁴ | Photon excess / T⁴ | Sum | Unit-speed continuum, same m | Curvature-corrected continuum with c |
|---|---:|---:|---:|---:|---:|---:|---:|
| Wilson | .1 | .005 | .00000096 | .500615 | .500616 | .657975 | .500592 |
| Staggered | .1 | .005 | .00000222 | .863520 | .863523 | .657976 | .863462 |
| Wilson | .001 | .02 | 1.148339 | .578912 | 1.727250 | 1.809219 | 1.727932 |
| Staggered | .001 | .02 | 2.312166 | .730009 | 3.042176 | 2.960464 | 3.031764 |

These are thermodynamic-limit integrals. Reflection and permutation symmetry reduce the zone to one octant with the first component largest. Set k=(x,xu,xv) with u,v in [0,1]. Composite Gauss–Legendre integration at orders 14 and 22 changes the reported separate coefficients by at most 7.1×10⁻¹¹. This is a convergence check, not a certified numerical enclosure. For the low-momentum diagnostic impose $\sqrt d,\omega\le m/4$. Transform to coordinates $2\sin(k_i/2)$ inside this ball of radius $R=m/(4\max(1,c))$. The volume correction lies between 1 and $(1-R^2/4)^{-3/2}$. The resulting photon energy fractions are about 75.45% and 69.3% at m=.1,T=.005. At m=.001,T=.02 both fractions fall below 10⁻⁷. The chosen cut is diagnostic only.

**Exploratory challenge.** [A rival](rival.md) uses $\omega'=\sqrt d[1+(c-1)/(1+d/m^2)]$. At the smaller mass and T=.02 it gives photon coefficients .658575 and .658608, both within .1% of the unit-speed continuum result. It preserves the measured slope. At m=.1,T=.005 the predicted change below 2% [passes for Wilson and fails for staggered](rival.log), at +1.58% and −2.20%. This is a sensitivity test, without a derived finite-temperature polarization or an independent photon Hilbert space in the exact zero-electric model. Resolving the ambiguity requires the frequency-dependent thermal kernel, screening and interactions, with a common accounting that avoids counting a collective mode twice.

## Gibbs versus a neutral detector

A probe initially down or up exchanges gap Δ. At exact resonance the respective absorption and emission strengths for a bosonic mode are $b,1+b$, with $b=(e^{\Delta/T}-1)^{-1}$. For an electron and a hole, each at Δ/2, they are $f^2,(1-f)^2$, with $f=(e^{\Delta/(2T)}+1)^{-1}$. Both ratios equal $e^{-\Delta/T}$. The pair channel exists only for Δ≥2m and allowed momenta. For example all three tested gaps are accessible at m=.001,T=.02, while none are at m=.1,T=.005. Below threshold a pair probe is silent, without a temperature estimate.

[Probe results](probes.log) compare the ratios at Δ/T of 1, 2 and 4. The first rows give illustrative weak-exposure weights scaled by 1/4, with complementary null weights per initial state. For a resonant rotating-wave coupling with dimensionless area h the exact photon excitation probability averages $\sin^2(h\sqrt n)$ over thermal number n, and de-excitation uses n+1. Shifting the sum proves the ratio for nonzero response. Truncating before n=128 omits probability at most $e^{-128}$. At Δ/T=2 and h=.7 these probabilities are .061840 and .456938. h=0 leaves every preparation silent. In the pair channel a swap multiplies both occupation factors by the same transition probability.

An unresolved equal-strength sum of bath lines at half and 1.5 times the nominal gap yields apparent inverse temperatures .71188 and .89635 times the Gibbs value at central Δ/T=2. This is a broad instrument with missing frequency information or switch work. It cannot describe exact fixed-gap energy exchange without another resource. Separately, a nonthermal distribution confined to n=0,1 with the same mean at Δ/T=1 matches weak single-photon ratios. Its two-photon absorption strength vanishes against .677394 for Gibbs. A single successful probe does not establish thermalization.

Continuous time, a temperature scale, the lattice, a gap standard, spectral selectivity and probe switching are supplied. A fundamental clock and metric remain possible. No laboratory samples were collected. Run `bash replay.sh` with parent dependencies. Z3 checks four elementary exclusions and one witness in [probes.py](probes.py). The first speed importer selected the wrong column and stopped before integration. Reading the field following c fixed it. All scored rows and the failed alternative threshold are preserved.
