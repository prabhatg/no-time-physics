# Calibration and the obstruction on an order

## One local update

Orient each link from u to v. Integer flux L and staggered occupation n obey
$$
\mathrm{div}\,L=n-n_{\rm sea},\qquad
H=\frac a2\sum_\ell (L_\ell+qF_\ell)^2
+m_{\rm lat}\sum_i |n_i-n_{\rm sea,i}|-
\frac1{2a}\sum_{u\to v}(\chi_v^\dagger U^-_{uv}\chi_u+\mathrm{h.c.}).
$$
Units $e=\hbar=c=1$. F is an oriented path from the positive external charge to the negative one, or uniform on a ring. A hop u→v removes a fermion at u, creates one at v and lowers L by one. Each configuration in the resulting superposition obeys Gauss at both ends and every other event. The total occupation is unchanged. [Lean](Flux.lean) checks those identities. Gauss preservation puts no bound on whether a chosen product of such unitary gates preserves H.

## Regular chain first

Use alternating staggered sites and eliminate the gauge constraint by cumulative charge. Keep a global integer winding on the periodic chain. Use real negative hopping in the fixed-number basis, fixing the ring twist accordingly. Each transition changes only one link. Keep $|\mathrm{mean}(L)+q|\le3$ and all neutral matter configurations. Use $m_{\rm lat}=m-a/8$ for the light-mass test, following [Dempsey, Klebanov, Pufu and Zan](https://arxiv.org/abs/2206.05308). The lattice counterterm and canonical hopping normalization are physical inputs. The constant from measuring mass relative to the sea cancels in differences. Condensate magnitude with its angle sign is $(N/2-\langle N_{\rm defects}\rangle)/(Na)$.

The continuum target is $\Sigma=e^\gamma/(2\pi^{3/2})=0.15992883$ and $\sigma(q)=m\Sigma(1-\cos(2\pi q))+O(m^2)$. The angle is the background field angle $2\pi q$. At circumference 8 the massless finite-volume condensate uses the multiplier $\exp[-2\sum_{j\ge1}K_0(8j/\sqrt\pi)]$ and is 0.15790906. The last of five direct diagonalizations gives 0.15885131 at N=14. A linear intercept in $a^2$ from the last three sizes gives 0.15769196. At N=10 varying the mean-flux cutoff from 2 through 4 leaves 0.15996049 unchanged at the reported precision. No extrapolation uncertainty is claimed.

| q | Linear target at m=.02 | N=14 density difference | After subtracting m=0 difference | Derivative at zero |
|---|---:|---:|---:|---:|
|1/4|0.00319858|0.00309096|0.00303934|0.15885131|
|1/2|0.00639715|0.00635044|0.00635044|0.31770262|
|1|0|0|0|0|

The zero for unit charge on the ring follows exactly by shifting the winding. It is not a measurement of pair formation. The quarter-charge massless artifact 0.00005162 is retained. These are finite deterministic calculations. See [regular.py](regular.py) and [all sizes](regular.log).

**Open string.** In a separate heavy-mass experiment with 16 sites and a=1, put positive external charge at an occupied odd site and negative charge at an empty even site, near the center. Use an offset on the intervening odd number R of links. Compare the ground energy with the source-free chain. An isolated boundary experiment starts at an occupied end with incoming unit flux, one missing fermion and zero outgoing flux. It has different surface corrections from a source embedded inside a chain. The first estimate uses $4M_{\rm end}$ from the bare tension 1/2. A later comparison fits $C+\sigma R$ through R=1,3 and uses the mean potential at R=9,11 as plateau. The inferred $(E_{\rm scr}-C)/\sigma$ is a diagnostic, not an independent fit prediction.

| Bare lattice mass | Isolated end | Lowest neutral gap | $4M_{\rm end}$ | Plateau | Fitted crossing | Flux 1/2 bracket |
|---|---:|---:|---:|---:|---:|---:|
|1|1.08291|2.65216|4.33165|2.32608|4.84626|3–5|
|2|2.05092|4.59712|8.20369|4.20289|8.47227|7–9|
|4|4.02829|unmeasured|16.1132|unresolved|unresolved|beyond 13|

At mass 1 the average interior field falls from 0.956 at R=3 to 0.028 at 5. At mass 2 it falls from 0.993 at 7 to 0.00285 at 9. Screening energy, fitted plateau and neutral excitation are distinct. Brackets reflect discrete spatial resolution. The references are ground states, not decay rates. [Cross-check](audit.log).

## All covers of a finite order

Take a 1+1 Poisson diamond conditional on four interior events and add root and tip. Independent coordinate orderings give 24 equiprobable relative permutations, counted with their multiplicities even for isomorphic orders. Compute the transitive reduction. Longest-chain height from the supplied root starts at zero. Every edge points to greater height, but can skip heights. Fill even-height sites in the reference sea. This makes the root an occupied starting site. It does not make every cover connect opposite sublattices. Two branches of two and three covers joining the same tip already give an odd cycle, forbidding that choice for **any** binary staggering.

Store one flux per cover. Enumerate the physical space by generating all $L_\ell=-1,0,1$ and retaining exactly the occupation determined by the divergence when it is binary. Fermion signs count occupied sites between endpoints in a fixed ordering. All hopping pairs stay inside this space. Keep every cover, including skipped layers. Use $m_{\rm lat}=1$ and assign length cost $a=1/\sqrt\rho$ to every cover. This is a model input, not a Lorentzian length. Varying a also changes hopping. At fixed count the hosts have identical rank laws. This is not a fixed-volume continuum limit.

**Primary diagnostic.** Put external unit charges at root and tip along a longest path with u-rank tie break. These endpoints are timelike. The table shows ground energy relative to zero background, averaged exactly within each height. The assigned distance proxy is ah. No sampling error enters enumeration. The numerator is a whole-host energy, with the same occupation sector in each subtraction.

| Height h | Orders | a=1 | a=2 | a=3 |
|---:|---:|---:|---:|---:|
|2|1|0.979|1.973|2.963|
|3|13|1.250|2.004|2.017|
|4|9|1.638|2.798|3.402|
|5|1|2.246|2.061|2.024|

Mean flux first drops below 1/2 between heights 2 and 3 in all three bins, corresponding to proxy intervals 2–3, 4–6, 6–9. This cannot define a universal breaking length. At a=3 two four-hop orders differ in energy by as much as 0.550. At a=2 the spread is 1.058. Across all hosts the mean energies for q=1/4,1/2,1 are (0.09976,0.40777,1.42569), (0.20969,0.84171,2.30269), (0.31802,1.27297,2.57607). These are finite path energies. A small-m vacuum tension cannot be read off them.

**Moving laboratories.** Per a, 128 independent permutations generated from equal-area diamonds at each boost 1,4,16. Unit-charge rest mean energies are 1.425 ± 0.029, 2.319 ± 0.041 and 2.592 ± 0.061. Largest standardized difference over recorded columns was 1.846 or less, under the six-SE diagnostic. Rescaling a single realization leaves ranks unchanged. The area is $4a^2$ with physical number density $1/a^2$ conditional on the count. Ties in the path rule are resolved with the same realizing pair, which is extra structure. See [covers.log](covers.log) for every permutation, sample index and SE. The first five columns after identifiers are height, edges, basis size, skipped edges and equal-parity edges. Each q then gives energy difference, line flux and mass expectation.

**Spacelike correction.** Enumerate all 72 interior incomparable placements. Compare both charge orientations and all shortest undirected routes. In 66 placements the distance is two hops, in six it is three. Conditional mean squared embedded length is $8a^2|\Delta i\,\Delta j|/25$ by the independent rank spacings. At a=2 the two groups have RMS lengths 1.868 and 2.066, mean energies 1.971 and 2.530, mean line flux 0.919 and 0.493. At a=3 they give energies 2.852 and 3.249. Two nearby bins do not establish a plateau. See [spatial.log](spatial.log).

**Cutoff correction.** The original bound on dynamical L is not invariant under changing the path. On the a=3 diamond, increasing it from one to two changes the line field from 0.9554 to 0.4796. At integer q, instead bound physical flux $L+qF$. For another path G between the same endpoints, relabel $L'=L+q(F-G)$. Its divergence is unchanged and the shifted Hamiltonian is identical. [refine.py](refine.py) confirms exact sparse equality on 76 alternative routes at a=2. The same fixed readout agrees as well. Reading the changed route itself can differ by 0.971. Orientation differences remain. For fractional charges relabeling by nonintegral flux is unavailable. This repair does not retroactively reinterpret the primary table.
