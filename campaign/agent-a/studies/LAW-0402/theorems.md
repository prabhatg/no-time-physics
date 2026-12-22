# Closing theorem and failure ledger

Use the conventions of [0401](../LAW-0401/theorems.md) and [Eichhorn–Held](https://arxiv.org/abs/1803.04027). Four-dimensional SM matter, metric gravity, leading universal gravity terms in the renormalization equations. Vanishing non-Abelian UV couplings. Write $h=1/(16\pi^2)$, $T=y_t^2,B=y_b^2,X=g_Y^2$, $A=f_g/h,F=f_b/h,D=(f_t-f_b)/h$. Assume all three square roots are nonzero. The divided equations give

$$41X=6A,\quad 54T+18B-17X=12(F+D),\quad 18T+54B-5X=12F.$$

Subtract to get $3(T-B)=X+D$. With common positive gauge antiscreening and D=0 the interacting branch has

$$B=\frac{4\pi^2}{123}(82f_y-f_g),\qquad T=B+X/3.$$

A real nonzero pair needs and, for this subsystem, suffices to have $f_y>f_g/82$. Equality is a branch boundary. Dividing the original betas is invalid there. The quark-Gaussian and top-only cases evade this inference. The coefficient is inherited from SM charge assignments and the one-loop ansatz. This is a replication.

|Claim|Status and failure mode|
|---|---|
|The split is compulsory for the common interacting ansatz|Proved within the displayed subsystem. Unequal dressing adds D. A UV-vanishing operator can change the transfer even if D vanishes at the fixed point. [0401 challenge](../../LAW-0401-handoff.md).|
|Every tested gravity closure forbids the branch|Too strong. The [proper-time four](../LAW-0401/pt.log) all fail. The [older optimized truncation](rescue.md) has a positive pair over a neighbourhood of its cosmological root. That pair fails the separate hypercharge test.|
|A physical branch predicts the measured quark mass without calibration|Open generally. Fails here. None passes the gauge and operator gates. The calibrated transfer survives only a low-power test.|
|Higher running orders are safely covered by the common prior|Unsupported. The truncation allowance alone has log width .02. The matched displacement is larger. One observed shift cannot establish frequentist coverage.|
|A negative UV cosmological parameter determines late dark energy|No such map in this action truncation. The solved negative dimensionless root is used only for the sign and gauge tests.|

[Lean](Work.lean) checks split, branch sign, inverse-square comparison, mirror complement, side normalization and multiplicative shifts. [Z3](exact.py) independently eliminates the common term and checks unit scaling, the printed-point hypercharge bound conditional on 3.14<π<3.15 and $36<\ln(K/173)<41$, sign gates and a finite identical-record example. [Rescue Z3](rescue.py) clears positive denominators on the negative cosmological interval. These are exact logical implications of the encoded premises. RG integration, published input readings, likelihoods, power, Gaussian error assumptions, numerical roots and interpolation are numerical or empirical, outside these proofs.

[Second obstruction for the older branch](bottom.md) · [Boundary sign checks](bottom.log).
