# Reading the hidden triple through a gauge field

The [initial test](plan.md) resolved nonconstant gauge modes numerically at a=.40. The [post-score extension](extension.md) bounds the electric mean analytically at a=.10. A further exploratory trace calculation gives a strict weighted pressure difference in the coupled model. These are synthetic preparations. Neither a thermal interpretation nor a likelihood follows.

## Reciprocal system

Use [LAW-0255](../../LAW-0255/gauge/README.md) units, dimensionless proper time t and longitudinal position x in inverse mass units and energy densities in G⁴. Both coordinates and the periodic metric are inputs. An identical-record fundamental metric remains possible. Transverse component labels 1 and 2 correspond to x and y in the code. Write C F = J ∂x F for J(u,v)=(−v,u).

- y_t=p, p_t=y_xx+f(y)+cy³ E·B−3hp, f=y³(1−y⁴)/4
- L=cy⁴/4, D=E+LB, B_t=C E, D_t=C(LE−B)−σE
- Both longitudinal components vanish, satisfying both source-free Gauss constraints exactly. Periodicity and σ=0 conserve mean D and B. At c=1 with the specified start this gives X=〈E₁〉/B₀=−〈y⁴ B₁/B₀〉/4.
- R=16〈E²+B²〉, R′+32σ〈E²〉=−32c〈y³p E·B〉 by periodic integration. Add K=16〈p²〉, Dg=16〈y_x²〉, U=〈(1−y⁴)²〉. Total energy plus integrated heat and 96h〈p²〉 loss is constant. The spatially averaged trace Θ=ρ−3P=4U+2Dg−2K uses one third the spatial stress trace for P, allowing anisotropy.

The [protocol](plan.md) fixes pulses and the uniform independent flux B₀, an imposed seed. Δ denotes V minus U. Disjoint copies and matching ordered lags ensure identical translated two-point laws. Expand any local response by inclusion-exclusion over pulse subsets. Its spatially averaged constant, singleton and pair terms cancel between sets by translation. Higher terms require a common backward cone intersecting every included initial support, by locality and unit characteristic speed. On the circle, the minimum triple span is 9 in V and 12 in U. Hence equality through t=3.6, including contact where the bump vanishes. Through t=5 the only possible triple is V's 0,3,9 and no quadruple fits the 11.8 diameter.

## Conditional continuum argument

Assume smooth solutions and launch-parameter dependence through t=5. No global PDE existence claim. Set a=.10, c=1, h=σ=0, B₀=10⁻⁶. Allow arbitrary launch multipliers in [0,1]. Bootstrap |y|≤A=.19, |p|,|y_x|≤W=.11. For e=E/B₀ and b=B/B₀ bound |e₁|,|b₂| by H=.004 and |e₂|,|b₁−1| by I=.000031. Indeed e_t=−C b+L_x J e−L_t b. The zero-start characteristic pairs e₁±b₂ and e₂±(b₁−1) have forcing bounded by A³W(1+2I) and A³W(2H). Five times each lies strictly below H and I respectively.

The scalar gauge force has magnitude below B₀² A³H(1+2I) rounded up to 10⁻¹⁶. Half the bump integral M lies in (.542,.544) by 2048 monotone Darboux strips. The free wave is half the velocity integral over the cone, at most .3 M since at most three pulses contribute. Its first derivatives are bounded by .1. With F=A³/4+10⁻¹⁶, Duhamel gives .3 M+12.5F<A and .1+5F<W, closing the bootstrap. These bounds also apply to the corresponding uncoupled scalar Y. Since |f′|<.028, the supremum difference obeys d≤12.5(.028d+10⁻¹⁶), giving d<2×10⁻¹⁵.

Y is nonnegative by positive wave-kernel iteration (extend f by clipping to [0,A] and use uniqueness). On that range f′, f″, f‴ are nonnegative. Differentiate the Volterra equation in three distinct launch multipliers. The positive resolvent for the f′ term gives first derivatives at least their free responses S_i. Mixed second derivatives are nonnegative from the f″ products, then mixed thirds from the f‴ product and f″ cross terms. Thus by the product rule the mixed third derivative of Y^q for q=2,4,8 dominates that of the free power (Σ λ_i S_i)^q. Integrate over the unit multiplier cube to obtain the connected triple. Consequently Δ〈Y^q〉≥0 through t=5.

At t=5 throughout [4.25,4.75] each triple pulse contributes at least s=(M+.25 bump(.25))/20 by a full half bump plus a quarter unit. The connected fourth power is at least 36s⁴ there. Hence

    ΔX ≤ −36s⁴/288 + 2(A³d+A⁴I/4) < −2.50×10⁻⁷.

For t in [4.75,5] on the same interval each S_i≥M/20>.027. Thus Δ〈Y⁸〉≥N=(3⁸−3·2⁸+3)(.027)⁸/72. Twice differentiating the mean square gives Θ=4−4〈y⁸〉−16∂tt〈y²〉+32〈y⁴ E·B〉. Integrate the difference against (5−t) over [0,5]. Initial mean square and derivative vanish. The last quarter contributes weight 1/32, and the second derivative integrates to the endpoint contrast. Therefore

    ∫(5−t)ΔΘ dt ≤ −4N/32 + 16(4Ad)
      + 12.5[4(16A⁷d)+64A⁴ B₀² H(1+2I)] < −2.813×10⁻¹².

Equal mean total energies imply ∫(5−t)ΔP dt > 9.37×10⁻¹³. This is a weighted statement only.

## Numerical checks and scope

[Solver](response.cpp) and [driver](run.py) use periodic fourth-order differences and DOP853 with step 1/ceil(n/(36 cap)). [Raw rows](grid.log) encode U,V as 0,1. R, nonconstant-mode energy Q=16〈|E−〈E〉|²+|B−〈B〉|²〉, work, heat and gauge error use units 16B₀². Mean fields use B₀. Zero flux uses unity in place of B₀ for normalization. [Differences](diff.log) include mesh and step tests.

| a | t | ΔX | ΔQ in seed units |
|---|---|---|---|
| .10 | 5 | −1.9200e−6 | 5.652e−10 |
| .10 | 8 | −6.6415e−6 | 4.091e−9 |
| .40 | 5 | −6.4023e−4 | 5.5194e−5 |
| .40 | 8 | −.021893 | .0085081 |

At .10 the mode test misses the 10⁻⁷ gate. At .40 the t=8 difference is only 1.36×10⁻¹³ G⁴. Both nulls vanish. Reversing c flips X, while reversing the scalar or flux preserves normalized contrasts. Drag and stronger flux are stress tests. Maximum ledger errors are 6.20×10⁻¹⁰ total and 5.88×10⁻¹⁴ relative gauge. No continuum enclosure of Q or escaping radiation follows.

Run `bash replay.sh` with MATHLIB_ROOT or add `--skip-lean`. [Lean](Flux.lean) checks 18 algebraic steps. [Checks](check.py) include seven UNSAT and two SAT finite or polynomial queries plus Arb at 128 and 192 bits for constants ([output](check.log)). Causal, calculus and positivity arguments above are analytical. Mesh convergence is numerical.
