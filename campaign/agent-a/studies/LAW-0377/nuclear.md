# Can the same mass derivative pass two clock searches?

[Local plan](nuclearplan.md) · [Arb code](nuclear.py) · [Results](nuclear.log)

**The full-halo injection is in tension with the published thorium sensitivity on the specified nuclear model.** The 4.79-day signal would be about 1.60 kHz at the lower of two assumed nuclear enhancements. A photon coupling can cancel that shift, but it then produces a large optical signal. The strength of the nuclear response remains uncertain. A weaker response or less local dark matter changes the decision.

## Same energy derivative for spectroscopy and mechanics

Use the scalar of [0374](../LAW-0374/force.md) with reduced Planck mass M, σ = dφ/M and local derivatives with respect to σ. Set the light-quark and electron mass derivatives of their logarithms to one, the QCD scale derivative g to 2/9, and the log fine-structure derivative p initially to zero. For a nuclear gap write

$$
E_N=\Lambda F(\hat m/\Lambda,\alpha),\qquad
k_q=\partial_{\ln(\hat m/\Lambda)}\ln F,\quad k_\alpha=\partial_{\ln\alpha}\ln F .
$$

The first derivative of a stationary level is the expectation of the derivative of its Hamiltonian. A gap takes the difference between levels, including binding. The response of the gap is $q_N=g+(1-g)k_q+p k_\alpha$. Thus the two absolute nuclear mass coefficients at fixed α sum to one in this model. Using two independently large, same-sign enhancements would violate common energy scaling. Strange, isovector and crystal shifts beyond F need independent calculation. Approximate Sr by $m_e\alpha^2$ times a relativistic factor of log slope .06 (see [clock coefficients, Table 13.1](https://escholarship.org/content/qt4kj855nz/qt4kj855nz_noSplash_fd324820b17553e695f51ddc673c90cf.pdf)). The measured nuclear-to-Sr ratio has derivative

$$
K=(1-g)(k_q-1)+p(k_\alpha-2.06).
$$

A common mass rescaling gives K=0 for g=1, p=0. A clock measures the ratio. A mechanical test instead uses the derivative of the entire atomic energy. For a free atom with ground charge $q_0$, ground energy $E_0$ and gap $E_N$ the change in charge per unit mass is
$\Delta q=E_N(q_N-q_0)/(E_0+E_N)$.
With $q_0=.29$, $E_0=229\times931.5$ MeV, $E_N=8.36$ eV and $k_q=10^4$, the change is $3.05\times10^{-7}$. The fractional solar differential acceleration under the assumptions below is only $1.71\times10^{-19}$. Enhancement of a small binding difference does not give the entire atom that enhancement. These are illustrative free-atom inputs. A crystal line has additional host and electronic responses, and a source changing its own stored excitation also needs the energy donor and recoil accounted for.

## Existing measurements and a conditional screen

[Arakawa et al., Nature Communications, 18 December 2026](https://doi.org/10.1038/s41467-026-79638-8) report a search with the thorium isomer. The numerical comparison uses [preprint v1, Sec. III.3 and Supplement, Fig. 4 on p. 7](https://arxiv.org/pdf/2602.16804v1#page=7). Their twelve epochs use a Sr reference. Their two sensitivity magnitudes are scenarios owing to substantial nuclear uncertainty. Here they are applied to the quark derivative at fixed QCD scale. Adopt a deliberately loose **400 Hz** graphical envelope above the red pointwise amplitude curve around the test mass. This is a visual screen. The authors form that curve from a noise percentile, distinguish it from a global detection threshold, and note the blind spot near a one-day period. We have no raw response matrix or injection coverage. We do not read a fitted limit at a single pixel.

Choose $m=10^{-20}$ eV, $M=2.435\times10^{27}$ eV, $d=10^{-6}$ and $\rho=f(0.4\ {\rm GeV/cm^3})$. With $\hbar=c=1$, energy density $m^2\phi_0^2/2$ gives $\sigma_0=d\sqrt{2\rho}/(Mm)$. This normalization is larger per d by √2 than the field convention using $\sqrt{4\pi G}\phi$. For full density f=1 it gives $1.01818\times10^{-16}$. The peak at line b is $\nu_0 K\sigma_0$ with $\nu_0=2.02040729870118\times10^{15}$ Hz. A two-hour rectangular window would retain .99950 of the amplitude. Spectral fitting and irregular epochs need their actual windows. Use the authors' factor of three for stochastic field amplitude once, comparing the nominal peak with 1200 Hz. The table is for p=0.

|Assumed quark derivative|K|Signed peak in Hz at f=1|Screen on absolute d times √f|Predicted annual term in Hz|
|---:|---:|---:|---:|---:|
|10000|7777|1599.84|7.501 × 10⁻⁷|−.0014503|
|−10000|−7778.56|−1600.16|7.499 × 10⁻⁷|+.0014506|
|100000|77777|15999.85|7.500 × 10⁻⁸|−.0145044|
|−100000|−77778.56|−16000.17|7.500 × 10⁻⁸|+.0145047|

The signs use a positive reference field peak. The halo phase is unknown. At f=.01 the lower enhancement passes this sensitivity check and the higher one still fails. At $k_q=5000$ the fixed-α full-density peak is 800 Hz, below the same screen. The coherent halo and the quasistatic solar solution are assumed to superpose on a free, unscreened field. Static free-fall limits alone do not imply the halo signal.

## Can changing the electromagnetic interaction hide it?

In the semi-classical [2025 thorium estimate](https://doi.org/10.1038/s41467-025-64191-7), $k_\alpha$ is about 5900 with quoted uncertainty 2300. It is **not** a measurement of $k_q$. For $k_q=10000$, taking 5900, a slope p of −1.3186 cancels K. That same choice predicts a fractional Yb⁺ E3/E2 peak of $9.33\times10^{-16}$ from its leading coefficient −6.95. The slope changes other charges as well.

**Exploratory additional test.** [Filzinger et al., Fig. 2 and p. 4](https://arxiv.org/pdf/2301.03433#page=4) give a $2\times10^{-17}$ optical amplitude envelope above the inverse data span, including the test frequency $2.418\times10^{-6}$ Hz. They also apply the stochastic factor of three in the coupling conversion. Use the two amplitude envelopes separately, with one such correction each. Put $s=|\sigma_0|$, allow an additive optical coefficient n of magnitude at most .0031 as an illustrative [0374 radius allowance](../LAW-0374/drift.md), and test $|k_\alpha|\le8200$. The latter is a scenario range without an assigned coverage probability. Both screens require

$$
 |K|s\le1200/\nu_0,\qquad |-6.95p+n|s\le6\times10^{-17}.
$$

For $|k_q|\ge10^4$, the triangle inequality eliminates **every** p,

$$
 (7777-8202.06\times.0031/6.95)s
 \le 1200/\nu_0+8202.06\times 6\times10^{-17}/6.95 .
$$

This yields $|d|\sqrt f\le8.399\times10^{-7}$ rounded outward. Thus even a free electromagnetic slope fails to rescue the full injection in this model. At d=10⁻⁶ one needs f below about .706 or a change of assumptions. Additional unmodelled terms in K of magnitude about 1245 could erase the margin. The two searches were not simultaneous. Their window functions, common stochastic amplitudes, optical size effects, nuclear matrix elements, material environment and halo all require a joint analysis before assigning confidence. This is a comparison with published sensitivities, **not a new exclusion or a detection**.

## Held-out annual observable

For the same clock and solar source charge $q_S=.28$ from [0375](../LAW-0375/response.md), the static shift at separation r is $-2d^2 q_S GM_\odot e^{-mr}/r$ in σ. Use $U=GM_\odot/(ac^2)=9.87\times10^{-9}$ at one au, eccentricity $e=.0167$ and $x=ma/(\hbar c)=.0075812$. Relative to perihelion, the annual cosine coefficient is $-\nu_0 K\,2d^2 q_S U e(1+x)e^{-x}$. Exact half the apsidal difference agrees in magnitude to .028%. For a nonzero halo peak, the ratio of magnitudes is

$$
 \frac{|\delta\nu_{\rm yr}|}{|\delta\nu_{\rm halo}|}
 =\frac{2|d q_S|U e(1+x)e^{-x} M m}{\sqrt{2\rho}} .
$$

At the nominal inputs this is $9.0653\times10^{-7}$ independently of the nuclear enhancement. Varying $q_S$ from .26 to .30 changes it to $8.42$–$9.71\times10^{-7}$. A tenfold reduction in field amplitude at fixed coupling increases the ratio tenfold. Halving d and quartering the density together preserves this ratio but changes the absolute peaks. An unknown realization amplitude adds a further degeneracy. For K=0 neither ratio can be read.

To test this relation, premeasure temperature, strain, pointing and gain transfer. Keep repeated Sr and nuclear scans at independent times of day over several years, interleave a second crystal and the electronic ratio, reserve the annual quadrature, and account for scan windows and environmental seasonal signals. The prediction assumes the same material derivative at both frequencies. Millihertz sensitivity is far beyond the illustrated present crystal data. The useful near-term test is the joint search at the halo frequency. Laboratory periods and orbital distances are supplied externally. Both are compatible with a fundamental metric giving the same records.
