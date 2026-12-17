# Reopening the action

The criterion is joint dynamics. A successful candidate has to carry matter signals, support a cold free surface, admit a hot past and say how observations are recorded. We test three choices. The [trace switch](switch.md) keeps the old three metrics. The two choices here use a single conformal cone. We use signature −+++, c=ℏ=1, M²=(8πG)⁻¹. Orient a three-form A so F=dA>0 in a patch with suitable boundary flux. A globally exact positive form on a closed compact manifold would violate Stokes' theorem.

## A. Algebraic volume

Define q=F/vol_g, γ=√q g. All ordinary fields, including detectors, couple to γ. Consider

    S_A = ∫vol_g [M²R_g/2 + f(q)] + S_m[γ,ψ],     f=K(q−1)²/2, K>0.

Writing q independently and adding ∫μ(F−q vol_g) gives dμ=0, f′+Tγ/4=μ, with Tγ=−ρ+3P. At μ=0 the Einstein source is E=qρ−f and Π=qP+f. The sign of f is a choice in the Lagrangian. At fixed conjugate the variation includes its volume contribution. For adiabatic sound s=dP/dρ the effective derivative is

    dΠ/dE = [16q f″ s+(ρ+P)(1−3s)] / [16q f″+3(ρ+P)(1−3s)].

It equals 1/3 for ideal radiation and ρ/(16K+7ρ) for dust. The [hot plasma](sky/README.md) ceases to be trace-free. The denser fluid can look reasonable while a microscopic wave already fails.

For any smooth universal γ=z(q)g at a normalized empty stationary branch, let j=z′ and κ=f″≠0. For X=−(∂φ)²/2 the local scalar pressure has P_XX=−j²/κ by elimination. For dust at fixed Einstein number density n the mass term is −m n√z. Its stationary shift is jmn/(2κ), and the energy increment is j²(mn)²/(8κ). This yields

    P_XX(0) + 4 lim_{ρ→0} c_dust²/ρ = 0.

Positive compression forces the scalar time inertia P_X+2X P_XX below the spatial coefficient P_X for small positive X. Both positive signs with subluminal propagation are impossible for j≠0 under these assumptions. See the [derivation and limits](fields/README.md), including a zero-trace two-field example with c²=101/99 while q remains exactly one. Zero first derivative, independent matter contacts, noncanonical matter or new propagating degrees of freedom change the premises. The [free-surface test](star/README.md) also gives a diverging physical curvature for an extrapolated cold Γ=5/3 polytrope. These are independent failures. Related auxiliary-gravity matter difficulties are discussed by [Ventagli et al.](https://arxiv.org/abs/2306.12350).

## B. Propagating volume

Use γ and Φ>0 as independent fields, g=Φγ, F=volγ=q vol_g, q=Φ⁻². Replace the gravitational sector by

    S_B = M²/2 ∫volγ [Φ Rγ−V(Φ)] + S_m[γ,ψ] + ∫λ(F−volγ),
    V=3m²(Φ−1)²/2.

This is a change of theory. With m²>0 the equations are

    dλ=0,     Rγ=3m²(Φ−1),
    Φ G_ab + (γ_ab □−∇_a∇_b)Φ + V γ_ab/2 = (T_ab−λ γ_ab)/M²,
    (□−m²)(Φ−1)=(Tγ−4λ)/(3M²).

The trace reduction is [checked in Lean](Volume.lean). The Bianchi identity and the scalar equation give covariant conservation of ordinary matter. Eliminating Φ gives metric R+R²/(6m²) gravity, a [known theory](https://arxiv.org/abs/1002.4928), with a [Henneaux–Teitelboim](https://www.sciencedirect.com/science/article/pii/0370269389912513) volume constraint. Reproducing its local equations supplies a control for this project. It establishes no new particle. The trace coefficient and potential do not cancel a vacuum change at fixed λ. The [counterterm audit](vacuum/README.md) tracks the relevant renormalizations.

Up to a boundary term the Einstein scalar σ=√(3/2)M ln Φ has canonical kinetic energy and potential U=3M²m²(1−1/Φ)²/4+λ/Φ². All matter sees exp[−2σ/(√6M)]g. Around λ=0 and q=1 the potential is K(q−1)²/2+O((q−1)³), K=3M²m²/8. This has the opposite Lagrangian sign from A. The new field can propagate. K has units of a density, which motivates the independently tested [count prescription](quantum.md). K alone specifies no jump process.

With regular gauge fixing in Einstein variables the vacuum tensor and canonical scalar principal parts are wave operators on g. Minimal Maxwell and canonical matter have the conformally identical front. This argument assumes healthy matter, neglects higher derivative interactions and requires Φ bounded away from zero. Massive group speeds, fluid sound speeds and measured clock frequencies need not coincide. A finite R² term treated only perturbatively below its would-be pole need not contain a resolvable scalar particle. All pole predictions take the displayed dynamics literally over the scales used.

## Gravity control and a live source

Linearizing about the flat zero-λ solution gives an extra attractive strength 2(1/√6)²=1/3, range 1/m. For a uniform ball of radius R, at radius d≥R multiply the Newton potential by an **additional** exp(−md)(x cosh x−sinh x)/x³, x=mR. This follows by integrating the radial Yukawa Green function. At the surface the force ratio is (1+x)[x−1+(x+1)exp(−2x)]/(2x³). It tends to 1/3 for x→0 and 1/(2x) for large x. A point source has slip (1−exp(−md)/3)/(1+exp(−md)/3). The meV ranges are short on Solar System paths.

For a local uniform weak fluid with background gravity subtracted, continuity and Euler with Newton Poisson and the retarded scalar give the longitudinal mode equation at k>0,

    y+c_s² k² = a[1+k²/(3(k²+m²+y))],    y=growth rate squared, a=4πGρ.

This uses the dust source for gravity, with small pressure gradients retained in Euler. The left minus right is strictly increasing for y≥0 and goes to infinity. Hence exactly one positive root exists iff the static right side exceeds c_s²k². It has y<4a/3. This bounded Jeans growth differs from an angular growth rate proportional to k. [Z3](physics.log) checks necessary inequalities, [Lean](Volume.log) the algebraic bound and positive difference factor. The [finite free star](star/repair.md) gives the independent global argument with density evolution, vacuum exterior and a translating zero mode. It is a weak gravity example at 20 meV. The spatially uniform approximation is not the stellar proof.
