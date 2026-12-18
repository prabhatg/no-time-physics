# What can the laboratories measure?

[All small orders](small.log) · [Diamonds](diamond.log) · [Alternative masks](occupancy.log) · [Full regions](region.log) · [Source and mirror checks](detectors.log)

## Entanglement and ordinary correlation

Enumerate all lower triangular transitive strict relations through six events, once per labelling compatible with the fixed ordering. Choose all unordered pairs of two-event chains with incomparable cross pairs and nonsingular internal commutators, including non-cover pairs. Form the union of their pasts and duplicate the two exclusive sides. [labs.py](labs.py) verifies all four pair embeddings, closure, and commutator agreement. These labelled cases have no physical sampling weights.

| Property above 10⁻⁸ | Past factor | Global SJ |
|---|---:|---:|
| Nonzero mutual information | 1,376 | 2,744 |
| Positive logarithmic negativity | 0 | 2,443 |
| Covariance changes on replacing exterior by duplicated past branches | 0 | 4,019 |

There were 4,882 cases. The generic comparison changes the exterior, including deleting some events. The [five-event family](branches.md) isolates adding future events alone. For two canonical pairs a negative partial transpose certifies entanglement. A zero result for larger regions is not generally a separability test. Log columns are n, relation bit mask in lower-triangle row order, four zero-based event indices, then mutual information, log negativity and maximum covariance change for the past factor and SJ in that order.

**48 independent Poisson preparations.** Compare two spacelike diamonds of radius .42 at centers ±.47 inside a parent of radius 1. For each state compare the same records with all exterior events present and with only the union of the two pasts. Retain the full parent response. A detector reads normalized sums in equal time bins. Gaussian entropies use positive symplectic eigenvalues ν of $(iJ)^{-1}V$ and occupations ν−1/2. Reverse the sign of the second lab's J to calculate partial transpose. All entropies use natural logs.

* Every raw SJ block changed. The median maximum change was .267 and .449 at means 256 and 768. The past factor stayed fixed to numerical tolerance.
* The two-bin comparison retained 11/24 and 24/24 samples. Three had empty bins and ten singular commutators at the smaller size. At 768, median SJ information was .001354 versus .001974 after restriction. The past factor gave .011656 both times. All accepted two-bin log negativities were zero within tolerance.
* All 48 four-bin attempts lost at least one time bin to empty sampling. [Exploratory](extra.md) occupancy grouping retained 14/24 at 768, none at 256. Median full 768 information was .005411 for SJ and .037897 for the past factor. These are different observables. No continuum extrapolation is justified.

**Full local event algebras.** Both laboratories taken together have singular local commutators in all 48 preparations. Simply omitting the commuting modes would change the experiment. In [region.py](region.py) split each real space into kernel Z and nondegenerate range X of J using orthogonal bases. For a Gaussian classical center Z, condition the quantum covariance to $V_{XX}-V_{XZ}V_{ZZ}^+V_{ZX}$ by completing the Gaussian square. The entropy functional used for differences is the quantum entropy of this conditional covariance plus $\frac12\log\det' V_{ZZ}$. The additive differential entropy constants cancel when the joint stochastic central rank equals the sum of local ranks. The union has block diagonal J. The rank check succeeded in all cases, with both 1e−9 and 1e−7 tolerances. Deterministic null directions carry no information. This computes a classical–quantum Gaussian mutual information with no global or local Weyl truncation. It differs from treating an individual continuous center as having finite absolute von Neumann entropy.

| Mean count | Median joint center dimension | Median classical information | Median total information |
|---:|---:|---:|---:|
| 256 | 11 | .08359 | .14144 |
| 768 | 22 | .08886 | .28637 |

**Long-distance control.** In an outer region consisting of only two spacelike disjoint diamonds, J is exactly block diagonal and so is its positive part. Their complete SJ mutual information is exactly zero at any separation. The Minkowski massless vacuum has a positive lower bound even from equal-time ball averages alone. For equal ball radius R=3ℓ and center distance D, use $W=1/(4\pi^2 r^2)$ at equal times. Two uniform points in a ball have difference radius density $3s^2(1-3s/(4R)+s^3/(16R^3))/R^3$. Average $1/s^2$ for the self variance and $\log[(D+s)/(D-s)]/(2Ds)$ for the angular cross covariance. Their ratio ρ gives $-\log(1-\rho^2)/2$ nats. This yields .000406905 and .000024421 at D=12ℓ and 24ℓ. The [free scalar large-distance result](https://arxiv.org/abs/1304.7985) for complete balls has leading term $4(R/D)^4/15$, about .00104 and .0000651 respectively. The disconnected SJ preparation lacks a common exterior. This is a boundary-condition counterexample, not a large connected-diamond limit. The embedded trials above probe smaller separations. A controlled connected comparison at D≫ℓ remains open.

## A Weyl budget from realized counts

Keep the unprojected parent state of 304 at r=4. Inside a local region of N points assign
$$p=\mathrm{round}\left[{2\over9\pi}(1.2289079071)^3(3N/(2\pi))^{3/4}\right]$$
positive modes and their partners from the restricted commutator, and project the restricted W onto that space. In code use the square root of the certified lip root. Arb checks every rounding against the full bracket. The map uses counts once the dimension, inferred volume law, spatial frame convention and equality of a spatial cutoff to an invariant mass are supplied. These choices are extra physics. The four-event example has budget .2133 before rounding, hence zero pairs. Its zero commutator is silent. Requiring at least one pair instead creates the certified $1/\sqrt5$ spacelike entry. The same [304 four-event calculation](../LAW-0304/state.md) applies.

On the original 30 parent histories at three fractions a, 6/90 regions returned no modes. **All 84 nonempty projections changed a spacelike zero inside the region.** Separate linear maps on two mutually spacelike laboratories preserve cross zeros since their entire cross block vanishes. Spacelike zeros within one projected region have no such protection.

| Parent mean | a=.55 | a=.70 | a=.85 |
|---:|---:|---:|---:|
| 128 | .02331 / 10.72 | .00662 / 37.77 | .00403 / 62.01 |
| 512 | .01267 / 19.73 | .00950 / 26.32 | .00435 / 57.53 |
| 2048 | .01768 / 14.14 | .01124 / 22.24 | .00513 / 48.75 |

Each entry is mean $\eta\ell^2$ and the implied $G/\ell^2=1/(4\eta\ell^2)$ using embedded joint area. The second number is also the effective number of identical independent scalar fields required if $G=\ell^2$. It is not a particle count. Different spins, gauge constraints, interactions and contact terms can change entropy. Changing the area to the local counting estimate leaves the discrepancy (last column of weyl rows). The smaller .55 cell at 128 retains only six samples. No common coefficient within 20% was obtained. Three finite sizes cannot exclude later asymptotic convergence. The 301 relation $G/\ell^2=1/(2\pi\sqrt6\beta r^2)$ can match one chosen entry via free β. At 2048 and .70 this requires about .000183. The oscillator first law in [sources](sources.md) supplies no β.

## Mirror and photonic detectors

[Inherited bound](../LAW-0303/slab.md) · [Code](detectors.py)

Use Spin(10) squares on every orbital of the strong half at the B cut. In the inherited atomic self-energy approximation the weak profile is proportional to $t^{j-1}$. At the last weak orbital its squared amplitude before dressing is $b=(1-t^{-2})/(1-t^{-2m})$. The auxiliary zero-mode equation puts amplitude $-t\sqrt b/(14.5g)$ on the attached auxiliary orbital up to a phase. Thus the normalized weak interface weight is $b/[1+t^2b/(14.5g)^2]$. Numerical direct diagonalization in the .05 window agrees to 1e−9 at every tested depth m=2,4,8,16,32,64 and ratio g/2=1,…,30. It decreases slightly toward a nonzero limit. At m=64 the minima over couplings at t=2,4,6 are .74733,.92107,.93338. Every final doubling changes less than 4×10⁻¹⁵. The true interacting bound at g=60, t=2 is still >.286 on the adjacent layer in the wider .1 window. The .05 split [distinguishes the two witnesses](../LAW-0304/records.md) by .51885 interface weight, or .00001297 on the cap. No exact many-body gap calculation or confinement conclusion follows.

A photonic analogue should record the same event tags for all three masks. Aim at 2,048 recorded events per original diamond, about 3,016 unique tags per overlapping pair on average. For each run compute the normalized count clock and d/T overlap estimate before and after random halving, and with one spatial half removed. The [304 paired synthetic pilot](parent-records.log) gives standard deviations .004812, .006217 and .005952 on the respective differences. At the pilot noise level the large .159 and .1835 effects each exceed five standard deviations in one run. Use repeated runs to estimate nuisance effects. Demonstrating equivalence within .005 for the small random-loss ruler difference at five standard errors requires 39 runs at zero bias, 50 allowing the pilot offset. Plan **128 independent pairs** (about 386,000 unique tags) giving |bias|+5 SE ≈ .00335. This is a planning estimate, not a validated five-sigma tail probability. Tag efficiencies, pileup, jitter, common source noise, lost gates and multiple comparisons need calibration. The initial geometry and clock reference are supplied.

For a quantum simulator, reconstruct both field quadratures of each lab with a common phase reference and repeat the source split at k=1,2,4. Compare the measured EPR sums .5,1.25,1.625 and verify commuting cross settings. Heating can imitate missing correlations. Keep missing-channel and vacuum controls. For the mirror test a qubit or cold-atom emulator needs charge compensation, hopping calibration and layer-resolved addition/removal spectra. No hardware frequency is predicted.
