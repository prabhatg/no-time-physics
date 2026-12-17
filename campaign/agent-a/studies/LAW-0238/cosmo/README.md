# Does the cosmological signal require a small p?

[Protocol](plan.md) · [Extension](added.md) · [Scan](scan.py) · [Numerical results](scan.log) · [Algebra](check.py) · [High-density limit](../early/README.md)

**No for the local radiation signal.** In the original trace potential A=B=0, p=.1 gives C_L≈1.372 at a specified load and positive signs in the sampled stability tests. At p=.25 that same comparison fails the short-wave test. The heavy calibration shifts the absolute density and rate corresponding to these dimensionless examples. Moving all material radiation to the hub changes the background equations and removes the two-material-clock experiment.

## Visible L with independent radiation on R

Use t=e_L/e_R, l=(e_L+e_R)/p, and X=3H_hub²/m². The scales y_i are leaf divided by hub. The two equations are

    X=p/(1−2p) Σ(y_i³−1),    X=e_i/(p y_i²)+3 y_i(1−y_i).

Separate conservation fixes e_i proportional to the inverse fourth power of hub scale. Implicit differentiation gives the lapse n_i=y_i+dy_i/d ln a_hub, w_i=n_i/y_i and g=−d ln X/d ln a_hub. Thus C_i=4+d ln H_i²/d ln a_i=2+(2−g)/w_i and m/H_i=y_i√(3/X).

**The two quoted masses refer to different radiation histories.** At p=.0086543123993 the [LAW-0233 calibration](../../LAW-0233/epochs/README.md) uses t=5/27 and l=1. It gives C_L=.45227 and m/H_L=22.256. At l=2.19 with that split the ratio is 16.891 and C_L=.49734. The [LAW-0234 near-peak row](../../LAW-0234/epochs/README.md) instead uses t=.00867774468, inherited from the [LAW-0232 event](../../LAW-0232/nonlinear.md) with scales 1 and 1.003, and l=10.33. It gives C_L=1.137714 and m/H_L=9.4814. This distinction persists even at identical M and m.

The [numerical scan](scan.log) retains those two splits when changing p, without refitting the original scale ratio. It steps from l=.1 to 10 in 24 logarithmic increments with 45 decimal digits and prints .1,1,10. This continuation is numerical and could miss a branch change. It re-evaluates the [LAW-0233 kinetic and gradient matrices](../../LAW-0233/scalar.md), requiring positive K,C,S₀,S₁ and G as a sufficient sign test at each reported event. The matrices use D=X(g/2−1), L_i=3e_i/(p y_i² X). A negative eigenvalue of S₀ means a long-wave kinetic problem in that chart, which [LAW-0234](../../LAW-0234/dynamics.md) distinguished from a divergent physical perturbation. A negative G eigenvalue with positive K is a principal failure.

| p | C_L at t=5/27 | C_L at t=.00867774468 | Minimum G at second split | Failed signs at second split |
|---:|---:|---:|---:|---|
| .000001 | .26323 | 1.115 | 2.28 | none |
| .0086543123993 | .28017 | 1.13763 | 2.28 | none |
| .1 | .43671 | 1.37209 | 1.99 | none |
| .25 | .61216 | 1.70894 | −.668 | G |
| .4 | .64986 | .73124 | −.500 | S₀, G |
| .49 | .48919 | .27991 | −.646 | S₀, G |

Both columns use l=10. These comparisons hold dimensionless load fixed, so they do not hold measured energy density fixed. Near p=1/2 the common contribution to G has coefficient p/(1−2p) and, after removing y_i² row and column factors, determinant −4(w_L−w_R)². It becomes indefinite and dominates whenever the scales remain finite and separated from zero, the remaining entries stay bounded and the two w remain separated. The p→0 limit is singular in the gravitational weights. At p=10⁻⁶ the smallest S₀ is already below 10⁻⁵ at both splits. This is a sampled comparison, without a new full retarded transfer at each p or continuous certification of the scan.

## Radiation on the hub only

This is a change of matter content. On the symmetric near-vacuum branch both empty leaves have y=1−δ. Their equations set X=3δ(1−δ), so H_hub/m≤1/2. The hub measures D₀=ρ_hub/(M²m²)=(1−2p)X−2p(y³−1)=X+2pδ³. For 0<δ<1/2 the density increases monotonically, ending at .75+.25p. The normalized curvature and relative lapse are

    C_hub=4−4D₀ X′/(X D₀′)=8pδ²(2−δ)/[(1−δ)D₀′],
    w=1+4D₀/(y D₀′)>1,

with primes denoting δ derivatives. The Einstein limit p→0 at fixed D₀<.75 has C_hub→0, while C_hub→4 at δ=1/2 for each fixed p>0. The limits do not commute. On this branch d=Ric_hub,00/m²=X(1−C_hub/2)≥−X. The gravity-only trace symbol evaluated at fixed proper hub radiation has odd K=y²(3+2d/y)/w>0 for δ<1/2 and odd G=y²[3w−4wX/(3y)+2d/(3y)]≥y²[(3−4δ)w−2δ]>0. Even entries add 6c y⁴ and 2c y⁴(4w−1) with c=p/(1−2p). Odd inertia vanishes at δ=1/2. This is a conditional principal argument using minimal hub matter and the parent residual, without a full hub-fluid ADM reduction. The bound on X holds on any regular empty-leaf branch of this trace model even if the two roots differ. High-density radiation on the leaves is a [different limit](../early/README.md).

## Can visible records identify p?

The following tests grant a fixed long-distance M, known pole scale m, proper density and negligible density uncertainty. At visible Z=ρ_L/(M²m²) the measured F=3H_L²/m²=Z/p+3(1/y_L−1) implies y_L for any trial p, then X and y_R follow. A free t can absorb a single reading locally. With χ=1/t fixed across epochs, substitution and expansion at Z=0 give

    F=(1+χ)Z−2χ(χ−1) Z²/(3p)+O(Z³).

The [symbolic calculation](check.log) verifies the coefficient. A calibrated analytic history identifies χ from the slope and p from the quadratic term when χ differs from zero and one. If m is unknown the dimensional quadratic term fixes only p m² after fixing M. Extra calibration or higher derivatives would be needed. An arbitrary evolving Einstein stress also removes uniqueness. For hub-only radiation, δ is determined by X on the specified branch and p=(D₀−X)/(2δ³) is accessible with two calibrated quantities. The dilute inversion is poorly conditioned.

**Synthetic Fisher information.** Give independent errors σ(ln H²)=.01 and exact Z=.00001,.0001,.001,.003. At the old p and t=5/27 the Jacobian of the four predicted log rates squared gives I=JᵀJ/.01² with entries I_pp=3485647, I_pt=−1007700 and I_tt=620775. Profiling t leaves I_pp≈1849853. Centered differences at steps 10⁻⁸ and 10⁻¹¹ agree in relative terms within 10⁻⁹. For the hub use a separate design D₀=.1,.3,.5,.7 and derivative −2δ³ X′/(X D₀′). Information is 220.56 at the original p, 118.25 at .25 and 80.75 at .49. These designs cover different densities. Neither is an empirical error bar.

**Conditional evidence.** For the same four hub densities use synthetic Einstein readings ln X=ln D₀. A uniform prior on p over (0,.5) gives integrated star/Einstein likelihood .18247 against the null. Restricting the uniform prior to (0,.01) gives .99627. A common +.01 shift of predicted ln X for both models changes these ratios to .84186 and 1.09865. Numerical quadrature error estimates are below 10⁻⁹. A freely fitted best p is not a normalized prior. A physical comparison requires a selection model, instrument calibration and radiation history.

Density uses metric volume and the rate uses metric proper duration. No absolute clock or rod arises here from order counts. A same-record fundamental metric remains admissible. Run bash replay.sh with the study dependencies.
