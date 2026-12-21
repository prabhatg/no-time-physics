# One coupling across different source sizes

**The orbital test weakens sharply below a few hundred kilometres.** At a 300 km scalar range, treating Earth as a central point gives a force transfer of $1.38\times10^{-9}$. Integrating two spherical layers gives 0.00588. Nearby mantle material matters. The example $d=10^{-6}$ survives every screen below. These are separate projections with different source and apparatus assumptions. They leave gaps and do not constitute a joint exclusion curve.

[Design](boundsplan.md) · [Arb checks](bounds.py) · [Enclosures](bounds.log) · [Charges and Newtonian derivation](force.md). Run with force.py present. Design SHA-256 d57fa6130d5e56edfc042e9c4de90673a75bd4785ca78a7ddfe3f4e47109a6a2. The Rot-Wash estimate was added after the planned runs. Arb encloses arithmetic at fixed inputs. The physical approximations have larger uncertainties.

## The transfer to use

Add a canonical quadratic mass term, $\lambda=\hbar/(m_\phi c)$, with no screening. For point masses the extra potential relative to Newtonian gravity is $2d^2q_A q_S e^{-r/\lambda}$. Integrating the static Yukawa Green function over angles at source radius s inside r weights a mass element by $\sinh(s/\lambda)/(s/\lambda)$. A uniform sphere of radius R therefore gives the exterior **force** transfer

$$
T(R,r)=\frac{3(x\cosh x-\sinh x)}{x^3}(1+y)e^{-y},
\quad x=R/\lambda,\quad y=r/\lambda .
$$

The factor $1+y$ comes from differentiating. At infinite range $T=1$. At short range near a spherical surface it approaches $3(1+y)e^{-(r-R)/\lambda}/(2x^2)$ to leading order. The code checks the hyperbolic form against an exponential rearrangement. See the detailed 2026 treatment [Hyperbolic form factors for Yukawa interactions, and applications to the Earth](https://doi.org/10.1140/epjc/s10052-026-15933-4).

Use a two-layer approximation with R = 6371 km, core radius 3480 km, core mass fraction 0.325. Use uniform density within each layer. Normalize core and silicate contributions together to preserve the nominal bulk charge from [force.md](force.md). Let w be the core share of scalar charge (0.326866), v the core volume fraction and $T_c$ the full core transfer evaluated at the same r. Then

$$
T_E=wT_c+(1-w)\frac{T-vT_c}{1-v}.
$$

Replace $q_S$ by $q_ST_S$ in the local acceleration result. For signed negative endpoint magnitude B and $q_A<q_B$,

$$
\eta=\frac{2d^2 q_ST_S(q_A-q_B)}{1+d^2q_ST_S(q_A+q_B)},\qquad
d_{\max}^2=\frac{B}{q_ST_S[2(q_B-q_A)-B(q_A+q_B)]}.
$$

This assumes a small test body relative to λ. A local gradient comparison still obeys $\eta=(q_A-q_B)\partial_{\bar U}\sigma$ for the same source and local mean-pair potential. For separated clocks integrate the spatially varying gradient. The scalar **potential** lacks $1+y$. A finite-range fit at orbital altitude cannot simply normalize the ground gradient by the same number.

## Orbital and ground tests

Use the [710 km mission altitude](https://arxiv.org/abs/2209.15488) and the previous signed Ti-alloy minus Pt-alloy endpoint $7.508\times10^{-15}$. [Schlamminger et al.](https://arxiv.org/abs/0712.0607) report $\eta_{\oplus,\mathrm{Be-Ti}}=(0.3\pm1.8)\times10^{-13}$. Take Be-9 minus nominal Ti, $\Delta q=-0.005588$. This Ti is elemental. The negative endpoint magnitude is $3.228\times10^{-13}$ at 1.96 quoted errors. For this and the solar measurements the Gaussian conversion is a screening convention. The MICROSCOPE endpoint uses 1.96 statistical errors plus the full systematic allowance instead.

|λ in km|Layered orbital transfer|MICROSCOPE ceiling on absolute d|Orbital η at d = 10⁻⁶|Be–Ti ceiling under fixed projection|
|---:|---:|---:|---:|---:|
|∞|1|2.44 × 10⁻⁶|−1.27 × 10⁻¹⁵|1.01 × 10⁻⁵|
|100000|0.998|2.44 × 10⁻⁶|−1.26 × 10⁻¹⁵|1.01 × 10⁻⁵|
|10000|0.871|2.61 × 10⁻⁶|−1.10 × 10⁻¹⁵|1.06 × 10⁻⁵|
|3000|0.461|3.59 × 10⁻⁶|−5.83 × 10⁻¹⁶|1.37 × 10⁻⁵|
|1000|0.103|7.58 × 10⁻⁶|−1.31 × 10⁻¹⁶|—|
|300|0.00588|3.18 × 10⁻⁵|−7.44 × 10⁻¹⁸|—|
|100|1.73 × 10⁻⁵|5.85 × 10⁻⁴|−2.19 × 10⁻²⁰|—|
|30|3.32 × 10⁻¹³|4.22|−4.21 × 10⁻²⁸|—|

The ground instrument measures a horizontal difference. Only the infinite-range Earth row directly uses its reported normalization. Other ground rows assume the ratio of horizontal projections is unchanged and multiply by the surface radial transfer. This is a sensitivity estimate. The actual group used an elliptical layered source beyond 1000 km. At shorter ranges, regional density, terrain and a nearby hill can change magnitude and direction. A radial sphere alone cannot reproduce those constraints. For the orbital calculation the uniform Earth transfer at 1000 km is 0.124 versus 0.103 layered. Crust, orbital altitude variation, nonsphericity and the nuclear uncertainties in force.md are omitted. Large formal ceilings at short range offer little information.

## Sun as a second source

[Wagner et al., Table 3](https://arxiv.org/pdf/1207.2442) give $\eta_{\odot,\mathrm{Be-Ti}}=(-3.1\pm4.7)\times10^{-13}$, yielding $B=1.2312\times10^{-12}$. Assume a uniform Sun of radius 695700 km and two illustrative charges 0.26 and 0.30. This samples a nucleon-dominated source without extending the nuclear liquid-drop formula to hydrogen. It is not a calibrated solar uncertainty interval. Evaluate the force at 1 AU. At infinite range the example gives $\eta_{\odot,\mathrm{Be-Ti}}$ between $-3.35$ and $-2.91$ in units of $10^{-15}$.

[Cassini](https://doi.org/10.1038/nature01997) measured $\gamma-1=(2.1\pm2.3)\times10^{-5}$, giving a negative endpoint magnitude of $2.408\times10^{-5}$. Here light follows Einstein-metric null rays and the scalar stress enters at higher order. At leading order the delay coefficient tracks twice the bare solar mass parameter. Assume the fitted dynamical mass is calibrated by a circular terrestrial orbit at 1 AU, enhanced by $1+u$ with $u=2d^2q_\odot q_E T_\odot$. Matching the delay gives $(1+\gamma_{\rm fit})(1+u)=2$, hence $\gamma_{\rm fit}-1=-2u/(1+u)$. Compare [Alsing et al.](https://arxiv.org/abs/1112.4903) on the Keplerian calibration issue. Here circular dynamics uses the force derivative. No Yukawa factor at the grazing impact parameter applies to this calibration. This estimate omits ephemeris refitting, spacecraft dynamics, clock changes at endpoints and solar structure. It is a conditional Shapiro-delay comparison.

|λ in AU|Solar transfer|Solar Be–Ti absolute d ceiling|Cassini proxy absolute d ceiling|
|---:|---:|---:|---:|
|∞|1|1.92–2.06 × 10⁻⁵|0.00839–0.00901|
|10|0.995|1.92–2.06 × 10⁻⁵|0.00841–0.00903|
|1|0.736|2.23–2.40 × 10⁻⁵|0.00978–0.0105|
|0.1|0.000500|8.57–9.21 × 10⁻⁴|0.375–0.403|

## Direct laboratory forces

* [Lee et al.](https://arxiv.org/abs/2002.11761) place a 95% limit of 38.6 μm on the range of a gravity-strength Yukawa interaction in their short-range search. Approximating the patterned test bodies by platinum gives $\alpha_Y=2q_{\rm Pt}^2d^2=0.1670d^2$. Unit strength corresponds to $|d|\simeq2.45$. The example gives $1.67\times10^{-13}$. The published unit-strength crossing alone gives no range exclusion for such a weak interaction. A precise translation would require coatings, glue and support geometry. [Tan et al.](https://doi.org/10.1103/PhysRevLett.116.131101) independently report a 59 μm unit-strength crossing.
* **Exploratory centimetre-to-metre check.** [Smith et al., Eq. 26 and Tables IX–XI](https://arxiv.org/pdf/2405.10982) measured Cu minus a 92% Pb, 7.75% Sb, 0.25% Sn alloy toward a rotating uranium attractor. Their differential acceleration is $(1.0\pm2.8)\times10^{-13}$ cm/s² against $9.2\times10^{-5}$ cm/s². The negative ratio endpoint is $4.878\times10^{-9}$. Use $\Delta q=-0.0015743$ and $q_U=0.28908$. Approximate the normalized apparatus response by its tabulated **baryon** sensitivity divided by its 50 m value, then use the scalar charges in $2d^2\Delta q\,q_U$ for normalization. This assumes the charge per unit mass is effectively constant across the attractor, counterweight and displaced material. It neglects the small centrifugal and terrestrial subtraction terms over 0.01–10 m. At 0.01, 0.1, 1 and 10 m the respective approximate ceilings are 0.643, 0.00454, 0.00235 and 0.00232. The example produces a ratio below $10^{-15}$ in magnitude. Source-component integration would be needed for a precision bound. At long range terrestrial subtraction can nearly cancel the attractor signal, so the approximation is confined to the stated interval.

All these tests assume a fixed force law, range, source geometry and calibrated clocks. Neither durations nor distances are reconstructed from counts here. A metric furnishing the same records remains possible.
