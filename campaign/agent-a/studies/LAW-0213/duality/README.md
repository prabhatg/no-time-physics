# Attainment, uniqueness and strict feasibility in the continuum

[Plan](plan.md) · [Lean](Strong.lean) · [Arb and Z3](interior.py) · [Enclosures](interior.log) · [Replay](replay.sh)

**P.** The two-budget continuum filter problem has equal primal infimum and dual supremum, both attained, under the crossing hypotheses below. The minimizing selector is unique up to null sets. [FilterLP.solve](Strong.lean) combines continuous multiplier calibration, dominated convergence, the intermediate value theorem and integral duality. No discretization of the space of filters enters the argument.

**C with analytical application.** For the fixed [LAW-0212 table](../../LAW-0212/dual/README.md), including five extra groups, the minimum first shear moment obeys **1.477983883279 < min ρ < 1.477983883282** in tower units. There is a strictly feasible selector for every budget pair in a closed rectangle of half-width 10⁻¹² about both targets. A uniform positive lower slack on the entire half-line is impossible.

**Scope.** Interpreting ρ as count intensity and .0652038379215 ρ^(1/4) as causal momentum requires both independent rate hypotheses. Neither is used by the optimizer. This result fixes the minimum of the **linear objective**. It cannot by itself fix the minimum ratio to a gravitational crossing that depends on the selector. Time, momentum, volume and the Planck conversion are background inputs. A fundamental metric with the same records remains possible.

## The primal and dual

Sum over the 15 matter rows with measure dμ=T(t)dt on their disjoint half-lines t>a. Let r=J/(tT), c=t, b=B−P, Z=4π·137.036 with B=8 log(2)/3 and P=1/3. The photon adds the constant P/2 to both objectives. The Lean parameter B denotes b in this paragraph. Feasible filters obey

    0≤f≤1 almost everywhere,   ∫f=b,   ∫fr=Z,   ρ=P/2+∫fc.

The three products are integrable. Infinite-cost candidates cannot lower this finite minimum. For real multipliers u,v set L=u+vr−c. The dual ranges over every u,v with integrable positive part L₊. Pairs with infinite penalty cannot improve a finite maximum. Define F=1 where L>0 and zero elsewhere. Then

    D(u,v)=P/2+ub+vZ−∫L₊,    ρ−D(u,v)=∫(L₊−fL)≥0.

The proof does not integrate L on its own. [FilterLP.product, costGain, domin and weak](Strong.lean) check integrability, linearity, the almost-everywhere inequality and weak duality. If F is feasible, FL=L₊ establishes dual admissibility and equality. FilterLP.attain and strong prove both extremum statements and sInf=sSup over the two sets. At any other optimum the nonnegative integrand has zero integral, so it vanishes almost everywhere. In the absence of ties, FilterLP.unique gives f=F almost everywhere.

## From a bracket to a feasible selector

In FilterLP.solve let v range over a compact positive bracket. For each fixed v, suppose the selector's mass is strictly increasing in u and continuously brackets b. Assume also continuity of mass in v at fixed u. FilterLP.calibrate constructs u(v) by the intermediate value theorem. It traps each nearby solution between arbitrary upper and lower tests around u(v), proving continuity without differentiating a moving boundary.

Assume the calibrated selectors are in the domain, that tie sets have zero measure, and that their charge integrands admit a common integrable envelope. At any fixed v, away from its tie set, the selector is eventually constant as v changes infinitesimally. FilterLP.selectorContinuous proves continuity of the integrated test by dominated convergence. Apply it to r. With opposite charge residuals at the two calibrated endpoints, FilterLP.bracket and continuum give an exactly feasible selector and the duality and uniqueness statements. FilterLP.solve assembles the steps from the uncalibrated mass hypotheses.

**Analytical specialization.** At a row with β²=1−a/t the inherited densities are J=c₀β+dβ³ and T=jβ³+hβ⁵. For this table r decreases continuously from infinity to zero, as in [the parent derivation](../../LAW-0212/dual/README.md). Consequently L is strictly decreasing in t for v>0, with one root per row and null ties. Increasing u moves every root strictly outwards. The mass tends to zero at u→−∞ and diverges at u→∞ since T approaches a positive constant. For compact multiplier ranges, t dominates u+vr uniformly at large t. On bounded support T and J/t are integrable because each a>0. These facts give continuity of the mass by dominated convergence and the calibrated charge envelope. The finite row assignment and primitive formulas are outside Lean.

[Arb evaluation](interior.log) uses u=−wg, v=w and the [inherited root code](solve.py). Each Newton proposal is checked by bracketing. At fixed w, g adjusts the mass. As w grows, the selector at the same g expands, so the mass-preserving g increases. For the final w bracket the lower endpoint's charge residual is strictly negative and the upper endpoint's strictly positive. The dual evaluated at a single pair gives the lower bound. Combining the upper w and lower g yields a row-by-row upper support envelope, hence a primal upper bound. The initial broader w bracket did not meet the requested upper rounding. Six further bisections give the stated interval. Both outputs are saved. The numerical specialization reuses the parent generator files identified by [hash](freeze.sha256).

## Which Slater condition is available?

**P.** FilterLP.noUniformLower excludes a uniform δ>0 with f≥δ almost everywhere on an infinite measure space for any integrable f. Thus the ordinary norm-interior Slater point for the box in unweighted L∞ is impossible here. The proof above needs no such qualification. The meaningful substitutes are pointwise strict box feasibility almost everywhere and an interior point of the two-dimensional attainable budget set.

**C.** At w=4 and 10 adjust g separately to give mass b+10⁻⁶. The corresponding charge deviations from Z are −.0075880475 and +.0047455369. Call these two binary selectors f,g, with moments (u,x) and (v,y). Add a strictly positive tail k(t)=exp(−t) with amplitude ε=10⁻¹⁴. Its mass and first moment are each bounded by Σ(j+|h|) since ∫exp(−t)dt=∫t exp(−t)dt=1 on the positive half-line. Its charge is bounded by Σ(|c₀|+|d|)(1+|log a|), by splitting at t=1. The bounds are below 27 and 3299 respectively.

For any target in the stated rectangle, subtract the exact tail contribution and call the remaining budgets m,s. Form

    p=(my−vs)/(uy−vx),   q=(us−mx)/(uy−vx),   H=p f + q g + ε k.

Arb encloses the unknown tail integrals by the stated caps. The determinant exceeds .01868. Both coefficients are positive and 1−p−q−ε exceeds 4.46×10⁻⁷ throughout. FilterLP.cramer, mixInt, mixMul and strict prove the affine solve, integral identities and strict feasibility given those inequalities. Since exp(−t)>0 everywhere, H is strictly inside each pointwise cap. The lower slack decays at infinity. Z3 excludes the box failure and checks that duplicating a single ray cannot span a budget neighborhood at fixed tail. The failed uniform qualification and successful finite-dimensional one describe different topologies.

Run bash replay.sh in this directory under the parent Lean 4.19.0, matching Mathlib and Python environment. The proof file uses Mathlib. No unproved declarations or extra axioms were introduced.
