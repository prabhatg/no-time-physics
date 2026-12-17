# A rival that matches one application exactly

[Exploratory forecast](shell-plan.md) · [Independent challenge](variance/README.md) · [Shell derivation](variance/chamber.md) · [Lean](Shell.lean) · [Checks](shells.log)

**Analytical construction.** Finite mean density and Lorentz invariance alone leave a loophole. The following marked point process realizes the continuum response in the mean at a typical event. It fails both an ordinary count test and a second propagation test. The main model remains Poisson. This is an adversarial example with a hidden scale.

## Preparation and rule

Use a single translated integer Minkowski lattice in 3+1 with spacing r>0. Randomize orientation by normalized invariant measure on the Lorentz group modulo the integer stabilizer, and translation uniformly modulo the lattice. This samples an equivalence class, avoiding any supposed uniform probability on boosts. See the [hyperbolic chamber and orbit integrals](variance/chamber.md) and [related light-cone averaging](https://arxiv.org/abs/2212.11035). Invariance holds in law. The spacing is a global nonergodic variable. Use ordinary density p₀(r)=r⁴p(r) with p(r)=42r/(1+r)⁸. Both integrate to one by beta integration. Conditional intensity r⁻⁴ gives ordinary mean intensity one and event-conditioned density p, called the Palm law.

A strict cover is either primitive null or has timelike squared norm r². After signed permutation of spatial axes, integer reflection lowers the time component whenever t<x+y+z ([Shell.reduce](Shell.lean)). Inside the chamber the vector decomposes into null axis steps and time steps. This proves the classification with the converse and the finite witnesses in [the chamber argument](variance/chamber.md). A three-point chain detects a repeated primitive null step. A seven-middle-point diamond with six such null witnesses identifies a time step. Complete intervals are needed and the search radius is unbounded. At a fixed spacing their expected displacement measures, on one causal sheet with σ=τ²−|x|², are

    C₀ r⁻² δ₊(σ),    C₁ r⁻² δ₊(σ−r²),    C₀=1/(8πV),    C₁=1/(24V),

where V is the finite hyperbolic chamber volume. The delta notation includes coordinate volume. The classification is intrinsic but the spacing is invisible to the unmarked order.

For the [target](links.md) use contact M₁ and off-diagonal K=−∫t² G_t dμ with the retarded Klein–Gordon kernel

    G_t=δ₊(σ)/(2π)−θ₊(σ) √t J₁(√(tσ))/(4π√σ).
    d=M₂/(2π),    f(r)=∫t^(5/2) J₁(√t r)/(4πr) dμ.
    w₀(r)=−12d r²/[7C₀(1+r)²],     w₁(r)=2r³ f(r)/[C₁ p(r)].

Assign w₀ on a null cover and w₁ on a timelike cover. Shell.null and smooth prove the cancellations at fixed r. Average over p. The first coefficient integrates to −d, and the second integrates 2r f(r)δ(σ−r²) to f(√σ) inside the cone. This is equality on compact test functions, including spatial dependence. It works for a single mass, the compact tower and the unit exponential spectrum. The preparation explicitly encodes the desired spectrum. Conditioning on an ordinary realization instead gives just 1/7 of the required null strength. Independently shuffling amplitudes and scales makes the absolute null integral infinite for any nonzero mean absolute amplitude since ∫p/r² diverges. The same problem afflicts scale-blind equivariant weights on the two transitive orbits, even on a compact patch meeting the cone.

For μ(dt)=exp(−t)dt, M₁=1, d=1/π. Differentiating the radial Gaussian identity ∫exp(−bt)J₀(r√t)dt=exp(−r²/(4b))/b gives f=exp(−x)(6−6x+x²)/(8π) with x=r²/4. [Exact algebra, Arb and numerical transform checks](shells.py) bound |w₁| by 14000/C₁ via monomial maxima and compare at six squared momenta. Use three labels per class if desired, sending sign(wᵢ) times Bᵢ with probability |wᵢ|/Bᵢ and zero otherwise, independently per edge given the lattice. Here B₀=12/(7πC₀), B₁=14000/C₁. The receiver needs finite labels, while the marking probabilities still need r.

## Price of the construction

For depth ≤T the number of primitive null directions is O(1+(T/r)²). Distinct directions have integer inner product at least one in lattice units, giving angular separation of order at least r/T. Unit timelike points have hyperbolic separation ≥acosh 2. Packing fixed hyperbolic balls up to radius acosh(T/r) plus a constant gives the same bound, and this shell is absent for r>T. Both weights are O(r²) at zero and w₀ is bounded at infinity. Hence local absolute row mass is bounded for deterministic weights. In the independent finite-label version the conditional expected number of nonzero labels is uniformly bounded, so all factorial moments are bounded too.

Ordinary counts behave very differently. For any bounded window of positive four-volume v, E[N|r]=v/r⁴. Jensen gives E[N²]≥v²∫p(r)/r⁴ dr=∞. Changing p cannot repair both second moments in this family. In a fixed patch cutting the cone away from its tip, timelike mean absolute row mass conditional on r is at least a positive constant times r/p(r) as r→0, since f(0)>0 and the delta-sheet volume has positive limit. Thus the second moment of local absolute **row mass** costs at least a constant times ∫r²/p dr, including randomized preparations with these shell means. On [a,ε] the product of this integral and ∫p/r⁴ is at least log²(ε/a) by Cauchy–Schwarz (the integrated square in Budget.sharp with g=√p/r², w=r/√p). Exact smooth matching requires support almost everywhere near zero. This tradeoff concerns the square of the absolute sum, distinct from the sum of squares in [the Poisson bound](budget.md).

## Propagate twice on the same order

Remove the contact and compare E[K_order²] with K*K. Two causal displacements can sum to a nonzero null displacement only if both are null and collinear. In continuum convolution this has measure zero for the two angular measures. On this order a primitive null displacement v can repeat, and no other primitive displacement lies on that ray. Pushing the null sheet through v↦2v multiplies its density by 1/4. There is an extra null coefficient

    (C₀/4) ∫ p(r) w₀(r)²/r² dr = 9/(385 π² C₀)

for the exponential law. Shell.replica proves strict positivity from the nonzero first mean and integrability, even with signs. Independent thinning gives the same repeat product. Compact tests justify the composition by the local bounds. The continuum contact terms cancel in the comparison.

A Z3 countercontrol attaches independent fair bits to vertices, enabling only null arrows from 1 to 0 with four times the weight. This preserves the first moment and forbids consecutive null arrows. It also deletes noncollinear two-null paths. It supplies no full convolution identity. This discriminator is specific to the original marking rule. The count obstruction remains.
