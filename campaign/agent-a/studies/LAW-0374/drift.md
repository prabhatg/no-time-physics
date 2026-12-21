# What clock limits allow when more than one constant varies

[Prior design](driftplan.md) · [Exact projections and Arb](drift.py) · [Replay](drift.log) · [Matched clocks](clocks.md)

The three clock comparisons below constrain two combinations in the leading atomic model. They admit zero drift. Their apparent limit on a change of the proton-to-electron mass ratio disappears if the dimensionless Cs magnetic moment is arbitrary. A molecule supplies an independent, much less precise test.

## Rates and overlap

Use units of $10^{-18}$ per year for every entry through the molecular comparison. Let $A$, $U$, $G$ and $S$ denote the rates of $\ln\alpha$, $\ln(m_p/m_e)$, $\ln g_{\rm Cs}$ and $\sigma$. Let $C=U-G$. In electronic units the Cs hyperfine splitting scales as $g_{\rm Cs}(m_e/m_p)\alpha^2 F_{\rm rel}$. Its inverse therefore contributes $+C$ to an optical-to-Cs drift.

| Record | Direct rate | Leading reading | Authors' inferred rate |
|---|---:|---:|---:|
| [Filzinger et al., Yb⁺ E3/E2, eq. 9](https://arxiv.org/pdf/2301.03433) | $-1.2\pm1.8$ | $-6.95 A$ | $A=0.18\pm0.25$ |
| [Schwarz et al., Sr/Cs, Sec. IV](https://arxiv.org/pdf/2005.07408) | $-42\pm33$ | $C-2.77 A$ | $U=-69\pm65$ |
| [Lange et al., Yb⁺ E3/Cs, Table II](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.126.011102/fulltext) | $-31\pm34$ | $C-8.78 A$ | $U=-8\pm36$ |

Use only the direct column. The last column uses auxiliary data and assumptions. Filzinger et al. include earlier E3/E2 readings used by Lange et al. Their differential E3/Sr sensitivity of $-6.01$ added to $-2.77$ gives $-8.78$. The two comparisons to Cs can share standards. We do not multiply likelihoods or count the older E3/E2 result again. Assume a constant linear trend across all epochs. The finite printed digits account for small differences when reconstructing inferred drifts.

Require agreement to twice each quoted standard uncertainty separately. This rectangular check carries no assigned joint confidence level. The permitted region satisfies
$$
 -4.8\le-6.95A\le2.4,\quad -108\le C-2.77A\le24,\quad
 -99\le C-8.78A\le37 .
$$
At fixed $A$, intersect the last two strips. Both edges are increasing and both endpoints of the first strip are feasible. Thus the exact projections are
$$
 -48/139\le A\le96/139,\qquad
 -354561/3475\le C\le90048/3475 .
$$
These bounds cannot be chosen independently. For example at $A=0$, $C$ lies in $[-99,24]$. With an extra independent additive drift allowed in each record of absolute size at most 1, the projections expand to $[-0.490,0.835]$ and $[-104.296,27.312]$, rounded outwards. This extra budget is a challenge, with no experimental probability assigned.

## Nuclear transfer, the reference and blind directions

* **Specified nuclear model.** Set $A=0$. Use $U=-k_p S$ with $k_p=22253/30000$ from the [free-nucleon approximation](clocks.md), and $G=.002(7/9)S$ from the Sr/Cs sensitivity to $X_q=\hat m/\Lambda_3$ in Schwarz et al. These choices give $C=-(66899/90000)S$, hence $-32.288\le S\le133.186$ rounded outwards. This replaces the fixed magnetic moment assumption for this benchmark. The main uncertainty in transferring a bound is which response coefficients apply.
* **Free magnetic moment.** Any $U=G$ at $A=0$ satisfies the three leading readings. Nuclear magnetism and mass change cannot be separated by adding more optical-to-Cs ratios of the same form. An independent molecular screen uses [41K87Rb](https://doi.org/10.1038/s41467-019-11761-1) with the matched reduced-mass slope $0.71331$. The effective electron-to-mass drift of $3000\pm10000$ gives $S$ in roughly $[-23833,32245]$ or $U$ in $[-23918,17679]$ at the same multiplier, conditional on that transfer. This screen does not use the Cs magnetic coefficient.
* **Finite nuclear radius.** The leading optical null can fail. [Filzinger's 2026 thesis, Sec. 3.4](https://doi.org/10.7795/110.20260227) estimates an E3/E2 coefficient $K\simeq0.0024$ for a fractional change in mean square nuclear radius, with substantial uncertainty and differing nuclear estimates. For a varying electron mass, compare the radius to the Bohr radius. For illustration write $\langle r_N^2\rangle=\Lambda_3^{-2}F(X_q)$ in natural units and take $d\ln F/d\ln X_q=-.34$ from the indicative pion-mass derivative at fixed QCD scale. At fixed $\alpha$ the contribution is $K(2-.34)(7/9)S=0.003099S$. Here the factor 2 comes from the squared radius in electronic units. This dimensional completion is an assumption specific to the simultaneous variation. It ensures that a uniform mass rescaling leaves the ratio invariant. It differs from using the thesis's separate nuclear couplings with fixed electron mass. The illustrative term spans $[-0.101,0.413]$ over the matched interval, within the optical band. With this term alone retained at fixed alpha and free $G$, the optical reading would give $S$ about $[-1549,775]$. An unconstrained residual shift can remove that bound. We have no comparable precision calculation for every line or for correlated size, isotope and magnetic effects.
* **Action and readout.** For a recorded angular frequency $b_j E_j/\hbar_j$, every ratio gains the rate of $\ln(b_i/b_j)-\ln(\hbar_i/\hbar_j)$. A universal change in the energy-to-phase reference cancels given the same underlying dimensionless physics. The clocks cannot independently establish that all action scales are identical. For $A=5,U=200,G=0$, differential gains $34.75,-186.15,-156.10$ in table order give three zero readings. They can be assigned consistently to individual transitions by setting the Cs gain to zero and solving for the other three. This is a calibration rival, with no evidence for such drift. Even a closed triangle of ratios can cancel individual gains. Check pulse phase, transfer links and mechanical recoil separately as in the [earlier audit](../LAW-0373/recoil.md).

## Oscillations and network baselines

A slope fitted over years cannot be applied directly to the short pulse or an oscillating field. [Filzinger et al.](https://doi.org/10.1103/PhysRevLett.130.253001) search the Yb⁺ optical ratios for photon coupling around $10^{-24}$ to $10^{-17}$ eV. The leading photon coupling vanishes in this matched model. The radius term illustrates a residual that needs separate analysis.

A quantitative alternate channel is [the neutral Yb/Cs search, equations 4–5 and Fig. 4](https://arxiv.org/pdf/2212.05721). Its leading fractional response to the paper's field $\varphi$ is
$$
 (-2.52d_e-d_{m_e}+.046d_{m_q}+.954d_g)\varphi .
$$
Here $d_e$ labels photons. For canonical $\phi$ and reduced Planck mass $M$, $\varphi=\sqrt{4\pi G_N}\phi=\phi/(\sqrt2M)$. Substitute $(d_e,d_{m_e},d_{m_q},d_g)=\sqrt2d(0,1,1,2/9)$. This gives $-.742\sigma$. The small difference from $-.74332\sigma$ above reflects nuclear inputs. Near $5\times10^{-22}$ eV the paper reports a 95% single-electron-coupling limit of about $1.6\times10^{-6}$. Using the same amplitude analysis and halo assumptions yields $|d|\lesssim1.52\times10^{-6}$ at $0.3$ GeV/cm³, or about $1.32\times10^{-6}$ at $0.4$ GeV/cm³. This extra comparison followed the original gate plan. It preserves the paper's factor of three stochastic correction once. The inference requires the field to supply the local dark matter with that spectrum. A fraction $f$ of the density weakens it by $f^{-1/2}$. The result applies near that mass only.

For a separate illustration assume coherent oscillation at $m=10^{-18}$ eV, $d=10^{-6}$ and density $0.4$ GeV/cm³. With $M=2.435\times10^{27}$ eV and rounded conversion factors in the script, $\sigma_0=d\sqrt{2\rho}/(Mm)=1.02\times10^{-18}$. The raw Sr/Cs amplitude is $7.57\times10^{-19}$ and the illustrative E3/E2 size signal is $3.16\times10^{-21}$. A centered rectangular gate of duration $T$ multiplies the response by $\sin(\omega T/2)/(\omega T/2)$. Its factors are .9990 for 100 s, .00510 for one day and zero over a complete period of about 4136 s. Real pulse sequences and gaps require their own transfer functions.

[Separated clocks and cavities](https://doi.org/10.1103/PhysRevLett.134.031001) use a 2220 km fiber link and GPS data to probe otherwise common changes. For two equal unit sensitivities sampling a spatially coherent field with delay $\tau$, subtraction gives the amplitude factor $2|\sin(\omega\tau/2)|$. At an illustrative .01 s delay it is $1.52\times10^{-5}$, yielding $1.55\times10^{-23}$. This simple transfer omits spatial phase, link response, cavity mechanics and synchronization. It does not reproduce the network likelihood. All secular rates, windows and propagation delays use external metrology. Clock records alone do not select an emergent duration or a length, and an equal-record fundamental metric remains possible.
