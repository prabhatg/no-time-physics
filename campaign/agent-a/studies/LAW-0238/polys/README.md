# From the axial variation to the dense scalar signs

[Plan](plan.md) · [Lean 4.19.0](Proofs.lean) · [Axioms](Proofs.log) · [Model](../../LAW-0237/center.md)

**Kernel scope.** Nineteen results use real variables and, for the limits, arbitrary sequences indexed by natural numbers. This extends the [previous elimination](../../LAW-0237/Moving.lean) to arbitrary reference lapse, differentiates the full load residual and takes limits with bounded errors. The normalization of the physical modes, component field equations and regularity estimates remain assumptions of these theorems.

## Volume and stress

Use the four eigenvalues x,y,z,t of S−I in an eigenframe. The function action is the elementary symmetric combination e₂−u e₃+v e₄ of these variables, with u=a₃ and v=a₄. Stretch the leaf coframe on the fourth axis by a factor l while holding the hub fixed. The leaf volume gains l and t becomes (1+t)/l−1. The exact change in the volume-weighted action per initial volume is

    −(l−1) V(A,B;x,y,z),    V=e₁+A e₂+B e₃,   A=−1−u, B=u+v.

Stretching the hub gives t′=l(1+t)−1 instead. Divide by the initial hub volume relative to the leaf, (1+x)(1+y)(1+z)(1+t). The same change law holds with x′=−x/(1+x) and similarly for y,z, and coefficients (1−A,1−2A+B). The Lean statement is cross-multiplied in 1+t. The physical use presumes a regular positive root. These finite-stretch identities include nonlinear eigenvalue dependence. Extending them beyond diagonal variations requires a separate argument. The dual transformation is involutive.

## Central and limiting equations

Temporal conservation with J≠0 fixes v+j=0, with v the spatial ratio derivative here. Assuming this equation holds on a differentiable interval gives dj=−dd, where dd is the second derivative of that ratio. The fermi theorem takes this last identity, both conservation equations and the Hamiltonian and curvature components as hypotheses, eliminating the unconstrained Taylor coefficients. The next two results eliminate the other lapse and solve the remaining affine equation without setting the reference q=a₀ to one. They require nonzero denominators.

Set x=X_i−b²X−3T and y=D_i−abD−3θT/2. Write t=a−1, d=b−1, J=1+2Ad+Bd², W=1+A(t+d)+Btd, Xs=A+Bd and Y=A+Bt. Exactly,

    E = 3T(2W−θJ)+2Wx−2Jy.

At fixed T and θ vary t,d by dt,dd per unit displacement. Let x and y vary differentiably by dx,dy. The HasDerivAt proof gives

    δE = 6T[dt Xs+dd(Y−θXs)] + 2[(dt Xs+dd Y)x+W dx]−2[2dd Xs y+J dy].

For the inverse-lapse change use dt=−a², dd=0 and weight −1/(ab³). For the inverse-spatial change use dt=0, dd=−b² and weight −1/(3ab³). In the principal prescription of the parent these give the following limits as T tends to infinity along any sequence with converging positive ratios and eventually bounded remainders.

    2W=θJ,      K_LL/T → 6a Xs/b³,      G_LL/T → 2(Y−θXs)/(ab).

The affineLimit, denseBalance and scalarLimits theorems use Mathlib filter convergence. Their inputs are convergent coefficients and bounded scalar errors. For a remainder R with |R|≤C, a tolerance ε is attained whenever T>0 and Tε>C. A bounded background alone need not bound its derivatives. If the metric response, stress derivatives, map or normalization is singular, the uniform bound needs independent proof.

With J>0, Xs>0, Y−θXs>0 and 1≤θ<2 the leading balance implies a<b and B<0. At a=1 and θ=1, positive J forces opposite scalar signs. The moving example a=.5, b=1, A=1, B=−1 passes the leading signs. B=0 there gives a zero leading gradient. Neither control constructs a global solution. All lengths and durations use the presumed metric eigenvalues.

Run bash replay.sh with Mathlib v4.19.0 as in the parent. The --skip-lean option checks recorded proof metadata only. The first compilation exposed missing derivative addition imports and redundant tactics. The final replay compares the full axiom log.
