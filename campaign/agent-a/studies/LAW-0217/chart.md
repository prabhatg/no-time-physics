# From a random order to a massless response

[Protocol](plan.md) · [Extension](extension.md) · [Lean steps](Edge.lean) · [Arb and Z3](constants.log) · [Arithmetic calibration](intensity.md)

## One invariant probability law

**Analytical construction.** Take G=SO₀(2,4) for the form 2BC+y², with Minkowski signature (+−−−) on y. Draw g modulo the integral stabilizer Γ using invariant probability, and take all primitive null vectors in gℤ⁶ with B=b in [1,2]. Write each as

    P(b,x) = b(1,x,−x²/2)          in coordinate order B,y,C.
    P(b,x)·P(c,y) = −bc(x−y)²/2.

Project to x and supply the Minkowski order. The second equality and the translation identity are proved in [Edge](Edge.lean). The chart is related to the [conformal embedding](https://arxiv.org/pdf/2001.01281#page=14). The lattice and the height cut break the full conformal symmetry. Primitive positive representatives give a simple process. For translations by a use y→y+Ba and C→C−a·y−Ba²/2. The Lorentz group acts on y. Both preserve the cut.

Finite covolume follows from arithmetic reduction as detailed in [the count audit](cusp/README.md). Translations leaving all compact sets in spacetime do so in G. By the [Howe–Moore theorem](https://doi.org/10.1017/CBO9780511758898.004) matrix coefficients on the orthogonal complement of constants in L²(G/Γ) vanish there. The group is connected simple up to finite center, with no nonzero invariant vector on this complement by transitivity. Thus the process is mixing for translations, including sequences of null translations. Ergodicity follows. Translation covariance does not make its site marks independently sampled. Independent thinning preserves translation mixing by conditioning on the process for disjoint bounded observations and then by approximation.

There is no local random choice of lattice at each vertex. It is the height within one realization that varies. The dynamical hypothesis is a causal linear transfer on this same order for each species. At receiver i sum w Uᵢⱼ ψⱼ over selected past-null edges, with identity transporter for neutral fields. Composite transfers multiply in path order with specified local insertions. No conservation of four-momentum, invariant potential for U or nonlinear metric dynamics is assumed to follow from this rule.

## What is seen from a site?

**Analytical disintegration.** The intensity of primitive vectors is invariant on the punctured null cone, hence proportional to δ(2BC+y²)dB dC d⁴y. On the chart this gives λ b³ db d⁴x with the half included in λ. Finiteness and positivity follow from the [moment estimates](cusp/README.md). For retention probability w₀(b) set Z=∫b³ w₀(b)db. At a typical retained site (Palm sampling), translate x to zero. Its height has law b³w₀(b)db/Z.

For clarity, unfold the lattice sum over primitive roots in each integral orbit. Summing representatives of the cosets modulo the root stabilizer tiles the quotient by that stabilizer. Fixing the image of the root leaves Haar measure on its real stabilizer modulo its integral stabilizer. This follows by group integration along fibers, first on nonnegative functions. The following description is the same on every orbit.

Unimodularity gives an integral companion pairing to one with the root. Their plane is unimodular. Its orthogonal complement is unimodular of signature (1,3), hence odd (the signature difference is not a multiple of eight). Add a vector of odd norm from the complement to the companion if necessary, then subtract half its new norm times the root to make the companion null. The new complement is the odd unimodular lattice I₁,₃ by [indefinite classification](https://www-fourier.univ-grenoble-alpes.fr/~peters/Books/QuadraticForms/QuadForms.pdf#page=69). This splits off a hyperbolic plane. Integral reflections of transverse axes handle component choices.

After scaling the root to b e_B the other lifts take the form

    B′ = b(j−z·v−n z²/2),    y′ = Λ(v+n z),    C′ = n/b,
    2jn+v²=0,    gcd(j,v,n)=1.

Here j,n and the four coordinates of v are integers. This parametrizes the stabilizer by a Lorentz factor Λ and a shear z. Indeed fixing e_B leaves a Lorentz transformation on its orthogonal quotient, and the image of its null companion then fixes the shear and the remaining entries by polarization. The group volume is product Haar times dz since the Lorentz determinant is one. After reducing Λ on the right by integral isometries, the shear fiber has uniform measure modulo integral vectors of even norm, equivalently averaged on the finite cover [0,2)⁴. These integral isometries and shears exhaust the stabilizer by the same parametrization. For linearly independent integer v,u the two phases z·v,z·u modulo one are jointly uniform by surjectivity of the torus homomorphism.

## Exact one-step law

A null neighbor has n=0. Write v=m v₀ with v₀ primitive null, m≥1. At height c=B′ its displacement is mΛv₀/c. Saturation of the two-dimensional lattice span means m=1. For fixed m the shear average over primitive lifts is φ(m)dc/(mb), by counting coprime j per period m. The [transverse chamber calculation](../LAW-0215/variance/chamber.md) gives coefficient C₀=1/(8πV) on δ₊(x²)d⁴x per future or past primitive sheet. In Klein coordinates the chamber has ordered nonnegative entries of sum ≤1 and density (1−|z|²)⁻². Put z=(1−t,tu,tv), 0≤v≤min(u,1−u), 0≤u≤1, 0≤t≤1/(1+u). Integrating out t with Jacobian t² leaves 1/[2(1+2u−u²−v²)]. The log integral over v and [Acb quadrature](constants.py) give V≈.0763304661814.

The sheet scales by (c/m)². In the hard band the saturated coefficient is C₀ E[1/b]∫₁²c² dc. All raw neighbors multiply this by Σφ(m)/m³=ζ(2)/ζ(3), by the divisor sum for φ. A separate [order reader](reader/README.md) selects only the nearest neighbor on each null ray. Its exact classifier requires the whole past. In the open-bottom variant 0<b≤2, that neighbor has m=1 and c uniform on (2−b,2]. [Lean](Edge.lean) checks two height integrals.

| Observable | Sheet coefficient C | Calibrated weight 1/(2πC) |
|---|---:|---:|
| [1,2] saturated | .756805933525 | .210298223153 |
| [1,2] nearest | .778843476309 | .204347789939 |
| (0,2] nearest | .880366085937 | .180782683061 |
| [1,2] raw | 1.03563804573 | Infinite local second moment for nonzero constant weight |

**Analytical with certified constants.** The first three yield exactly δ₊/(2π) in the mean with bounded degree on bounded depth windows. This recovers the 3+1 massless retarded Green function. In 1+1 the target is half the interior indicator, already attainable on Poisson sites with positive weight 1/(2 density). The dimensional distinction in [Agent B #467](https://github.com/prabhatg/no-time-physics/pull/467) matters.

## Propagation does not compose

Consider two successive saturated steps along the same ray. The next lift must be k times the first neighbor minus the root by orientation and consecutive determinant one in the same plane. With root height b and neighbor a the next height is c=ka−b and its displacement from the root is kΛv₀/c. Therefore the bare repeat coefficient divided by C₀ is

    H = (1/Z) ∫ b² db ∫ da Σ_allowed k (a−b/k)².

In [1,2] require a,c in the band, so k=2 or 3 almost everywhere. In (0,2] for nearest arrows use a>2−b and k=floor((2+b)/a), so c>2−a by [Edge.next](Edge.lean). At fixed k intersect (2−b,2] with ((2+b)/(k+1),(2+b)/k]. For k>N the b interval and a interval have width ≤4/(N+1) and c/k≤2/(N+1), giving a tail ≤64/(N+1)⁴. Integrating the polynomials gives H≈.219725651578 and .339925888927 respectively. After both weights the unwanted δ₊ coefficients are **.005065405214** and **.005791087444**. The continuum convolution is entirely interior. Scaling the physical chart length by ℓ scales both repeat coefficients by ℓ² after recalibration. They vanish only in a singular dense limit with density proportional to ℓ⁻⁴.

For three steps b,a in (1.5,1.6) allow c=2a−b, d=2c−a, with displacement 3Λv₀/d. [Z3](constants.log) gives a positive lower bound on d/3 throughout. These repeats also occur for hard nearest edges since all three individual edges have m=1. Vetoing straight turns eliminates this atom but leaves the [joint support tests](turn/README.md) and [small-turn bound](rare.md).
