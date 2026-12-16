# A power bank that imitates a changed coupling

[Arb scan](scans.py) · [135 designs](copy.csv) · [Lean](Support.lean) · [Z3](solve.py) · [Checks](tests.log) · [Exterior test](witness.md)

## Equal inputs, different routes

**Model.** Use the [same integrated interaction](scattering.md) throughout. Units of transverse distance below are a. A source of nominal E is coherently controlled between compact disks of radius w=.002 centered at 0 and 4. The meter has N packets on radius r=1 or 2 and N auxiliary packets of positive null momentum. Let nᵢ be regularly spaced unit directions with arbitrary common rotation. The logical meter coordinates Xᵢ are within w of r nᵢ, relative coordinates |ξᵢ|≤j. Each active momentum pᵢ and power momentum qᵢ lies in (1±h)p/N, as does the source in (1±h)E. Keep these variables, the incoming logical state and every spectral amplitude identical between hypotheses. Take d=.05, G=1, p=.001E, λ=4GEp=π/(3 log 2). Rerouting is allowed inside the unobserved apparatus.

* Full coupling. At crossing use active Y=X and parked Z=X+(L−r)n+ξ.
* Half coupling. At crossing use Y=X−(1−α)ξ and Z=X+αξ, where α=pᵢ/(pᵢ+qᵢ). Every carrier gravitates.
* Afterward undo each encoding on the meter side without any knowledge of the source state. These two different devices implement the same public interface. Measuring the internal routing distinguishes them.

Both maps are invertible, translation equivariant and of unit Jacobian. The controls can be coherent and the packet labels orthogonal. No continuous state is cloned. The inverse for the second device reads X=αY+(1−α)Z and ξ=Z−Y. In momentum space the total transverse kick is accessible in the logical X register. For conjugate momenta k,l, the second encoding gives αk−l and (1−α)k+l, preserving their sum k. The first gives k−l and l. The second kinetic energy is |k|²/[2(pᵢ+qᵢ)]+|l|²(pᵢ+qᵢ)/(2pᵢqᵢ). Momentum-dependent α also shears the longitudinal conjugates. The map conserves longitudinal momentum exactly. These are asymptotic encoders. They do not account for energy needed to implement all translations locally.

In the ideal co-located limit with no extra source the missing factor is precisely supplied by q=p. More generally for multiplicative co-moving additions s,b to the two banks, (1+s)(1+b)=2. With s≤.5 at least b=1/3 is needed in this restricted class. It is attained at s=.5. The example below pays b≈1 and uses s=0. Its total incident meter energy is the same as in the parked experiment. This differs from the earlier assumption that all unobserved matter belonged on the source side.

## Uniform comparison of the decoded states

**Analytical bound.** Compare each phase to the ideal full-coupling active packet phase alone with the same actual incident spectrum. Use the matching reference log(r/L). For a regular polygon and complex coordinate z the mean log relative to its radius is log|1−(z/L)ᴺ|/N up to rotation. Define C(x)=−log(1−x), Aₙ(x)=C(xⁿ)/n, ρ=(4+w)/L. On the stated domain all parked distances exceed d. The uniform parked error is bounded by

    ε₁ = λ(1+h)[ Aₙ(ρ) + h C(ρ) + (1+h) C((w+j)/(L−4−w)) ].

The three terms cover polygon modes, unequal weights and displaced centers. For the paired route the disk log has gradient Lipschitz constant 1/d², including across the disk boundary. First derivatives cancel by the energy centroid. The weighted Taylor remainder is at most α(1−α)j²/(2d²)≤j²/(8d²). The residual mismatch between the effective active weight (pᵢ+qᵢ)/2 and pᵢ is at most hp/N. All source to active distances are between 1−2w and 6+2w. Thus

    ε½ = λ(1+h)[ h log(L/(1−2w)) + (1+h) j²/(8d²) ].

A diagonal phase difference bounded by ε changes a unit vector by at most ε. Purification and partial trace therefore bound the single-use trace distance of **all decoded outputs together**, with arbitrary references, by ε₁+ε½. Both directions of coherent readout are covered. This is conditional on the input subspace including the specified positions. It says nothing about observing the bank during the crossing. It also does not bound expectation differences of unbounded momentum operators.

**Certified and numerical.** At L=16, N=8, h=.001 and j=.0005, ε₁≤.000754, ε½≤.004218 and the sum is below .004972. The broader j=.002 fails the .005 certificate at .005445. In [the table](copy.csv) 77 of 135 pass. The independent endpoint test evaluates 12,960 phase comparisons including signs and zero. At centered zero-width N=8 the phase difference of differences is 1.047934 for full, .523967 for half with the same parked routing and 1.047934 for half after routing. This mixed phase is symmetric under swapping which side is measured. The parent angular attack is also rerun. Fixed centered values at one angle are numerical controls.

**Repeated calls.** A per-use .005 guarantee cannot establish agreement over thousands of calls. In a [separate enlarged trial](long.md), a=10¹⁸, L/a in physical units is 10⁶, j=10⁻⁶ and h=10⁻⁹. The sum bound over 20,000 calls is .00047954, below .00048. Insert one channel at a time and contract trace distance under each later operation. This holds for adaptive tests whose inputs always stay in the coded subspace and which have no access to the intervening apparatus. The cost is a physical bank radius 10²⁴ in Planck units and a minimum longitudinal rms extent 6.47×10¹¹. No claim about an implementable experiment follows.

**Timing and power.** The kinetic column bounds both banks' initial transverse kinetic fraction using the [parent radial envelopes](../LAW-0226/apparatus.md), rms gradients √(20/3)/(wa) and √(20/3)/(ja), and minimum longitudinal momentum p(1−h)/N. The center-shift column gives a light travel screen in units T. At L=16 a move from a parked site to the active radius requires about 14a, over 3×10⁸ nominal windows. A late choice cannot effect this from the remote ring. The two hypotheses can have distinct prepositioned apparatus if only logical endpoints are audited. Even a trusted switch between the active radii must respect propagation time. Net work, clock time and peak stress are distinct resources.

**Boundary sensitivity.** Changing the log reference by a factor two changes the relative phase between hypotheses by 4G(1−.5) log(2) Eactual Ptotal. Sharp totals give a global phase. Coherent spreads allow local delays and an entangling remainder after removing the constant and single-register terms, bounded by χh². The stated all-output estimate fixes one reference before comparison. A calibrated longitudinal timing reference can constrain otherwise free delays. Fixed-energy path differences cancel this term.
