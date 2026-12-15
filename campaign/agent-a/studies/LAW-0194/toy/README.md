# Which part of the moving-gap discrepancy survives a change of binding law?

**Certified.** The lab contact misses even a 10% gap tolerance for **every coupling** with rest energy between zero and two, on each of the eight free face rails. Adding the second ordering to the field contact gives the exact continuum target on the infinite line. On the finite face rails only **11 of 32** such matched tests pass a 1% gap gate. An independent fixed-length continuum control shows how a finite volume can spoil the same test. A passing energy alone cannot identify pair creation.

This audits Agent B's [#423](https://github.com/prabhatg/no-time-physics/pull/423) calculation for #422. These are separable two-line controls. The actual dynamical waveguide has extra channels and requires its own dressed threshold. The contact models have no independent dynamical transverse mode or work prediction. Their pitch and time normalization are inputs. The ring counts supply relative distance along the rail once the pitch is fixed.

## Frozen contrast

[Plan](plan.md) · [Proposals](brackets.csv) · [Independent checks](check.py) · [All gates](levels.csv) · [Counts](report.log)

Use the [LAW-0193](../../LAW-0193/recoil/README.md) axial dispersion at pitch d = 2π/W,

    cosh(d w(p)) = 3(cosh(d)+2)/(2+cos(dp)) − 2.

Take W = 8,16 and L = 16,32,48,64. Round w down on the old 10⁻¹⁰ grid. At q = jW/L take a = w(P/2+q), b = w(P/2−q) modulo the zone, S = a+b, T = min S. Average one of the following kernels over the L partitions to obtain B(E,P).

| Treatment | Kernel |
| --- | --- |
| a, instantaneous | 1/(S−E) |
| b, forward | 1/[4ab(S−E)] |
| c, both | 1/[4ab(S−E)] + 1/[4ab(S+E)] = S/[2ab(S²−E²)] |

Set 1/g = B(m,0) for each prescription and each m = 1, 1.5, 1.8, 1.95. Keep g unchanged for B(E,2) = 1/g. The leg factors change between a and b. Only b versus c holds the forward kernel fixed. The moving-gap score is (T−E)/D with D = √8−√(4+m²). The separate speed is √(E²−m²)/2. Each gate allows 1% about unity. This speed compares to a unit reference, independent of the three-speed comparison in the interacting model.

| Certified finite controls | Score enclosure across 32 | Gap passes | Speed passes |
| --- | --- | --- | --- |
| a | 1.6334507–2.8950287 | 0 | 0 |
| b | 0.7504842–1.3226126 | 0 | 16 |
| c | 0.7416363–1.0320080 | 11 | 29 |

**Certified.** [propose.py](propose.py) supplies numerical brackets only. The checker uses Arb balls for the grid floors, then exact rational endpoint inequalities, reverses the parametrization to centered q and uses the combined expression for c. Each kernel increases strictly on 0<E<T, so a bracket straddling the target certifies the unique subthreshold positive solution. Integer squares enclose all scoring radicals. Read integer columns with their indicated scale, including hundredths of rest energy in the proposal E0 column.

**Certified supplemental transfer.** [Plan](matched-plan.md) · [Frozen source](prior.csv) · [Results](matched.csv). Replacing B's four rest levels by the sixteen previous **live** rest intervals, [matched.py](matched.py) brackets the root for the entire input interval by monotonicity in both energies. It retains the free lines and edge. For a,b,c respectively the 1% gap passes are **0,0,3 of 16**. Pair versus free-line speed spread max/min−1 passes **8,16,16 of 16**. This is a rest-matched alternative to the old model, with no refit at P=2. In particular 13 of the 16 c comparisons fail despite passing speed.

## Uniform exclusion without a coupling scan

**Proved in Lean** ([Gap.binding](Gap.lean)). For a finite nonempty list suppose each moving excess aᵢ is at most its rest counterpart bᵢ. Give each index a strictly decreasing function on positive denominators. Equality of the sums evaluated at aᵢ+A and bᵢ+B forbids A<B. The proof adds the strict inequalities and uses irreflexivity. Here A=T−E, B=2−m and the functions are positive weights divided by their argument.

**Certified** ([guards.py](guards.py), [check.py](check.py)). For P=2 the minimum occurs at q=0. Every centered partition obeys

    0 ≤ S(q)−T ≤ 2(w(q)−1).

The checker tests the strict inequalities away from q=0 on both unrounded and rounded lines. For the continuum w(q)=√(1+q²), Z3 verifies the threshold 2√2 and the bounds

    [w(1+q)+w(1−q)]/2 ≤ √(2+q²),
    √(2+q²)−√2 ≤ √(1+q²)−1.

The same comparison extends by integration on any fixed positive finite relative cutoff. A smaller moving gap would make the moving integrand strictly larger everywhere. For every 0<m<2 the target obeys √2 D < 2−m, equivalent after squaring positive sides to (2−m)²>0. Hence **A/D > √2** for a. This also works with common positive relative weights. Momentum-dependent leg factors, a changing integration region, unequal dressed lines and the divergent unregulated integral are outside the inference.

## Why B's infinite-line result works

**Certified algebra and interval controls.** [Z3 queries](guards.py) · [Arb integration](continuum.py) · [16 enclosures](continuum.csv). For relativistic lines put x=P/2, h=√(1+r²), t=√(h²+x²), q=rt/h. The on-shell lines are t±xr/h. Differentiation gives

    dq/dr = (h⁴+x²)/(t h³) > 0,
    ab = (h⁴+x²)/h²,
    S dq/[2ab(S²−E²)] = dr/[h(4h²+P²−E²)].

The change of variable covers the full line. Thus the c integral depends only on E²−P² and score one follows by strict monotonicity. The b integrand is the c integrand times (1+E/S)/2. At fixed E²−P²=m² below four, E/S grows strictly from P=0 to P=2, so b overshoots at the target. Its positive crossing lies lower when it exists. Z3 checks the on-shell, Jacobian, sign and fraction algebra. Differentiation and substitution here are analytic derivations, outside the Lean proof.

B's printed roots merely seed the integration brackets. The checker uses finite q cutoffs π and 10 for a1 and a2. For b and c, r=tan θ reduces the even integral to 0≤θ≤π/2 with c density cos θ/[4+(P²−E²)cos²θ]. Common constants cancel. Arb checks both endpoints including analytic branch guards. With B's four masses the a scores span 2.15293–2.85210 across the two cutoffs, b spans 1.03330–1.29023 and each c enclosure contains one.

## Does removing the lattice at fixed length fix c?

**Certified supplemental diagnostic.** [Plan](volume-plan.md) · [Periodic control](volume.py) · [All pairs](volume.csv). Keep Δ=W/L, extend q=jΔ to every integer j, and use exact relativistic lines. The same physical length 2π/Δ can recur, so the 32 rows are matched comparisons, not independent trials. At q≥2, ab≥q²−1 and S≥2q. For E²≤8 the c term is at most

    q/[(q²−1)(4q²−8)] ≤ 2/(3q³).

[Z3](guards.log) checks both reductions. The omitted two-sided sum past K=4096 is in [0, 2/(3Δ³K²)] by integral comparison. A numerical center only proposes brackets. Acceptance requires strict separation of the full Arb sums with these tails.

The periodic gate passes **21/32**. Ten failures remain in common and eleven face failures disappear. One face pass becomes a failure at W=8, L=16, m=1.8. At W=L=16 and m=1.95 the face score is enclosed by [0.7416363,0.7416364] and the periodic score by [0.74168,0.74169]. Even the exact relativistic lines miss here. The infinite-line change of variables does not preserve discrete momentum weights.

## A rival with a fixed charged-particle count

**Proved row identity, certified square completion.** In the finite c model set Dⱼ=Sⱼ², uⱼ²=Sⱼ/(2Lab), vⱼ=uⱼ/(Dⱼ−E²). Then g uᵀv=1. [Gap.rival](Gap.lean) reduces each eigenvector row of C=diag(D)−g uuᵀ at eigenvalue E². For any real vector y and z=uᵀy the [SMT checks](guards.py) verify the expansion and cancellation giving

    yᵀ(C−E²I)y = Σⱼ (Dⱼ−E²)(yⱼ−gzvⱼ)² ≥ 0.

The positive matrix square root H=√C therefore realizes the lowest energy E with an instantaneous pair-space Hamiltonian. This price is a nonlocal momentum-dependent interaction, outside the scalar lab-contact exclusion. The construction matches the pole without introducing explicit antiparticle channels. It supplies no equality of vertices or sector probabilities.

**Proved bookkeeping.** [Gap.excitation](Gap.lean) gives the count change under a ground-to-excited transition with photon creation. X rises by two and total matter count is preserved. Literal charged pair creation would increase matter count by two. The second ordering in a bubble and the X=1 to X=3 transition in a dipole truncation are distinct tests. A sector-resolved matter count or a response to an independently calibrated current would constrain this ambiguity.

## Replay

Run `bash replay.sh` with Lean 4.19.0, Python 3.10+, NumPy, SciPy, python-flint and z3-solver. Replay validates plan hashes, Lean and all 15 negated Z3 queries, regenerates all numbers, rejects a corrupted bracket and compares every gate. The extracted parent rows are verified against the full source when present. The standalone check takes those hashed intervals as input.
