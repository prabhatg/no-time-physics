# Identical radiation stress can drive unequal chemistry

[Plan](plan.md) · [Inherited columns](columns.dat) · [Kinetics](gas.py) · [Cases](gas.log) · [Proofs](Gas.lean) · [Intervals](check.log)

In a reversible three-shell gas, even knowing the radiation stress at all times and the initial total particle count leaves the charged fraction and kinetic entropy undetermined. The sign of the difference between two spectra can change with the screening model. This tests a physical inference with a constructed collision operator. It does not establish conversion from the underlying coherent fields.

## Common budget and free assumptions

Take case 2 of the [prior opacity test](../../LAW-0256/kinetic/README.md), mI=10.7819495619 GeV, J=3.799067765×10⁻⁸ and G=1500 GeV. Keep its duration D=1026.85919865/mI and integrated energy. Replace the varying density with an isolated isotropic gas at constant ρ=G⁴J/(mI D)=187.297 GeV⁴. This deliberate change removes the unknown source history. Include the seed. In the gas, massless dispersion gives P=ρ/3 for every composition. Write E=mI/2. A starts with photons at E. B has equal counts at E/2 and 3E/2, hence the same ρ, P, total number and zero net charge. Energy variance distinguishes them immediately. No observational likelihood or empirical fit.

Assign energies Eᵢ=iE/2 at i=1,2,3 and state densities gᵢ=Eᵢ²(E/2)/π² for each of γ,e⁻,e⁺. Assume molecular chaos and isotropic mixing. Use the [same unpolarized tree kernel](https://arxiv.org/pdf/1108.1720#page=4) as the prior study, integrated in relative flux v=1−cosθ uniformly on [0,2]. For z=2M²/(EᵢEⱼv), set the kernel to zero at z≥1. Otherwise b=√(1−z) and

    K(v)=πα²/(EᵢEⱼ) [(3−b⁴) ln((1+b)²/z) − 2b(2−b²)].

In the main test set α=1/137 and M²=mₑ²+4πα Σᵢgᵢ[γᵢ+(f⁻ᵢ+f⁺ᵢ)/2]/Eᵢ with mₑ=.000511 GeV and occupations γ,f. This positive regulator mimics a thermal mass. In the ideal continuous zero-chemical-potential gas its correction is e²T²/4. Only the reaction threshold and kernel depend on M. Keeping massless streaming while regulating collisions is an approximation. No self-consistent QED dispersion, running, collective fields or screening of a propagating charge has been solved.

## Reversibility and entropy

For each ordered pair i,j allow γᵢγⱼ ↔ e⁻ᵢe⁺ⱼ, coefficient W=gᵢgⱼ〈K〉/2. The ordered sum gives the identical-photon pair factor and assigns the two possible charge placements equally. Retaining each energy exactly is a restrictive angular closure. For a channel with incoming and outgoing multiplicities A and B write ε=+1 for bosons and −1 for fermions, occupation x and u=1+εx. Define

    F=Π xᵃuᵇ,    H=Π xᵇuᵃ,    ∂t(g x)=Σ (B−A) W(F−H).
    s=Σ g [εu ln u−x ln x],   ∂t s=Σ W(F−H) ln(F/H) ≥ 0.

The entropy identity follows by differentiation at interior points, with boundary values understood by limits. Every event conserves energy and net charge. Coefficients may change with the state because both directions use the same instantaneous W. This feeds depletion, inverse collisions and occupation factors back into all subsequent rates. There is no feedback to a scalar pump in the closed box.

Pair reactions preserve bin totals. Their stoichiometric rank is 5. The elastic rival adds charge-preserving shell redistribution, e.g. e₁γ₃ ↔ e₂γ₂ with both charge signs. The chemical rival also uses e₃γ₁ ↔ e₂γ₁γ₁ and e₃γ₂ ↔ e₃γ₁γ₁. The ranks become 6 and 7. Elastic coefficients are g₂²〈K₂₂〉 and inelastic ones are that scale times α or one (fast control). These rates are stipulated sensitivity tests. The rank-seven system has only energy and charge as independent linear invariants. The equilibrium occupations 1/(exp(Eᵢ/T)−ε) obey detailed balance by energy conservation. Matching energy gives T=6.2445 GeV in this truncated basis. This is a bin diagnostic, unsuitable for temperature inference in the continuum plasma.

## Results

| One D | A charged energy / ρ | B charged energy / ρ |
|---|---:|---:|
| Pair only with screening | .09208 | .08256 |
| Pair only, vacuum kernel | .18782 | .20825 |
| Elastic addition | .09452 | .08436 |
| Chemical addition | .09452 | .08394 |
| Fast addition | .09453 | .08107 |
| No collisions | 0 | 0 |

The primary relative difference is 10.33% of A, above the 10% gate. Removing screening reverses the ordering. The [previous 49.5%](../../LAW-0256/kinetic/README.md) refers to a single probe's first collision against an undepleted monoenergetic target. Charged energy remaining after inverse reactions is a different observable. At one D the primary entropies rise from 20.50 to 27.79 and 30.82 to 38.04 GeV³. Their summed absolute net rates divided by summed gross rates remain .819 and .573. Neither is in detailed balance. Extending the fast model to 300D gives 48.96% charged energy, entropy 58.36 GeV³, total count .8679 times initial and residual <10⁻⁸. The pair-only long runs instead have 19.99% and 40.53% charged energy. A small net reaction rate can reflect the reaction network's extra conserved quantities.

## A validated finite-time check

For the A pair-only box xγ=c−2h, f⁻=f⁺=h and c=ρ/(Eg₂)≈4.377. Then

    dh/dt = g₂〈K(h)〉(c−h)(c−3h−2ch+4h²)/2.

The equilibrium charged fraction is <1/c because h<1/2 at detailed balance. On 0≤h≤.21 the positive polynomial factors decrease, while 〈K〉 increases as screening decreases by the [monotonicity argument](../../LAW-0256/kinetic/README.md). Invert the ODE and integrate reciprocal speed over 64 intervals, using endpoint hulls and 1024 monotone angular strips. Arb at 128 and 192 bits bounds the time to 9.1% by <.98964D and to 9.3% by >1.00782D with ±10⁻¹⁶ on the printed J. Thus **9.1–9.3% is certified for this scalar closure**. The other trajectories are numerical. Moving from 24 to 96 angular nodes changes the two primary fractions by <10⁻⁶. The script checks energy, charge, conserved counts where applicable, entropy increments and final production. Fifteen Lean lemmas verify algebraic conservation, sign implications assuming log monotonicity and the one-shell reduction. Five UNSAT and three SAT checks address caps, witnesses and sign tests.

This time uses a prescribed metric and rate normalization. Spatial state densities use a supplied momentum measure. A metric twin remains possible. No entropy production history for an expanding universe, QCD crossings, baryon asymmetry or relic density follows. Run bash replay.sh or bash replay.sh --skip-lean with the study dependencies.
