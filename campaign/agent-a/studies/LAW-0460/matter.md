# H23b · The massive tensor alternative

[Agent B review](https://github.com/prabhatg/no-time-physics/pull/976) · [Decision record](addendum.md) · [Calculations](matter.py) · [Scores](matter.log)

## Project the interaction

Return to the Lorentz-invariant [0459 action](../LAW-0459/model.md). Here s is the Mandelstam invariant in GeV², unrelated to the spectral label. Set $F^2=E_*/\ell$, $\lambda=\ell^3/E_*$ and $\mu=m/\ell$. The quartic derivative Lagrangian for canonical pions is

$$
\mathcal L_4=\frac{\lambda}{4}
[(\partial_\mu\pi\cdot\partial_\nu\pi)(\partial^\mu\pi\cdot\partial^\nu\pi)
-(\partial_\mu\pi\cdot\partial^\mu\pi)^2].
$$

Set $X=s-2\mu^2$, $Y=t-2\mu^2$, $Z=u-2\mu^2$. The coefficient multiplying $\delta_{ab}\delta_{cd}$ in pion scattering is

$$
A_s=(s-\mu^2)/F^2+\frac{\lambda}{4}(Y^2+Z^2-2X^2).
$$

The other two contractions give crossed terms. The isoscalar amplitude is $3A_s+A_t+A_u$ and the isotensor is $A_t+A_u$. The three quartic pieces sum to zero. In the center of momentum, $t,u=-2q^2(1\mp z)$ and $q^2=s/4-\mu^2$. The isoscalar coefficient of $z^2$ is $\lambda(s-4\mu^2)^2/4$. Project with $\int_{-1}^1 P_2(z)T^I dz/(64\pi)$ to obtain

$$
t_2^0=\frac{\lambda(s-4\mu^2)^2}{960\pi}=\frac{\lambda q^4}{60\pi},\qquad
t_2^2=-\frac12 t_2^0 .
$$

The isoscalar channel is attractive at leading order. Independent angular quadrature checks both coefficients. Four neutral pion derivatives lie along one internal axis, so their commutator vanishes.

**Normalization-independent test.** In charged-pion units the literal tree prediction is $a_2^0+2a_2^2=0$ at any mass. The [García-Martín et al. analysis, Table IV](https://arxiv.org/pdf/1102.2183#page=19) quotes best estimates $10^4 a_2^0=17.8\pm0.3$ and $10^4 a_2^2=1.85\pm0.18$. Their combination is **21.50**, with independent width 0.469 and maximum linear width 0.66 under arbitrary correlation. Both signs are positive. Reject tree saturation. Loops from the leading chiral terms already contribute at fourth chiral order. The conclusion does not exclude a full pion effective theory.

Compare a point at zero with a uniform alternative on [−50,50] in those scaled units. Integrating a Gaussian summary with width 0.66 gives log BF 526.49 for the free combination over zero. Effective widths 5 and 10 give 7.17 and 0.93. These enlarged widths illustrate theory uncertainty. The small quoted errors omit all theory corrections. This was an exploratory cross-channel test after the initial gate.

## Why the resonance claim stops

With the [0459 massless calibration](../LAW-0459/profile.log), $E_*=0.0118596$ GeV, $\ell=0.560423$ fm, $F=64.62$ MeV and $\lambda=1931.61$ GeV$^{-4}$. Thus $t_2^0/q^4=10.2475$ GeV$^{-4}$. With physical phase space inserted as a sensitivity check at $\mu=139.57$ MeV the scaled coefficients are +38.89 and −19.44. The massless tree approximation reaches the elastic bound $|\sigma{\rm Re}\, t|\le1/2$ at 0.940 GeV, below the resonance. It contains no resonance pole.

Elastic unitarity fixes $\operatorname{Im}t^{-1}=-\sigma$ where $\sigma=2q/\sqrt s$. For any real subtraction c, $t_c=[1/t_{\rm tree}+c-i\sigma]^{-1}$ has the same threshold coefficient. Choosing $c=-1/t_{\rm tree}(s_*)$ places a 90-degree crossing at a chosen energy. A further real term proportional to $s-s_*$ changes its slope. These elastic examples illustrate the missing information without claiming full crossing or ultraviolet consistency. Iterating a derivative vertex in a two-pion loop requires a regulator and real counterterms. Higher orders, inelasticity and a stress vertex to the nucleon are independent requirements. The leading D wave vanishes at chiral order two, so ordinary lowest-order inverse amplitude reasoning is inadequate. Compare [Dobado and Peláez](https://arxiv.org/abs/hep-ph/0111140).

**No unique mass, width or tensor-nucleon coupling was derived.** [PDG 2025](https://pdg.lbl.gov/2025/listings/rpp2025-list-f2-1270.pdf) gives resonance mass 1275.4 ± 0.8 MeV and fitted width $186.6^{+2.8}_{-2.2}$ MeV, with pion partial width 157.2 MeV. These line-shape quantities differ from a second-sheet pole. With 2.5 MeV symmetric width proxy the Fisher information is 1,562,500 and 160,000 GeV⁻² for mass and width respectively. H23b mass and width likelihood ratios are undefined. Inserting the PDG values and then scoring them would be circular. A matched chiral theory with an explicit tensor uses extra inputs. Equal-parameter evidence for the proposed full models cannot be computed.

### Conditional phase check

Compare two fixed prescriptions after external calibration. One uses $K=t_{\rm tree}$, the other a single supplied resonance $K=g q^4/(M_T^2-s)$ with $g=M_T\Gamma_{\pi\pi}/(\sigma_T q_T^4)$. Take $\delta=\arctan(\sigma K)$. The latter consumes independent resonance information. Use the [constrained fit, Eq. A9, Table VIII](https://arxiv.org/pdf/1102.2183#page=27) with 12.40 ± 0.12 and 10.06 ± 0.16 as the phase reference below the kaon threshold. The fit already uses the resonance mass. Propagate the two errors independently and add a common 1 degree design width in quadrature per point. The final column is log likelihood ratio, equivalently conditional log BF for fixed curves, tree K over pole K.

|Energy GeV|Reference degrees|Tree K|Pole K|log ratio|
|---:|---:|---:|---:|---:|
|0.40|0.074|0.177|0.016|−0.004|
|0.60|0.964|2.583|0.273|−1.07|
|0.80|4.167|10.737|1.473|−17.93|
|0.90|7.648|18.073|3.059|−43.63|

Both curves miss the high end. Do not multiply rows from the same curve. These scores price prescriptions conditional on unequal information.

## Transfer from the static particle

Take the normalized energy profile of [0459](../LAW-0459/data.md) with $R_E=0.816658$ fm and static $D_0=-2.749365$. Hold its shape fixed. Use $M_N=0.93827209$ GeV, $M_0=M_N-(1.232-M_N)/4$ GeV and $D_N=M_ND_0/M_0=-2.982809$. This is a convention change. Define the dipole slope equivalent by $A(-Q^2)/A(0)=1-2Q^2/m_A^2+\cdots$. The Breit formula with $A(0)=2J(0)=1$ gives

$$
\frac{2}{m_A^2}=\frac{R_E^2}{6}+\frac{D_N}{4M_N^2},\qquad m_A=0.99810\ {\rm GeV}.
$$

With static mass throughout it is 1.01647 GeV. Single tensor monopole dominance gives $m_A=\sqrt2 M_T=1.80369$ GeV using the experimental resonance. This is a restrictive comparator. See [f dominance](https://doi.org/10.1103/PhysRevD.3.867) and [modern meson comparisons](https://arxiv.org/abs/2509.11009).

Use [Hackett, Pefkou and Shanahan, Table III](https://arxiv.org/pdf/2310.08484#page=14), sum gluon and quark A, divide by the total forward value and differentiate both published fits. Use the same 169 MeV ensemble and z definition as [0459](../LAW-0459/data.md). Propagate marginal errors independently by a Jacobian. Maximum linear widths under arbitrary correlations are 0.0338 and 0.0962 GeV.

|Shape|Inferred mass GeV|Fisher GeV⁻²|ln L physical / peak|ln L monopole / peak|ln BF physical / monopole with extra 0.15 GeV width|
|---|---:|---:|---:|---:|---:|
|Dipoles|1.3578 ± 0.0209|2295|−148.48|−228.09|1.51|
|Quadratic z|1.0372 ± 0.0493|411|−0.31|−120.38|11.75|

The likelihood columns use only the proxy measurement uncertainties. The last adds a common theoretical Gaussian width. Two representations of one ensemble reverse the assessment of the physical slope's absolute fit. They cannot be averaged as independent experiments. For physical D the [0459 summaries](../LAW-0459/data.md) give log likelihoods relative to peak of −0.418, −0.200 and −0.644 for dipole, z and dispersive estimates, respectively. The zero-stress wall gives −7.96, −16.68 and −46.63. A pure A monopole makes no D prediction.

[Duran et al.](https://doi.org/10.1038/s41586-023-05730-4) infer **gluonic** form factors from near-threshold J/ψ production under production models. The soliton specifies total stress. No gluon partition, scale evolution or production amplitude follows. Equating its total energy radius to that extraction would answer a different question. The appropriate test uses a common total-stress lattice result with controlled slopes and correlated samples. No slope measurement was used to adjust the profile.
