# Adding charged antiparticles to a tagged scalar model

**Certified finite Hamiltonians.** B's review of #428 prompted this test after the fixed-charge design. At h=1 the backward process increases the kinetic discrepancy. At h=1/2 the crossing moves the raw ratio closer to one. Neither coupling passes 1%. Raising the X cap still changes the ratio by more than .08 at both couplings. A convergence claim is unwarranted.

| h | X cap | Without crossing | With crossing | Crossed vacuum | Crossed rest edge |
|---:|---:|---:|---:|---:|---:|
|1|3|1.03776–1.03902|1.25152–1.25433|−1.40444 to −1.40438|1.62527–1.62544|
|1|5|1.12822–1.12920|3.01971–3.02433|−1.51447 to −1.51441|.81620–.81638|
|1/2|3|.79496–.79864|.82067–.82727|−.40161 to −.40155|1.91486–1.91504|
|1/2|5|.79930–.80306|.90855–.91301|−.40797 to −.40791|1.86008–1.86025|

This comparison uses **L=W=8**, where a direct Fock-space check fits. The raw kinetic diagnostic is sensitive to box size. The earlier localized 1.40 score was obtained at much larger L. Its response to charged-pair creation is unresolved. The cap-5 odd pair at each momentum here already has 1,837,488 states and 21,176,832 photon-raising edges. The [fixed-charge result](../README.md) does reach L=64 with all photon numbers.

[Protocol](plan.md) · [Bare inputs](parameters.csv) · [Levels](levels.csv) · [Arb score](score.py) · [Score table](scores.log) · [Integer checker](check.cpp)

## Hamiltonian and conserved quantities

Use two tagged complex boson species A,B with opposite charges. Conserve the net particle minus antiparticle count of each separately. This protects the target pair from disappearing into untagged photons. Each has internal labels g,e. Use the same rounded w and b as in the [parent study](../README.md). The two bare shifts are the paired LAW-0196 calibrations for each cap. Hold both fixed on turning on crossing. The vacuum and one-charge energies must be measured again. The bare shifts are not adjusted to maintain measured masses. Large changes in vacuum dressing and a shared single virtual-pair budget in the interacting branch limit the interpretation.

For each species define the equal-slice field

    Φ_s(x) = L^(−1/2) Σ_p b(p) [a_s(p) exp(ipx) + c_s†(p) exp(−ipx)] ,

with particles a and antiparticles c. The real oscillator field φ has both terms with unit legs. Use the normal-ordered interaction

    −h Σ_species,x φ(x) [Φ_e†(x) Φ_g(x) + Φ_g†(x) Φ_e(x)] .

This vertex is local in the leg-weighted fields. It has the original scatterings and their conjugates, plus creation of a particle and antiparticle of opposite internal label, and annihilation of that pair. Each can emit or absorb an oscillator. Momentum is conserved modulo eight. For example emission in pair creation has q=−p−r, strength −h b(p)b(r)/√8 times all three bosonic factors. The interaction preserves X modulo two, where X counts oscillators plus every excited tag including antiparticles. Use X≤3 or 5 and allow at most one additional particle-antiparticle pair in any one reservoir, or none in the control.

Take the lowest energies in the following sectors. V is the zero-tag, even-X, zero-momentum vacuum reference. We make no assertion about absolute vacuum ordering outside that sector. A single line carries one net tag and has either parity. The two-line state carries one of each and has odd parity. Subtract V once from each independent energy. Minimize the even plus odd single cost over every cyclic split to get T. Let E be the vacuum-subtracted pair energy and B=T−E. Compare B₂ against √(T₀²+4)−√(E₀²+4). The measured threshold and binding both move under crossing. This diagnostic keeps the independent reservoirs, the prescribed Hamiltonian clock and the fixed ring pitch. The same records remain consistent with a fundamental metric.

## Verification

[Proposal](solve.cpp) enumerates occupations, inserts emission edges and their transposes and iterates a floating positive vector. It stops when component ratios are sufficiently close or at the iteration budget. No floating eigenvalue is accepted as evidence. The independent checker decodes every offered occupation, verifies uniqueness and sector membership and counts the full basis using a separate generating function. It reconstructs the matrix by removing photons, including reverse scattering and both reversed pair transitions. For each integer multiplicity product r the checker brackets 10¹⁴ times the magnitude of the edge by neighboring integers, validated by squaring. Each witness component becomes a positive integer ≤10²⁰. All products fit signed 128-bit integers. For example each vertex has at most five photon occurrences, four charged tags, 32 possible reverse pair insertions per occurrence, and multiplicity product below 64. With edge magnitudes below three and diagonal below 50 the largest accumulated magnitude is below 10³⁷. Positive row bounds enclose the ground energy by diagonal dominance and the variational principle. [Levels](levels.csv) contain X cap, reciprocal coupling, virtual-pair allowance, primary tag count, parity, momentum, dimension and energy endpoints in 10⁻¹⁰ ticks. The score table uses 10⁻⁵ ticks.

## Why removing both caps needs another interaction

**Proved algebra and certified inequalities.** In the unconstrained vacuum sector put n zero-momentum oscillators, n A particles of label g and n A antiparticles of label e. This has X=2n. Superpose this normalized number state and its n+1 neighbor with equal positive amplitudes. The diagonal mean is (3+d_g+d_e)(n+1/2), the sole connecting term contributes −h(n+1)^(3/2)/√8. For n+1=8t² with integer t≥1, d_g,d_e<1 and h≥1/2, the expectation is bounded above by 40t²−4t³. [Lean](../Tail.lean) proves this upper polynomial goes below every prescribed negative integer and [Z3](../guards.py) checks the square-root bound. The finite-occupation variational sequence precludes a lower-bounded unrestricted vacuum for this cubic completion. This result leaves stabilized theories and fermionic charges open.
