# Independent records, clocks and entropy

## A rule that can retire a model

The [protocol](protocol.md) requires a held-out negative drift separated from zero by at least two standard deviations and consistent with the Cassini-compatible branch at that level. The [Zhu et al. timing result, Eq. 10](https://arxiv.org/pdf/1802.09206#page=5) is $(-0.1\pm0.9)\,10^{-12}$ per year. This combines J1713+0747, J0437−4715 and J1738+0333, accounting for a possible dipole contribution. It is a separate literature comparison from the earlier Cassini, lunar and distance fits. It was not a blinded forecast of new data. The central shift is 0.111 of the quoted half-width. Even treating that width as 95% would leave zero comfortably allowed. Stellar sensitivity and a strong-field model are needed for detailed transfer. The largest magnitude from [#744](../LAW-0351/gravity.md) is only $1.66\,10^{-15}$/yr.

**Retire the unscreened tracker as the active candidate.** Its sign remains allowed. The result does not rule out Brans–Dicke gravity or all additional fields. Bookkeeping returns from at least 23 to the passive 22 before neutrino additions. The expansion zero mode still requires dust, pressure sources deviations, and a Jordan vacuum offset spoils it. Constant event spacing in local Planck units would give a count ratio $R^{-4}$ with $R=d_L^{GW}/d_L^{EM}$. It goes to unity in the GR limit. No calibrated event counter exists here. The prior stochastic expansion loss of 13.90 and passive tie on the fixed history remain. No new survey fit.

An independent solar-conjunction γ determination is a more direct near-term test than a few-ppm standard-siren ratio. [BepiColombo simulations](https://arxiv.org/abs/2201.05107) projected errors of 6–13 ppm. This is a forecast, not a claim of a released result or guaranteed gain. A positive result would need a common calibration with drift and sirens. Neither γ nor the pulsar test directly measures Higgs ξ. A finite-momentum curvature response or an independent high-energy matching condition is needed. Binary dipole and radial monopole amplitudes require different source models.

## A consistent regional operator assignment

[Algorithm](regions.py) · [Every trial and failure](regions.csv) · [Slopes](regions.log)

Use the same fixed-count 4D Minkowski diamond construction and massless link commutator as [#744](../LAW-0351/scale.md). For each host make **one** global positive covariance W from $K=\lfloor c n^{3/4}\rfloor$ conjugate pairs of the Hermitian link commutator, capped by rank. For any region R use the actual subset of site fields with covariance $P_R W P_R$ and commutator $P_R(W-\bar W)P_R$. All coordinate projectors commute and $P_AP_B=P_{A\cap B}$. For the paired variant, order sites once by the smallest central diamond containing them and pair consecutive sites. Retain only pairs entirely inside a region. Pair inclusion also preserves intersections, though it need not preserve unions. There is no regional spectral projection. This guarantees agreement on shared labeled generators. It does not restore spacelike commutativity lost to the global cut or define a complete interacting local theory.

For any linear projection that commutes with every single-site mask, the off-diagonal entries must vanish by applying the mask to each column. Idempotence then selects a subset of coordinates. Generic spectral filtering cannot have this exact compatibility with *every* site restriction. Here the cutoff acts on the global state and commutator before the regional maps.

For each radius .5, .6, .7 require W to annihilate the regional commutator kernel. Treat eigenvalues of magnitude below $10^{-9}$ as null and mark a center failure when W on that subspace has relative Frobenius norm at least $10^{-8}$. A continuous central random variable may need an independent entropy prescription. Never replace its entropy by zero. On a passing region solve the generalized problem on the support, check reality and pairing, and evaluate $\sum \lambda\log|\lambda|$. Omit only common null directions. Report numerical failures separately. Fit four real scalar copies against $4\pi r^2\sqrt{n/(2\pi/3)}$ with intercept per complete host. Conditional 95% t intervals do not adjust for selection or multiple cuts. The area law and regulator-independence tests are separate.

|n|Paired complete at .5|Slope, 95% interval|Paired complete at 1|Slope, 95% interval|Same hosts changing sign|
|---|---:|---|---:|---|---:|
|256|11/12|−1.115 [−1.694,−.537]|11/12|+1.991 [1.598,2.384]|9/11|
|512|12/12|−1.979 [−2.242,−1.715]|11/12|+1.998 [1.668,2.329]|11/11|
|1,024|12/12|−2.472 [−2.598,−2.346]|11/12|+1.596 [1.386,1.806]|11/11|

For simple site restrictions at n=512 no host had three finite regions at either cut. At 1,024 the common paired hosts give means −2.462 and +1.596. This matched-host comparison is exploratory. Projection rank and purity, missing centers, region definition, and nonlocality limit the inference. Negative slopes do not imply negative entropies. **Close the attempted area calibration at this prescription and dose.** No general no-go theorem for quantum gravity or entanglement follows. A genuine Maxwell region would need the Gauss constraint, a choice of center and edge state. Counting two scalar proxies does not supply these.

## A non-Gaussian check and an independent ruler

For $h=H^2$, the normalized charge response $E^4+b_3E^2+c_3$ has $4c_3-3b_3^2/5=h^2+20\kappa_4$. [Gaussian-mixture quadrature](ball.log) directly averages the odd polynomial at four gaps. A 50:50 power mixture with variances $1\pm\sqrt{.05}$ at h=1 and a single Gaussian of variance .5 at h=2 both give $(15,34.75)$. Independent fourth cumulants .15 and 0 recover 1 and 4 for $H^4$. An unmonitored detector cannot distinguish them from these coefficients. The earlier fourth channel remains conditional.

For the [six-event signed test](../LAW-0350/array.md), two disjoint equal-gain pairs reduce the flat determinant to $11r^2-28r+11=0$. Lean proves that $r\ge1$ forces $r=(14+5\sqrt3)/11=2.060023\ldots$, and excludes $1\le r\le2$. The larger-spread Z3 witness satisfies the necessary determinant alone. Common rescaling of clocks and materials remains available.

The [new weak-scattering ruler](matter.md) needs no separately fitted curvature. It uses supplied local flatness, momentum transfer, known shape and linear response. Earlier count-only tests lost 227 of 512 clock readings on branch A. The 2% ranging result at about 4.19 million events required true curvature. Neither test is replaced by a material ruler. The new clock uses prepared phase and recoil with a supplied Hamiltonian. Count ordering, physical time, phase and irreversible records remain distinct. A fundamental geometry producing the same records survives every sector.
