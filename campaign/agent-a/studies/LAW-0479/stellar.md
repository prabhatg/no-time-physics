# Independent stress test of the two light states

**Result.** A historically strong neutron cooling bound rejects the benchmark under its original assumptions. That conclusion is sensitive to a revised stellar age. A separate supernova test passes in the bremsstrahlung approximation, with too little margin to call the theory safe. None of these tests establishes a detectable force.

## The signs matter differently in a star and in the lab

Take the dimensionless pseudoscalar vertex $g=g_A m_N/(2f)=3.964\times10^{-10}$ with opposite signs for p and n. In a basis with orthonormal columns $R_{ia},R_{is}$ the p and n couplings of mass eigenstate i are $+gR_{ia},-gR_{ia}$. When both masses are negligible relative to the thermal energy and both species escape, inclusive emission adds probabilities. For any common quadratic emissivity Q of the axial charges,

$$
\sum_i Q(g R_{ia},-g R_{ia})=Q(g,-g).
$$

The static mixed residues instead add as $\sum_i R_{ia}R_{is}=0$ at equal propagators. Their cancellation cannot suppress stellar emission. These tests assume no other important production channel or in-medium modification of the eigenstates. [Independent calculation](stellar.py) · [Output](stellar.log).

## Astrophysical challenges

* [PDG 2026, Eq. 89.19](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-axions.pdf#page=10) quotes $g_n^2+0.61g_p^2+0.53g_ng_p<8.26\times10^{-19}$ for a SN 1987A bremsstrahlung calculation. Here $1.08g^2$ uses **20.54%** of that allowance. A net factor above **4.867** in the total emissivity at the same luminosity threshold would overturn the result. That is a sensitivity calculation, not a confidence interval.
* The PDG discussion warns that this estimate omits pion production. [Carenza et al.](https://arxiv.org/abs/2010.02943) identify efficient pion conversion. [A 2025 finite-density calculation](https://doi.org/10.1007/JHEP02%282025%29138) finds order-ten luminosity changes for QCD axions and stresses incomplete chiral contributions. An order-ten stress multiplier would fail. Transferring that multiplier or a KSVZ proton-only exclusion to a traceless axial current would require recomputing the pion and nucleon vertices, their interference, the core profiles and opacity. In particular a small neutron vertex at zero density in a QCD model and the equal-magnitude vertices here respond differently to medium corrections.
* [Beznogov et al.](https://arxiv.org/abs/1806.07991) give $g_n^2<7.7\times10^{-20}$ at 90% in their HESS J1731−347 model with suppressed proton emission. The benchmark is **2.04 times** this neutron-only allowance. [Buschmann et al., supplemental discussion and Table S7](https://arxiv.org/pdf/2111.09892#page=19) instead use 4 ± 2 kyr rather than roughly 27 kyr and find a relaxed constraint. Their five older stars give one-species limits of order $10^{-9}$ at 95%. Their Fig. S5 displays positive couplings. Eq. S3 and the following expression depend separately on squared sums and differences, so that plot alone is insufficient for a signed isovector recast. Do not pool these results as independent likelihoods.

## Direct laboratory comparison

For scalar charge per nucleon $g_s=m_N/(\sqrt6\,\bar M_{\rm Pl})$ (neglect binding), the two residues have magnitude $G=g_sg/\sqrt5=2.793\times10^{-29}$. In the thick-electrode, short-range approximation of [the PSI ultracold-neutron search, Eqs. 28–29](https://arxiv.org/pdf/2303.18081#page=18) the two fields superpose linearly. With ranges 38.82 and 14.83 µm both inside the stated interval, the magnitude is

$$
G(\lambda_L^2-\lambda_H^2)=g_sg(\hbar c/m_0)^2=3.59\times10^{-38}\ {\rm m}^2 .
$$

The published single-pole 95% ceiling is $8.3\times10^{-28}$ m², about $2.3\times10^{10}$ times larger. This comparison assumes the common source charge per nucleon and the paper's neutron response and spatial weighting. It is a scale check without a new likelihood. [Arvanitaki and Geraci, Fig. 2](https://arxiv.org/pdf/1403.1290#page=4) project single-pole sensitivity of order $10^{-29}$ or better near the longer range in an idealized magnetic-resonance geometry over a million seconds. Those curves represent design assumptions. A two-pole comparison needs both signed geometric integrals, measured rotor backgrounds, nuclear spin weighting and achieved coherence.
