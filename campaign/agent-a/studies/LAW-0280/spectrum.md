# Which vacuum, which time?

[Core proofs](Core.lean) · [Numerical and exact controls](checks.log) · [Passivity audit](passive/README.md) · [Thermal and Ramsey records](records/README.md)

## A different microscopic assumption

Take a periodic hypercube with all four sides tending to infinity. Spacing ℓ in all directions, unit charge, ℏ=c=1. The physical continuation selects axis four as Euclidean time. The target has one time and three spatial coordinates. In lattice units let

    D(p)=m+Σ(1−cos pμ)+i Σγμ sin pμ.

This is the nearest-neighbor Wilson operator at r=1. The even free determinant is the square of M²+Σsin²p. Each wμ=1−cos pμ is nonnegative. At m=0 there is precisely one zero modulo 2π, with four Dirac components. The first-order expansion is iγ·p. Each corner with j components at π has an added scalar mass 2j. The previous ordered walk also had centers at the odd half-π points. They cannot be zeros here. [Wilson.unique](Core.lean) proves the algebraic equivalence for all four w's. The Clifford product, periodic trigonometry and identification of one Dirac field per copy are analytic.

Put b=1+m+Σspatial wᵢ and s²=Σspatial sin²pᵢ. Then

    C=cosh E=(b²+1+s²)/(2b)
    b x²−(1+b²+s²)x+b=0,    x=exp(−E) or exp(E).

There is one reciprocal positive pair per momentum. No negative transfer pole survives (Wilson.piGap). One may take the two spin-degenerate energies ±E, subtract the filled energy and assign each particle or hole positive energy E. This choice agrees with the positive Euclidean decay, stronger input than a phase observed once per integer. At real nonzero m the rest energy is ln(1+m) for m>0. With B=7+m, s²≤min(3,2(B−b)), so C≤(B²+1)/(2B) by Wilson.lifting and Wilson.upper. Likewise C≥(b+1/b)/2. Thus at m=.25 the real-time one-body phase stays at least 1.16059 radians from π, even at the highest corner. Gaps by number of spatial π components are .223144, 1.178655, 1.658228 and 1.981001. The eight all-odd half-π points have E=1.607598. These are [Arb evaluations](checks.py). Multi-particle phases can still wrap.

With a=1+m, the slope of E² in |k|² at the origin is ln(a)[1/a+2/(a²−1)]. Its square root is .985857 at .25 and .999999667 at .001. This measures the rest/kinetic mass mismatch. It is neither a measured limiting speed nor the group speed at rest. At m→0 the coefficient approaches one. A massive graph at finite spacing has no exact Lorentz symmetry.

## What changed physically

This builds on [positive transfer matrices](https://bib-pubdb1.desy.de/record/396349) and [Wilson and Ginsparg–Wilson fermions](https://arxiv.org/abs/hep-lat/0405024). The scalar difference explicitly breaks naive chiral symmetry. In the interacting theory a critical mass generally needs tuning. Domain walls introduce an [extra direction](https://arxiv.org/abs/hep-lat/9206013). Overlap constructions change the chiral relation and the range. A single chiral Standard Model generation has not been built here. The old paired sea cancellation depended on its exact grading and occupation. Counting doublers alone would not prove it.

The Euclidean rule is local. The real-time generator obtained from the transfer logarithm need not be strictly finite range. No proof that integrating over arbitrary frames or adding the contacts below preserves reflection positivity is assumed. There is no dynamical sum over causal orders. The alternative gives up the original strict circuit in exchange for an energy calibration.

## Work and complete passivity

At fixed charge in finite volume allow every cyclic unitary within the sector and measure work by the change of mean energy at identical initial and final Hamiltonian. Coherence between distinct energies allows a lowering rotation, by diagonalizing each two-level restriction. Within degenerate blocks diagonalize freely. For a diagonal state sorted by increasing energy, passivity holds exactly when larger energies have no greater population. A violated pair permits a swap. For sufficiency write every sorted energy as a common minimum plus a sum of nonnegative energy increments times upper-level step functions aₖ. For each step choose bₖ between populations on opposite sides. Then (pᵢ−bₖ)(aₖⱼ−aₖᵢ)≥0. Squared matrix elements of a unitary have both stochastic sums one. The bₖ part cancels. [Wilson.cut, ordered and swap](Core.lean) verify that implication for arbitrary finite step decompositions and doubly stochastic transitions. [Work.passive](passive/Work.lean) covers the ground bound. A unique gapped pure ground follows once the energy and sector are specified.

[Pusz and Woronowicz](https://doi.org/10.1007/BF01614224) use **complete** passivity for the ground or thermal classification. A Gibbs state remains ordered in every tensor power. For unequal positive adjacent inverse temperatures in a full-support finite state, choose integers whose ratio lies strictly between the ratios of the two energy gaps and the two log-population gaps. Swapping the resulting product levels extracts work. Zero probabilities above an occupied excited level permit activation by enough excited copies against one missing level and ground spectators. These statements assume unrestricted operations within the model and allow inverse temperature zero. Further conserved charges change the ensemble.

For B's explicit populations (.5,.3,.2) on (0,1,2), exhaustive occupation counts give the first inversion at **nine copies**. One product state at energy 9 has weight 19683/10⁹, another at energy 10 has 20000/10⁹. One swap extracts 317/10⁹ energy units. [Enumeration and Z3](checks.py). Cost of gates and preparation has not been subtracted. A single-copy passive state need not set a thermal time.

The principal Hamiltonian of #598 already has a ground state and still cancels the responses. A 2π shift on the empty subspace leaves integer records fixed and changes inferred work. The [independent kick test](passive/README.md) gives negative work −.287399 and positive work .213583 or .714564 at identical integer-time data. Euclidean decay or additional energy measurements break the tie. The [modular test](records/README.md) recovers a flow for a faithful thermal state given a specified observable algebra. A rank-one vacuum on the full finite algebra is not faithful. Neither passivity nor the choice of a pure state fixes an absolute time scale.
