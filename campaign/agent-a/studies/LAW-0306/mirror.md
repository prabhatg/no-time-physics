# Does a different interaction eliminate the mirror?

[Registered grid](review-plan.md) · [Full Fock code](mirror.py) · [All rows](mirror.log)

The [previous](../LAW-0305/measurements.md) finite-coupling extrapolation used an auxiliary self-energy. That failure alone cannot identify a failure of the interaction class. Here change the interaction and the method. Adapt the charge-four term of [Wang and You, Eq. 18](https://www.mdpi.com/2073-8994/14/7/1475) to the [Wilson slab with a B cut](../LAW-0303/slab.md). Use independent quartets of equal hopping flavors in a fixed spin basis on the strong side. Each quartet has
$$D=1-(c_1 c_2 c_3 c_4+\mathrm{h.c.}),\qquad H_{\rm int}=g\sum_x D_x.$$
It has SU(4) flavor symmetry and conserves number modulo four. Continuous particle number would require an extra charge reservoir. No Spin(10) embedding, dynamical gauge field, symmetry restoration or identification with the cosmological X sector is assumed. The unique zero-energy state is the equal empty/full superposition in the stated ordering. The orthogonal combination costs 2 and all other local states cost 1. The constant shift is omitted in the numerical energies.

## Bound with spatial motion

Work in finite periodic space as in 303, zero gauge background, open layers, weak A through m and B through m−1. Use any normalized ground state Ω. For one strong quartet x write $H=gD_x+H_{\rm rest}+S_x$, where S is its hopping star. The norm bound $M=4\sqrt{13}$ uses the squared Wilson row length $9+6/4+6/4+1=13$ for each flavor. All incident hopping terms are in S. With P the local ground projection, $PSP=0$. The product trial state implies $\min H_{\rm rest}\ge E_0$. Project the eigenvalue equation onto $Q=1-P$ to get $\|Q\Omega\|\le M/g$.

Use the spectral column norm $\|O\|_\Omega^2=\langle\{O^\dagger,O\}\rangle$ including addition and removal. For the strong interface annihilator b set $X=[b,P]$. Then $[D,X]=b-QbQ$ since b connects P only to energy 1. The X anticommutator is bounded by identity, using the two orthogonal half-norm-squared states $bP,b^\dagger P$ on the singlet. The anticommutator of QbQ is bounded by Q. Both operators are odd and their distinct-site anticommutators vanish. Normalized Fourier sums thus have column norms at most 1 and M/g. For $Y=[S,X]$ each local operator norm is at most 2M. Stars of a fixed layer and spin component overlap only within two spatial steps, at most 25 centers including self. The bound on the Fourier column is $\sqrt{25\cdot8}\,M$ by summing anticommutators. This argument allows spatial scattering.

Exactly at a nonzero corner let $t=\sum_i(1-\cos k_i)$, s=0, $w_j\propto t^{j-1}$ normalized on the weak A sites. Write $a=\sum_j w_j A_j$, $c_m=tw_m$. Then $[H,a]=-c_m b$ and
$$[H,a+c_m X/g]=c_m(-QbQ+Y/g)$$
with Fourier sums understood on the right. Projecting onto $|\omega|>.1$ using the squared spectral moment and removing the dressing gives
$$\sqrt{1-\mu_a}\le d=\frac t g[1+10 M(1+\sqrt{200})].$$
For d<1 the adjacent A detector obeys
$$\sqrt{\mu_{A_m}}\ge\sqrt{(1-t^{-2})(1-d^2)}-1/t$$
by decomposing the single layer into its projection onto w and the orthogonal remainder. Only positive right sides are useful. At t=2, g=10,000 this guarantees more than .8090 on the profile and .0778 at the interface. At g=100,000 the bounds are .9980 and .1333. The argument is analytic, with Arb evaluation. It excludes a uniform .1 gap at these corners in this regime. A single point does not establish a positive integrated density, an exactly massless excitation at finite g or the fate at intermediate coupling. The earlier Spin(10) g=60 bounds .4573 and .286 remain separate.

## Correlated finite reduction

Freeze the spatial label at a corner and retain one weak A1, strong B1,A2,B2 per flavor with hopping t,−1,t. This models a four-orbital synthetic chain. Applying local quartets directly to the frozen orbitals removes scattering and changes matrix elements relative to actual momentum projection. Treat it as a separate test. The 16 fermions span 65,536 Fock states. Hopping and the quartets preserve the differences of flavor populations. There are 369 sectors and 35 representatives under flavor permutations (an odd permutation can be compensated by a flavor phase). The largest dimension is 1,810. We use sparse minimum eigenvalues and dense low-window diagonalization in the sectors reached by adding and removing one flavor. The run checks the ground sector, eigenvector residuals, total response and the free equation $t^2 W_B=\omega^2 W_A$ transition by transition. It is numerical, without an interval eigenvalue proof.

| t | g | Lowest nonzero population-difference energy | A1 weight below .1 | B1 weight below .1 |
|---:|---:|---:|---:|---:|
| 2 | 6 | 1.26653 | 0 | 0 |
| 2 | 20 | .041801 | .988987 | .000432 |
| 2 | 60 | .001456 | .998880 | .000000530 |
| 2 | 200 | .0000390 | .999900 | 3.81 × 10⁻¹⁰ |
| 4 | 60 | .023828 | .995397 | .0000353 |
| 6 | 60 | .124963 | 0 | 0 |
| 6 | 200 | .003179 | .999094 | .000000280 |

The .05 and .1 integrated weights coincide on this grid. Even g=0 has no weight in the windows, so the low-g zeros do not demonstrate an interaction-generated gap. A layer-resolved qubit or cold-atom simulator should monitor both addition and removal on A1 and B1. The strong layer alone would hide the near-zero transition. The two methods agree about relocation at strong coupling but leave the mobile intermediate window unresolved. There is no new bound-state spectrum, stable relic or confinement result.
