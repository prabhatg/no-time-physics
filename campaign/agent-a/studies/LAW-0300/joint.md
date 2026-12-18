# What counts as a quiet vacuum?

[Forecast](joint-plan.md) · [Likelihood](cone.py) · [Integration](joint.py) · [Results](joint.log)

Use $\hbar=c=1$, Einstein conversion $A=8\pi/3$ and $G=\ell^2$ as an input. The [parent normalization](../LAW-0299/scale.md) gives $\alpha=A(G/\ell^2)s$ with s the rms action per square-root expected count. Neither changing s nor taking a regular grid determines G. If each event contributes an independently fluctuating signed unit to a long-wavelength curvature coefficient as well as to the vacuum term, one still needs the mean curvature coefficient. For example a cell action $c_R\ell^2 R$ yields $G=\ell^2/(16\pi c_R)$ by continuum matching. Reducing only the active fraction while requiring those same active sites to supply curvature replaces $c_R$ by $f c_R$ and actually makes $\alpha\propto1/\sqrt f$ at fixed microscopic coefficient. This is a rival to holding G fixed. No microscopic derivation of $sG/\ell^2<.017$ follows. [Local compensation](count.md) achieves suppression by cancellation with a different covariance, an imposed frame and no derived gravitational source.

## Counting and likelihood

In a specified physical past cone of mean count $\mu=\mathcal V/\ell^4$ the Poisson law P has count and centered-action variance μ. Independent thinning T leaves total count unchanged and gives active variance $f(1-f)\mu+f^2\mu=f\mu$, hence $\alpha=A\sqrt f$. Deterministically weighting every centered count by $\sqrt f$ gives the same large-count Gaussian histories. These differ at a detector measuring total counts.

Use the inherited [eight summaries and data sources](../LAW-0298/cone.md) conditional on fixed early physics, flat FLRW, fixed densities, acoustic scales and independent likelihood blocks. Six supernova inverse rates use their supplied rounded correlation matrix. DESI and Planck supply one distance ratio and one acoustic angle. Set $b\sim U(.55,.85)$ and interpolate the change in squared expansion at log redshift 1, .5, 0 through 0,X,Y. With dimensionless past four-volumes V at 1 and W at .5, $X=\alpha U/\sqrt V$, $Y=(XV+\alpha\sqrt{W-V}Z)/W$ for independent standard normals U,Z. W responds to X. Failed expansion gets zero likelihood. Constant Λ has X=Y=0.

At a draw in b,X,Y the exponent is $-c/f$ where $2A^2c=VX^2+(WY-VX)^2/(W-V)$. The density includes $W\sqrt{V/(W-V)}/(2\pi A^2 f)$. Integrating $e^{-c/f}/f$ up to F yields $E_1(c/F)$ under a uniform prior, or $[e^{-c/F}-e^{-c/f_{\min}}]/[c\log(1/f_{\min})]$ under a log prior. Reuse the [parent mixture method](../LAW-0299/alpha.md) with new scramble seeds, 12 proposals, 16 versus 32 nodes and 6 versus 10 repetitions. Small-f values assume many active events. No perturbation calculation, raw survey likelihood or independent replication is implied.

| Model | Relative evidence after propagation screens | Median f | 95% upper f |
|---|---|---|---|
| Constant Λ | 1 | — | — |
| P | 0.000001497 | 1 fixed | — |
| T uniform [0,1] | 0.00001884 | .001842 | .53287 |
| T log-uniform [10⁻¹⁰,1] | .1943 | 8.25 × 10⁻⁹ | 1.77 × 10⁻⁶ |
| Translated regular R below | < 4 × 10⁻³¹ conditional envelope | — | — |

These are numerical ratios to $Z_0\simeq.0001150005$. The primary T forecast holds. The two previously quoted amplitude upper limits map to .000286 and .000000918 **only for those amplitude priors**. A uniform f weights large amplitudes more heavily. At large f the two-innovation density has a broad $1/f$ tail. The posterior is conditional on T despite its low relative evidence. Integration scatter in the log does not quantify model uncertainty.

## Literal translated D4 counterexample

This is a specified flat proxy, not a construction of D4 in an expanding spacetime. Match a flat truncated cone to the first FLRW four-volume and use the same density conversion for X. In the root frame rotate the two coordinate pairs by 45 degrees. In units $a/\sqrt2$ coordinates are integers of common parity. Translate uniformly in a primitive cell. Time layers have unit spacing, spatial spacing two and alternating offsets. Let L be the height of a backward light cone with planar base. Then $\mu=\pi L^4/24$. Given the layer phase, the spatial mean of the count is
$$m(u)=\frac{\pi}{6}\sum_{j=0}^{L-1}(j+u)^3,\quad 0\le u<1$$
for integer L. For real L sum over $0\le j+u<L$. The leading centered term is a uniform sawtooth of width $\pi L^3/6$ from the last slice. Spatial variance is subleading. For a sphere of radius r the nonzero spatial Fourier coefficients up to translation phase are
$$\frac{\sin(\pi r|k|)-\pi r|k|\cos(\pi r|k|)}{2\pi^2 |k|^3}.$$
The squared inverse fourth-power sum is bounded using max-norm shells by $24\zeta(2)+2\zeta(4)$. By Parseval and the triangle inequality the conditional spatial rms for the whole cone is below $10L^2$ at large L. Consequently $\operatorname{Var}N=\pi^2 L^6/432+O(L^5)$ and $A\sqrt{\operatorname{Var}N/\mu}\sim3.49991L$. Regularity alone fails the quiet-count forecast for this geometry.

Locking the apex to a layer and taking integer L removes that random phase term when centering on the conditional spatial mean. Even then a pair of opposite unit harmonics adds coherently because the alternating spatial shift cancels the alternating cosine. Its rms is asymptotically $\sqrt2 L^2/(4\pi)$, giving limiting amplitude at least 2.6058. Noninteger phases can suppress this particular harmonic. A smooth window or subtraction of a different mean changes the test.

**Adversarial upper envelope.** Take $L\ge10^{55}$ in the physical first cone, so $X=A(N-\mu)/\sqrt{\mu V}$ with $V<1$. Outside probability $100/10^{40}$ the spatial residual is bounded by $10^{20}L^2$ by Chebyshev. For $|X|\le10^6$ the conditional mean must therefore be within $(10^{20}+10^{10})L^2$ of μ. On the phase circle cut at the base jump its derivative is at least $\pi(L-1)^3/6$ by the sum of squares. This gives the anti-concentration term in the script. Large negative X prevents expansion at .5. For $X>10^6$ any viable Y has $Y>-b^2$ and $F^2(t)\ge2tX$ through $t_b=\log(1.295)$. The resulting DESI ratio is below .1, costing more than 1000 in half chi-square. Divide the probability plus this likelihood tail by $10^{-4}<Z_0$. The bound needs no Gaussian approximation for R or second-cone independence. It applies only to the stated equal-volume proxy and fixed likelihood. Setting the fluctuation to zero by hand would instead score 1.

## Propagation as a necessary screen

The [tree scalar proxy](../LAW-0299/scale.md) for R gives $E^2=p^2-Cp^6$ with $C=(1-\sum n_i^6)a^4/240$. The conservative $a=\ell$ convention in the script gives $C\le1.672\times10^{-79}$ GeV⁻⁴. Literal site volume $2a^4=\ell^4$ halves that. P and T assume zero coefficient. The subluminal sign does not induce ordinary superluminal photon decay. Even reversing the sign and leaving electrons conventional, the [1.4 PeV LHAASO scale](https://doi.org/10.1103/PhysRevLett.128.051102) gives $Cp^6/(4m_e^2)\le1.21\times10^{-36}$. A universal neutrino shift is invisible to flavor oscillations. Even assigning C/2 to a flavor-changing term gives at most $6.0\times10^{-35}$ of the [IceCube dimension-eight benchmark](https://arxiv.org/pdf/0801.0287) of $1.4\times10^{-45}$ GeV⁻⁴. These are hard consistency screens, not additional likelihood factors or constraints on lower-order radiative terms. All pass. The largest group delay fraction is $5Cp^4/2$, below $4.2\times10^{-67}$ at 1 TeV and $4.2\times10^{-55}$ at 1 PeV in the conservative convention. Fermi, CTA and IceCube timing would see effectively zero in this approximation.

[Bombelli, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0605006) rule out extracting a preferred direction equivariantly from Poisson sprinkling. That result alone does not prove uniqueness of every Lorentz-invariant point process. The D4 relation uses a specified lattice, field operator, direction and window. Changing the count window changes the amplitude without moving the dispersion. A fundamental metric can carry precisely these same rules. No metric-independent unification test has been established.
