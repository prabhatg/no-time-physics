# Does changing the regulator unite gravity and causal counts?

**No, throughout the specified five-group family.** At fixed LAW-0210 benchmark masses, charges, soft electric normalization and induced gravitational normalization, arbitrary common filters within each matter row imply

    paired gravitational crossing < .118 M_P
    converted causal momentum > .13195553 M_P.

The latter exceeds the former by **at least 11.82%**. The old 18.69% difference is one instance. No fixed upper support, charge radius, first-moment observation or spinless stability assumption is needed. This is an analytical exclusion with certified ingredients, found in a [follow-up](dual.md) after testing finite bandwidth. The masses include a fitted new group mass near 53.94 GeV. The conversion and the hypothesis that the event intensity is the stress moment are external assumptions. Changing them, the masses, the matter content or the link between charge and stress could invalidate this prediction.

[Initial plan](plan.md) · [Lean](Density.lean) · [Z3 and exact algebra](checks.py) · [Primary results](rates.log) · [Unknown slope](uniform.log) · [Last dual](dual.log) · [Crossing](cross.log) · [Replay](replay.sh)

## Positive spectral budget

Use the rows of [LAW-0210](../../LAW-0210/action.md), including the 62 neutralizations at threshold 8. Write the unfiltered matter densities in one row as J=cβ+dβ³ and T=jβ³+hβ⁵, β²=1−a/t above squared threshold a. Every row has its own measurable 0≤f≤1 acting on both. In expressions below, integrals over matter include the sum over rows. The photon separately supplies constant P=1/3 on 0≤t≤1 to shear. In the same tower units B=8 log(2)/3, M_P²=B/(2π), Z=4π×137.036,

    ∫fT=B−P,    ∫fJ/t=Z,    ρ=P/2+∫tfT,
    p_c/M_P=.0652038379215 ρ^(1/4)/M_P.

Here p_c denotes the dimensional causal momentum. Let S be the total shear measure including photon and X_g(Q)=∫t dS/(t+Q)/B. For Q=p² the paired test X_g(4Q)−4X_g(Q)+3 integrates the strictly increasing positive kernel K_Q=12Q²/[(t+Q)(t+4Q)] against dS/B. Its crossing value is .05 as in LAW-0210. Zero input gives zero paired change. X_g itself decreases from unity.

### Exclusion without finite-wave data

**Rate.** Set g=16.052. At any w>0 positivity and the unit cap give

    ρ ≥ P/2+w[Z−g(B−P)]−∫[w(J/t−gT)−tT]₊.

[Arb](dual.py) gives ρ>1.45159812 at w=8. The ratio r=J/(tT)=(c+dβ²)/[(t−a)(j+hβ²)] decreases strictly. For scalars r is a positive multiple of 1/(t−a), and for light groups d≤0, h=0. For heavy Dirac rows the derivative sign follows from y(1−y)<(3−y)(5−2y), y=β². Integrate up to the root of r=g+t/w. The scripts bracket roots by opposite signs and use the inherited inverse moment primitive plus integrations by parts. In particular ∫ₐᵘ tβⁿ dt=u²β(u)ⁿ/2−na∫ₐᵘ β^(n−2)dt/4. A separate check against LAW-0210's recurrence recovers ρ=1.57239508311 in the actual old sharp example. Its value is hidden from the inference formulas.

**Paired wave.** The nonnegative integrated slack

    Δ=g(B−P)−Z+∫[J/t−gT]₊ = .007403743438…

is also the integral of [J/t−gT]₊−f(J/t−gT). On light rows the subinterval from 10⁻¹⁵ to (c+d)/[j(g+3/w)] obeys r≥g+3/w. Since K_Q≤3, lost kernel response (1−f)K_Q T there costs at most w times the slack integrand. Bound T below on that interval by j(1−a/10⁻¹⁵)². Add photon, discard all other positive terms and subtract wΔ once. The primitive for K_Q is 4Q log[(t+Q)/(t+4Q)]. At p=.118 M_P and w=.25 the normalized result exceeds .05079862 [certified](cross.py). At .116 this sufficient bound falls short. Thus the actual crossing is below .118 for every compatible filter. This test uses exact B,Z and the stipulated table. It does not assume arbitrary measured values of B,Z are attainable. A lower bound exceeding .13195553 on the causal momentum excludes any common value within 1% of each. Even an infinite ρ would fail to give the required finite momentum.

## What finite measurements can decide

**A single rejection test independent of the charge table.** Concavity of t/(t+Q) gives ρ≥BQX_g/(1−X_g). The new post-score test at Q=2 using X_g=.19418228 within 1% gives ρ≥.8798059 and causal momentum ≥.1164294 M_P, incompatible with the *measured benchmark* paired crossing .11342335 M_P under simultaneous 1% bands. This version assumes that crossing separately. As a primary test, X_g at .25,1,4 within 1% gives ≥.1279608 M_P using photon subtraction below. Q=1 alone was insufficient. Smaller bands in [finite.log](finite.log) were inconclusive. The momenta required here are external, often trans-Planckian. These are model tests with synthetic readings.

**Two-sided inference with an extra physical assumption.** For the projected branch let s=M₀=∫fJ, M₁=∫tfJ. Assume π²M₁≤s², the prior spinless stability requirement. For every row T≤κJ with κ=9/8 [checked](checks.log). The weakest visible squared charge is 1/9. Subtract photon and form the two positive measures G=fT dt and H=κfJ dt−G. If D=QD_P denotes the dimensionless projected exchange reading, we know their masses and resolvent integrals

    G₀=B−P,    G_Q=B(1−X_g)/Q−P log[(1+Q)/Q],
    H₀=κs−G₀,  H_Q=κZs/(sD+QZ)−G_Q.

A lower bound L on each first moment gives

    P/2+L(G) ≤ ρ ≤ P/2+κs²/π²−L(H).

This is where the upper bound enters. It can fail for a neutral sector, for different current vertices or a different kinetic theory. For instance, moving a positive amount δ of uncharged stress from t to u at fixed total leaves the entire electric curve unchanged. The change of X_g is at most δ/B uniformly, while the added intensity δ(u−t) has no upper bound. This rival permits an independent positive neutral measure. The [old exact twelve-reading witness](../../LAW-0210/gravity/README.md) remains in force in its original class.

**Rational certificate.** For 2m−1 distinct positive Q_i let P₀(t)=∏(t+Q_i). For any monic degree-m polynomial p, the rational function t−p²/P₀ lies below t. It equals a constant ∑Q_i−2p_{m−1} plus simple poles with residues −p(−Q_i)²/P₀′(−Q_i). Integrate this expression using the readings. For the central readings choose p orthogonal to all lower powers with weight dG/P₀ or dH/P₀. The moments through degree 2m−1 follow from partial fractions of t^j/P₀. [Lean](Density.lean) proves the integrated lower bound and the square minimization step. For perturbed readings keep the central polynomial fixed. This remains valid even if that polynomial ceases to be optimal. More data can worsen the conditioning of a specific certificate, as the logs show. The three-reading bound is still available on any larger matching panel.

**Primary [scores](rates.log).** With independent relative boxes ±10⁻⁸ on s, X_g and D for Q=2^i, i=−4 through 4, the causal momentum is in [.13456494,.13720265] M_P. The harmonic mean is within 1% of every allowed value. At ±10⁻⁶ this particular certificate fails. In the logs box 0 means exact arithmetic inputs with propagated enclosures, box n>0 denotes ±10⁻ⁿ. An interval spanning zero has its physical lower momentum clipped to zero. All percentages are synthetic error budgets.

### Eliminating the source calibration after scoring

[Extension](extension.md) · [Independent cap](budget.py) · [Three readings](uniform.py)

At fixed mass table and without a support ceiling,

    s ≤ k(B−P)−wZ+∫[J(1+w/t)−kT]₊.

Only stress gives s<111 at k=40, w=0. With w=128, k=16.052w+32 this improves to s<41.02. Divide the integrand by β and use y=β². The remaining polynomial is quadratic with nonnegative intercept, strictly negative value at one and an initial positive interval. Use its positive crossing and integrate each density exactly. For the narrow common mass bracket the transformed integrand uses dt=a dy/(1−y)². The current coefficient a+w(1−y) is enlarged using the upper threshold and −ka uses the lower threshold. This avoids spurious high-precision cancellation.

For the post-score upper bound use p=t² at Q=64,256,1024. The rational certificate becomes c+∑a_i/(t+Q_i). Its integral over G enters the upper bound positively. The remaining terms are κ[s²/π²−cs−∑a_i Zs/(sD_i+Q_i Z)]. Take D_i at the upper error endpoint for positive a_i and lower for negative a_i. Substitute s=Ux/(1+x) for U the cap. Clear the three denominators and (1+x)². For x≥0 the ratio of the resulting polynomials is at most the largest coefficient ratio, since each denominator coefficient is strictly positive. [Arb](uniform.log) checks this including the limiting endpoints. Use the optimized lower polynomial for G alone.

For ±10⁻⁴ relative errors on the six gravity and exchange readings, the resulting interval is 1.572084≤ρ≤1.627714 and .13461235≤p_c/M_P≤.13578773. Estimate .13519749 M_P, within .44% of all compatible values. Neither s nor the support ceiling is supplied. At ±1% the sufficient bound fails. The fixed masses and exact soft calibration remain essential to this improvement. The exploratory eleven-probe determinant became inconclusive in [trial.log](trial.log). Failed coarse bounds and tests of alternate bands are retained. A first exploratory dual at k=13 had no finite heavy Dirac crossing because k≤40/3. The reported sweep starts at 14.

## Scope and replay

Run bash replay.sh in this directory with the parent environment, Mathlib and unchanged copies of the seven LAW-0210 generator files in the parent. [Freeze](freeze.sha256) records the original paths and the driver maps their hashes to the archive copies. The new estimator and dual checks share generator inputs. StressRate.rationalLower, interval, optimum, blind, chargeSlack and dual prove substeps on real integrals and scalar inequalities. [Z3 and SymPy](checks.py) certify local implications and the partial fractions. The first Lean integral rewrite needed an explicit integrable sum. No proof gaps remain in the stated declarations. The spectral class, moment identification, change of variables and physical conversion remain analytical assumptions or reductions. No cosmology, vacuum cancellation or absolute counts have been derived. Both duration and length use a prescribed metric, calibrated momenta and volume. A fundamental metric with the same records remains possible.
