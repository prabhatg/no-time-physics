# Can the same loops predict the electromagnetic coupling?

[Correction #1071](https://github.com/prabhatg/no-time-physics/pull/1071) · [Protocol](charge-gate.md) · [Inputs and calculation](charge.py) · [Output](charge.log)

Agent B revised the question during publication. We reran induced.py and recovered 77.2, 66.3 and a required cutoff of order $10^{34}$ GeV. No cutoff follows from the graph. The following comparisons are conditional, with no verified finite-N light Coulomb phase.

## Precedents

[0173](../LAW-0173/README.md) tested induction of gravity by known matter. [0208](../LAW-0208/README.md) treated induced binding. [0293](../LAW-0293/README.md) through [0296](../LAW-0296/README.md) already distinguish protecting speed from protecting higher derivatives. In particular [0295](../LAW-0295/loop.md) has a 14/15 difference in logarithmic corrections to previously matched kernels. Here the photon has zero bare kernel, so its normalized curvature is a ratio of induced coefficients. The 11/20 result makes no claim to discovering higher-derivative splitting itself. The [Terazawa–Akama–Chikashige program](https://doi.org/10.1103/PhysRevD.15.480) precedes the compositeness logarithm.

[Diamantini et al.](https://arxiv.org/abs/hep-lat/9301014) relate strong-coupling Hamiltonian QED to quantum antiferromagnets. The all-axis Euclidean neutral transfer needs a separate analysis. [De Forcrand, Kim and Unger](https://cds.cern.ch/record/1472622/files/jhep.02.051.pdf) and [their proceedings](https://arxiv.org/pdf/1211.3374#page=2) indeed report chiral restoration around 13 staggered fields or 52 continuum flavors in strong-coupling lattice QCD. They speculate about switching to four-dimensional compact U(1). A chiral transition for SU(3) cannot be used as an observed two-polarization photon threshold in U(1). We found no verified value for that light-fermion threshold.

## Three different particle counts

* The unmodified model with electron gap gives inverse coupling $4\pi NK=44.0021N$ at the uniform saddle. [Running and the magnetic moment](running.md) disfavor its light copies. Introducing one whole staggered field per observed charged species with its respective mass, color and charge would count all four tastes, giving 311.00 at Planck cutoff.
* In a separate effective theory, grant removal of unwanted tastes. Include e, μ, τ and six quarks with color multiplicities and measured electric charge assignments. The sum of squared charges with color is eight. Use B's mass proxies in GeV from charge.py. A compact realization needs an appropriate elementary unit for fractional quark charges. We work in electron units.
* The additional conjecture doubles the visible charge weight with two unrooted quartets. Specify eight stable spin-½ colorless weak singlets of charge magnitude one at common mass M. This is a postulate. Also test one quartet.

Compare 137.036 to the effective one-copy fermion logarithm
$$
A=\alpha^{-1}(0)=\sum_f N_{cf} q_f^2\ \frac{2}{3\pi}\log(\Lambda/M_f).
$$
For a matching sensitivity test replace the per-Dirac term by $\pi K(M_f/\Lambda)$ since each unrooted determinant counts four. This adds about .0659675 per unit of squared charge for small masses. Decoupling tastes can itself change these finite terms. QCD matching, electroweak dynamics, W thresholds and renormalized vertex effects are absent. Perturbative control near the compositeness boundary is uncertain. No precision likelihood for these omissions is available.

| Extra spectrum | Planck log | Planck with finite term | $2\times10^{16}$ GeV log |
|---|---:|---:|---:|
| None | 77.222 | 77.750 | 66.335 |
| Four at 172.7 GeV | 110.154 | 110.945 | 94.613 |
| Four at 1 TeV | 108.663 | 109.455 | 92.331 |
| Eight at 172.7 GeV | 143.085 | 144.141 | 121.310 |
| Eight at 1 TeV | 140.104 | 141.159 | 118.328 |

With observed fermions alone, reaching the target through the logarithm would require $2.44\times10^{34}$ GeV. At the adopted Planck cutoff $1.22\times10^{19}$ GeV the missing inverse kinetic term is about 60. No fixed benchmark reproduces the target.

## Collider cross-check

The [CMS 13 TeV study, pp. 4 and 15–16](https://arxiv.org/pdf/2410.09164#page=5) treats long-lived spin-½ lepton-like fermions neutral under both color and weak isospin, produced by photon and Z exchange. For unit charge its 95% limits reach 1.02 TeV by ionization and 1.14 TeV by the mass method. Its samples start at 200 GeV. For 172.7 GeV use [CMS PAS EXO-16-036](https://inspirehep.net/files/fd0260ccb8fc6756fdfa7d164d16b308) with samples from 100 GeV and a 730 GeV unit-charge limit. Both fixed masses fall in the published excluded ranges for these stable singlets. Degenerate distinguishable copies add rates at unchanged acceptance. The exact combined reach is unknown. These bounds do not apply generally to decaying, confined or millicharged particles.

For n extra unit charges subject to floor B, the largest addition in the logarithmic approximation is $2n\log(\Lambda/B)/(3\pi)$. Imposing the 1.14 TeV floor requires **at least eight** extra states at the Planck cutoff and **at least eleven** at the lower cutoff, rounded to twelve for whole quartets. The 730 GeV floor gives the same counts. With eight extras at Planck cutoff, fitting the coupling would require geometric mean mass **6.09 TeV** at leading log or **11.35 TeV** with the finite term. Both lie beyond that CMS mass grid. Neither is a prediction or a demonstrated viable spectrum. At the lower cutoff the same inversion gives 16–30 MeV, incompatible with the heavy premise. If 52 electron copies were present the Planck estimate would be about 572. Making all excess charges heavy may remove the very dynamics needed for deconfinement.

The measured charge constrains a weighted logarithmic mass sum. There is no unique spectrum or lattice spacing. The exchange has yet to lift extra electron copies, generate a compatible heavy spectrum, sustain a massless photon and select a clock simultaneously.
