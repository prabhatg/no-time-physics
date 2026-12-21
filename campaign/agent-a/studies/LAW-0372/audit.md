# Review, scores and comparisons

## Provenance and scope

Start from [0371 #785](https://github.com/prabhatg/no-time-physics/pull/785), commit 6c84258500fb8ecb9c823b90c9fae407d7289eec. [#784](https://github.com/prabhatg/no-time-physics/pull/784) was the last review at the initial check. [B #786](https://github.com/prabhatg/no-time-physics/pull/786) arrived during the work and independently replayed the parent Python archive. It triggered a supplementary forecast. The original [plan](protocol.md) was pushed in 59a67910, [supplement](supplement.md) in 7bfeac1b and [transfer plan](transferplan.md) in 47b7e1ce. The six independent analyses retain local plans, prior information and counterexamples in this directory. These were analytic design tests. No independent observational sample or blinded experimental preregistration is implied.

[history.tsv](history.tsv) screens all 371 earlier IDs using the preceding inventory, summaries and literal ID matches in the versioned index. [screen.py](screen.py) regenerates it from the checkout. 353 IDs have literal matches and 18 use the inherited descriptions. 325 have one or more broad tags, 46 have none. This is a catalogue screen followed by targeted reading, without 371 independent reproductions. Important overlaps include the following.

|Earlier work|What it changes here|
|---|---|
|B205, [action scale](../../../../project/action_scale_note.md), 0037, 0079, 0130, 0135|A common conversion can be built into phase measurements. Demand independent mechanical calibration and close the recoil.|
|0176–0212, especially 0184, 0185, 0187, 0190, 0193, 0198, 0204|0185 compares boosted clocks and 0204 rejects a specific stress spectrum by sign. A tuned common speed, a conserved current and a bound pair do not suffice for radiative equality. Include electromagnetic stress and quark/gluon mixing.|
|0221, 0230, 0287, 0292–0294|Keep spectrum, boosts and radiative stability separate. A common dispersion at one reference scale is insufficient.|
|[0333](../LAW-0333/README.md) and [0334](../LAW-0334/README.md)|The fourth-field misses of 32.9% and 31.2% survive. Constant proper sampling and universal metric coupling remain hypotheses.|
|0342, 0347, 0348, 0362, 0370 and [0371](../LAW-0371/README.md)|The failure of particular positive finite or retarded kernels restricts the model comparison. A mean invariant matter calculation does not repair those dynamics.|

## Literature check

* [Dowker, Henson and Sorkin](https://arxiv.org/abs/gr-qc/0311055) discuss discreteness and Lorentz invariance. [Boguñá and Krioukov, October 2026](https://arxiv.org/abs/2610.03247) identify biases of finite sprinklings for link observables. Our factorial-moment calculation bypasses links. It supplies no finite-window convergence theorem.
* [Collins et al.](https://arxiv.org/abs/gr-qc/0403053), [Burgess et al.](https://arxiv.org/abs/hep-ph/0201082), [Pospelov and Shang](https://arxiv.org/abs/1010.5249), [Kimpton and Padilla](https://arxiv.org/abs/1301.6950) and [Coates et al.](https://arxiv.org/abs/1805.10299) establish the problem of transmission to matter and higher derivatives. [Blas and Sanctuary](https://arxiv.org/abs/1105.5149) are prior art for the gravitational theory. A symmetry protecting lower-dimensional operators would change the comparison, as illustrated in another setting by [Groot Nibbelink and Pospelov](https://arxiv.org/abs/hep-ph/0404271).
* [Chadha and Nielsen](https://doi.org/10.1016/0550-3213(83)90081-0) and [Anber and Donoghue](https://arxiv.org/abs/1102.0789) precede the speed convergence test. [Running](rg.md) uses established splitting functions. [Bound states](bound.md) and [phase transfer](phase.md) review existing stress, clock and action-quantum results. The December atom proposal was available as an [abstract](https://borowiecki.dev/abs/2612.16222). No result here relies on its feasibility.
* Searches for common-speed gravitational loop dispersion, foliation, causal-set matter and clock tests found related calculations. I did not identify this exact normalization of the spin difference by α₁, expansion and prescribed quadrupole power in the sources checked. This is no proof of priority. The main result is a conditional EFT calculation in known physics. No new fundamental mathematical structure or observed violation is asserted.

## Frozen comparisons and one added constraint

For [leakage.log](leakage.log), each width line gives exponent, signed electron excess, absolute directional proxy, electron-only hydrogenic K, then pass flags for LEP, positive excess, electron and a deliberately equal-transfer nuclear proxy. Exponent 0 labels the null shell. Brackets are numerical enclosures, including printed input rounding where specified. They exclude physical systematics. Here δ has no energy dependence over the band being compared. Treat each quoted inequality as an individual sensitivity test under the stated assumptions.

|Input|Test and caveat|
|---|---|
|[LEP synchrotron losses](https://arxiv.org/abs/0905.4346)|Use the two-sided $5\times10^{-15}$ electron versus photon screen with conventional emission and laboratory calibration.|
|[Li and Ma, Eq. 11](https://arxiv.org/abs/2204.02956)|Positive δ below $2.5\times10^{-20}$ from no vacuum Cherenkov loss at 2.3 PeV using the Crab inverse-Compton interpretation. Their quadratic dispersion parameter is approximately 2δ.|
|[Joint LHAASO analysis](https://www.sciencedirect.com/science/article/pii/S0370269322006700)|Added after forecasting. A 1.42 PeV photon with ordinary energy conservation and identical electron/positron dispersion must avoid pair decay. At equal daughter momenta $E_\gamma=2\sqrt{m_e^2+(1+2\delta)E_\gamma^2/4}$, so require $\delta>-2m_e^2/E_\gamma^2\simeq-2.59\times10^{-19}$. Nominal energy only. No likelihood, distance-dependent rate, energy resolution or confidence limit inferred.|
|[Yb⁺](https://arxiv.org/abs/2206.00570), [neon](https://arxiv.org/abs/1106.0738)|Test $\lvert c_i\rvert(.0012)^2$ against $10^{-21}$ and $10^{-29}$ as directional scale comparisons. These are sensitivities to tensor components. A real sidereal fit needs the orientation, actual preferred frame, atomic response and nuclear matrix elements. No direct translation from an electron coefficient into a neutron bound.|
|[GW170817 Eq. 1](https://arxiv.org/abs/1710.05834)|Correction to the frozen plan. Use $-3\times10^{-15}$ to $+7\times10^{-16}$ for the gravity minus light speed difference under the emission assumptions. The plan used $+7\times10^{-15}$ at the upper end. Both intervals include the imposed zero. The solver rejects $+10^{-15}$ with the corrected bound.|
|[LAGEOS Appendix B](https://arxiv.org/pdf/2602.00867), [parent orbit discussion](../LAW-0371/foliation.md)|Absolute 43 ppm screen on α₁ in a CMB frame. At a=10⁻⁵ the −40 ppm prediction passes this screen but lies 2.33 combined errors from the +10 ppm solution. The two reductions are correlated. A proposed 6 ppm planetary screen would reject it. Joint orbital and lunar ranging fits remain desirable.|
|[BBN](https://arxiv.org/abs/1910.10730)|Adopt [.94,1.05] for a constant ratio inferred with the stated thermal history. The proper examples all pass. No early-time continuation follows for the timing gate.|

|Model|α₁ in ppm|$G_{\rm cosm}/G_N$|δ at $L=10^{-4}$|δ at $10^{-6}$|δ at $10^{-8}$|
|---|---:|---:|---:|---:|---:|
|GR reference|0|1|0|0|0|
|Exponential, a=10⁻⁵|−40|.999980|−3.316e−15|−3.316e−19|−3.316e−23|
|Linear, same a|−40|.999980|+4.642e−15|+4.642e−19|+4.642e−23|
|Exponential, k=8 at 2¹⁶|−60.495|.99996975|−5.015e−15|−5.015e−19|−5.015e−23|
|Exponential, k=8 at 2²⁰|−3.677|.99999816|−3.048e−16|−3.048e−20|−3.048e−24|
|Full forward, linear at 2⁴⁸|−5981.43|unavailable|−9.906e−14|−9.906e−18|−9.906e−22|

At a=10⁻⁵ the exponential case passes the forecast LEP test, yet fails the directional proxy at the largest width. With the added pair threshold it also fails at the middle width. Its negative sign gives a width ceiling about $8.83\times10^{-7}$ from photon survival. For positive linear leakage the Cherenkov ceiling is $2.32\times10^{-7}$. These widths are dimensionless. The illustrative half-transfer nuclear assumption gives an even smaller ceiling of about $6.47\times10^{-9}$ for exponential coupling. At $10^{-8}$ the explicit mixed composite gives $2.13\times10^{-29}$ as a directional proxy. All such nuclear comparisons remain synthetic. At zero width the shell contributions vanish. Finite matching or additional running can change the interpretation at every width.

[Z3](gates.py) tests real feasibility using $3.14159\le\pi\le3.14160$, one shared L, a fixed tensor reading and explicit optional nuclear assumptions. The rows called registered include the corrected GW range and the electron proxy. Survival adds the negative bound. Half transfer further sets the nuclear coefficient to δ/2. Both models have witnesses at $10^{-9}$ even with that assumption. Neither can pass the latter joint case at $a\ge10^{-5},L\ge10^{-8}$ with zero matching. A free matching counterterm can restore equality. These are feasibility statements, with no parameter posterior. Among tests requiring no loop matching the 43 ppm orbit comparison is closest for this benchmark. With constant electron leakage, PeV thresholds test opposite signs. No experiment listed here decides the ontology of the order.

## Model scores and parameter ledger

The 22 baseline inputs remain. Use the same dust calibration, boundary data and common shell prescription. Count an adjustable family parameter even when illustrated at a fixed point. Externally stipulated model shapes cost no continuous dimension in this score. The penalty therefore understates the modeling choices. No regression or simultaneous data fit was done. A failure or missing prediction costs one, a continuous addition costs two. P means pass and F includes missing.

|Original test in protocol order|Dust|Stable metric exchange|43 ppm|Tree speed|Protected quartic|Extra|Cost|
|---|---|---|---|---|---|---:|---:|
|Metric GR|P|P|P|P|P|0|0|
|Common pole at 2²⁰|P|P|P|P|F|1 density or a|3|
|Same plus a tuned relative quartic|P|P|P|P|F|2|5|

The tuned case cancels a difference at one chosen scale. It does not protect the running. GR means a relativistic vacuum, symmetry-preserving matching, universal metric matter and ordinary effective gravity. It assumes the continuum action.

|Supplement in plan order|Stable positive gravity|43 ppm|Matter tree|Threshold protected|Quartic protected|Extra|Cost|
|---|---|---|---|---|---|---:|---:|
|Invariant order mean|F|F|P|P|P|0|2|
|Foliation at 10⁻⁵|P|P|P|F|F|1|4|
|Forward at 2⁴⁸|P|F|P|F|F|1|5|

The invariant matter mean lacks a physical gravity response or orbital prediction in this construction. Counting an assumed GR orbit there would change its cost to one. The positive constant-pole forward continuation gets the stability point only on the conserved metric probes. Demanding full nonlinear stability or direct clock probes would remove that point for unverified models. The lowest incomplete score cannot select a viable theory. The trilemma concerns the finite positive kernels, states and observables actually tested. Exact Lorentz symmetry can protect matter, but the tested order inverses fail at least one gravity requirement. Added slicing stabilizes a linear metric sector while allowing different kinetic terms. Suppression, a protective symmetry or matching is then needed. Other invariant kernels and states remain open.
