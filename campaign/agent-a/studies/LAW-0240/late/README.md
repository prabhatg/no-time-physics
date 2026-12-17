# Ledger L01–L13 · LAW-0172 through LAW-0238

[Rows](rows.csv) · [Lean](Ledger.lean) · [Axioms](Ledger.log)

The six groups here summarize selected constraints from each program. A range gives context. The LAW named in the claim supplies the specific model. The Lean statements prove the indicated reductions from the hypotheses in their signatures. This review used the original derivations and Lean files. In particular L05 and L07 directly incorporate portions of the original proofs, and L08 follows the original pointwise construction. “New proof” means a campaign derivation in a known framework, including these replays. “New” means a campaign-specific test or bound, with no claim of priority. “Rediscovery” means a standard argument. Each row compares the [switched tree](../../LAW-0239/switch.md) separately. A different action can violate a premise without explaining the corresponding observed physics.

## 0172–0178 · Gravity and a gauge circuit

**L01.** The [heat calculation](../../LAW-0173/induction.md) sets one response mode per component per element. For a smooth common filter 0≤f≤1 with ∫u f du=16π², the moment j=∫f du obeys j²≤32π² by comparison with an interval of height one. In the free local action the target is b=M_ind²ℓ²=1. Even discarding negative contributions and allowing three sterile Weyl fields gives 96π²b≤52j. Lean shows b<1 with only 3.14<π<3.15. The ordinary minimal massless SM heat response with its vector contact instead gives (4+45−4×12)/(24π), between .0132 and .0133. This is a conditional shortfall in the inverse Newton coefficient. Different regulators, nonminimal fields or a bare Einstein term change the test. Prior work includes [Sakharov induction reviewed by Visser](https://arxiv.org/abs/gr-qc/0204062) and the distinct thermodynamic argument of [Jacobson](https://arxiv.org/abs/gr-qc/9504004).

**L02.** For [the point circuit](../../LAW-0177/README.md), let v be the remote-source variance divided by its fixed lower-bound coefficient and e the expected electric Casimir divided by its fixed upper-bound coefficient. Joint thinning gives p²≤vh¹² and e h⁸≤p³. Lean proves e≤v√v h¹⁰. Thus v→0 forces e=o(h¹⁰) even without explicitly solving for p along a sequence. A new integrated coupling or extended receiver need not obey the same inequalities. [Bombelli et al.](https://doi.org/10.1103/PhysRevLett.59.521) and [Benincasa–Dowker](https://arxiv.org/abs/1001.2725) supply precedents for the order and layer geometry. The circuit and its variance are extra assumptions.

## 0179–0198 · A common front and a moving gap

**L03.** At quadratic order a scalar kinetic block invariant under independent axis flips has zero mixed terms. Exchange gives equal diagonals. Lean applies this to arbitrary axis sets with a positive pivot. The [original representation calculation](../../LAW-0184/README.md) is needed to reduce particular matter and gauge modes to such blocks. Internal multiplets can transform together with axes. Positive real-time evolution and a continuum limit need separate arguments. See [de Soto and Roiesnel](https://arxiv.org/abs/0705.3523) on lattice artifacts.

**L04.** The [energy-dependent binding scores](../../LAW-0198/README.md) at P=2 with matched transverse normalization range from 1.0322 to 1.0463 over five boxes. Even allowing .0001 downward rounding, each moving gap exceeds 1.032 times its positive reference. Lean checks that last implication only. These are imported finite numerical bounds, with supplied kinetic data, on a wire with ambient field. They do not exclude another interaction or extrapolate to infinite volume. The [Salpeter–Bethe equation](https://doi.org/10.1103/PhysRev.84.1232) is prior work on relativistic bound states.

## 0199–0215 · Fully induced direct photon

**L05.** For the [point source](../../LAW-0210/stability.md) a probability measure on finite positive thresholds gives x(n)=∫t/(n+t) dw→0 by dominated convergence. The relativistic Gaussian trial with instantaneous exchange yields e(n)≤k(n)[a−b/x(n)], k(n)=√n and b>0. Lean joins the spectral limit and divergence below in one statement for any diverging k(n) and eventual energy bound. The trial bound itself is analytical. [Original formalization](../../LAW-0210/Ultraviolet.lean). A filtered source or bare Maxwell term changes the high-momentum behavior. Full QED stability lies outside this model. [Herbst](https://doi.org/10.1007/BF01609852) treats the related relativistic Coulomb problem.

## 0216–0223 · What can be read from a port or an order?

**L06.** The [two scalar blocks](../../LAW-0221/swap.md) have squared masses 1/4 and 1. Assign four copies with coupling 1/2 to one block and one copy with coupling 1 to the other. Exchanging the assignments preserves the reciprocal probe equation for every pair of response coefficients. The weak magnetic determinant weights Σ1/t² are 65 and 20. Lean proves that algebra. Calculating the determinant requires the scalar vacuum, subtraction and charge assumptions. Independent absorption and decay can break this ambiguity under the [original moment relation](../../LAW-0221/README.md), which is outside the Lean claim. See [Dunne](https://arxiv.org/abs/hep-th/0406216) on effective Lagrangians.

**L07.** In [the continuum diamond limit](../../LAW-0222/diamond.md), y=tanh²(T/2), with T in curvature units. The normalized inverse of the squared-link-mean to total-mean ratio is F(y)/y² where F(y)=−log(1−y)−y. By integration the difference at 0<y<z<1 is at least (z−y)/3. This [replayed result](../../LAW-0222/Cone.lean) identifies dimensionless age at the model continuum means. The finite-density inference uses another formula. Even perfect means preserve T and H²/√ρ under H→H/λ and ρ→ρ/λ⁴ for positive λ. A fixed metric plus the same sprinkling remains possible. L02 cites the order and layer precedents.

## 0224–0229 · A dimensionless ambiguity

**L08–L09.** In the [null Einstein–Maxwell patch](../../LAW-0224/theory.md) take K=8πGm²/q², f the visible squared transverse derivative and S the metric source. Exactly those K>0 with Kf≤S admit arbitrary nonnegative missing stress S/K−f. The profile can be realized in the patch by integrating its square root for regular data. Setting f=S/K initially, halving K and adding another copy of f changes the total incident stress while leaving all visible test responses and the sampled order unchanged. K is dimensionless. An independent absolute total flux or verified exclusion of that hidden pump changes this inference.

If only curvature and V=Var(B)>0 are retained, set J=Var(∫₀ᶻ√S)>0 for uniform z. Integrating K|B(v)−B(u)|²≤(∫ᵤᵛ√S)² over endpoint pairs gives KV≤J. For every such K choose r=KV/J, and split S/K into r and 1−r fractions. A fixed visible polarization with amplitude √(r/K)∫₀ᶻ√S has precisely the observed variance. Lean checks the pointwise feasible set and proportional split. Integration, propagation and physical preparation are separate assumptions. See [Edgar and Ludwig](https://arxiv.org/abs/gr-qc/9612059) for the conformally flat pure-radiation setting.

## 0230–0238 · How close can the switch come to the critical value?

**L10–L11.** Use the [regular cold balance](../../LAW-0238/shared.md) at positive hub-to-leaf time and space derivatives a,b. Define X=A+B(b−1), J=1+2A(b−1)+B(b−1)². If J=2(b−a)X, X>0 and B<0, then C=1−2A+B=Bb²−2aX<0. For the switched coefficients A=h, B=−h at constant h>0, a stronger result holds. Give a whole family of cold centers the same lower regularity margin b≥b₀>0. Then

    3h−1 = hb²+2aX > h b₀².

A homogeneous event with the same h needs positive vector inertia. At y>0, the leaf-to-hub scale ratio in that event, this reads

    (3h−1)y²+h < 4hy.

Consequently **1/4<y<4/b₀²**, uniformly even if h varies from model to model. For b₀=.99 this bounds y below 4.082. Tuning h down to 1/3 to lift the cap forces b toward zero in the cold solution. Lean verifies both bounds without assigning a numerical coupling. The result concerns two regimes at the *same* coefficient. A spatial ramp introduces a scalar force and link divergence. The ideal radiation plateau at h=0 evades this particular comparison but faces L13.

**L12.** In the [surface symbol](../../LAW-0238/surface.md), write 4W=(1−3f)Δ−P, with f the local to enclosed mean density ratio, Δ>0 and P here the entire signed residual, including the original cP term. For f<1/3, |P|<(1−3f)Δ suffices to retain W>0, the adverse sign in the stated convention. This is a local conditional margin. It does not control a free global eigenmode or quantify the actual finite-load errors.

**L13.** In the [two populated radiation limit](../../LAW-0238/early/README.md), let N=|u|²>0 and R=(q·u)². The rescaled limiting forms are 2N+3R and −2N/15−R/5. Even if each changes by N/30 in either direction, Lean proves positive inertia and gradient-to-kinetic ratio below −1/30. Application to all modes requires these bounds in every direction. The high-density limit uses a flat regular dynamical branch with separately conserved ideal radiation and no comparable extra stress. The exact h=0 solution with vanishing switch field and trace-free radiation retains that sector. Massive matter, thermal anomalies and other branches need their own solutions.

Prior work for L10–L13 includes [Hinterbichler and Rosen](https://arxiv.org/abs/1203.5783) on interacting spin-2 fields and [Huang, Piao and Zhou](https://arxiv.org/abs/1206.5678) on varying a graviton mass. The specific cubic switch and bounds above are campaign tests.
