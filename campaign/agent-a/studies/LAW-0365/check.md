# Independent test with one extra calibration mark

[Design inherited from this study](protocol.md) · [Independent evaluator](check.py) · [Interval results](check.log)

I received the model, calibration centers, comparison rule and proposed lower bound before evaluating them. I used no primary scores or code. The insertion test and counterexamples are exploratory deductions. All selectors below are held fixed when varying the Poisson intensity. The test identifies a count gate within a conditional independence class. It identifies neither gravity nor the microscopic origin of the pilot.

## Reproduction and a gap in identification

Let $K\sim {\rm Pois}(\lambda)$, $u(k)\in[0,1]$ a stationary gate, $A=Eu(K)$, $B=Eu(K)^2$. Write a subscript $+$ for an extra pilot count, so $B_+=E[u(K+1)^2]$. The Poisson probability recurrence gives $E[Kf(K)]=\lambda E[f(K+1)]$ and $\partial_\lambda E f(K)=E[f(K+1)-f(K)]$. The derivative is at fixed gate and all sums converge for bounded f. If two raw streams are independent Poisson with mean λ and undergo independent individual thinning conditional on the shared K, their cross moment is $\lambda^2 B$. With separate independent pilots it is $\lambda^2 A^2$. For $A>0$, the intensity response $R=1+\lambda(A_+-A)/A$ and the excess $B/A^2-1$ obey the proposed inequality by Cauchy on K and u. A fresh pilot per arm removes the excess while preserving the response. An intensity-dependent hidden gain need not obey the derivative identity.

For $p(k)=\min(1,m/(k+1))$, λ=8 and m=4 the mean rate is 3.94051129, R=.08603982, excess .12211744 against lower bound .10441540. The two cross moments are 17.42382360 and 15.52762926. [All centers](check.log) use direct Arb summation to k=320 at 224 bits with positive tail bounded by the first omitted Poisson probability divided by $1-\lambda/322$. The positive-part term below vanishes there. The intervals describe numerical error alone.

**Exact monotone rivals.** At the same center put $w_k=8^k/k!$ and v zero outside (4,6,9), with $w_kv_k=(3,-5,2)$ there. Reflect p across the weighted plane perpendicular to v by setting
$$
 t=-2\frac{\sum w_k p(k)v_k}{\sum w_k v_k^2},\qquad u=p+tv .
$$
This exploratory support was found by searching triples. Both u and the half step $p+tv/2$ remain nonincreasing in [0,1]. Both preserve A and its derivative exactly because $\sum w_k v_k=\sum k w_kv_k=0$. The half step lowers B by .000298260. The full step preserves B exactly but lowers the shared three-arm pass probability by .000850742. Its only changed probabilities are $19108/26957$, $17324/26957$, $7162/19255$ in that order. All equalities and monotonicity checks use rational arithmetic before the common Poisson normalization.

**Any finite ladder.** At a single positive λ even the first d moments of the gate plus the mean slope do not determine the next moment for d≥1. Perturb d+2 consecutive cells strictly beyond the cap. At p the gradients of the d moments, the extra constraint $E[Ku]$ and the next moment have columns proportional to $1,p,\ldots,p^{d-1},k,p^d$ with positive probability weights on rows. Multiply each row by its p and use $kp=m-p$. Elementary column operations give the full Vandermonde matrix on d+2 distinct p values. Local invertibility permits changing the next moment alone by a small amount. Strict interior inequalities on those cells and their boundaries preserve monotonicity. This addresses aggregate moments at one intensity. Access to the full conditional response at every K would be stronger.

## A single intervention fixes this ambiguity under conditional independence

A fresh pair after an indistinguishable extra mark in the past calibration register tests $B_+$. This intervention changes no signal input. Each pulse in the test is a single tagged attempt with an observed pass or miss. Assume no flag, timing clue, memory or direct dependence on which test is running. The same u is used. Form
$$
 L(u)=B+\lambda B_+-2mA=E[(K+1)u(K)^2-2mu(K)] .
$$
Completing the square cell by cell and projecting onto [0,1] gives
$$
 L(p)=-mE p-E[(m-1-K)_+],\qquad
 L(u)-L(p)= E[(K+1)(u-p)^2+2((K+1)p-m)(u-p)]\ge E[(K+1)(u-p)^2] .
$$
The second term is zero away from the cap, nonnegative on it. Equality of the scores at the optimum forces the identical rule on **every** count because all Poisson weights are positive. An equivalent test uses the pair slope via $\lambda B_+=\lambda(B+B')$. This is a weighted quadratic optimization, distinct from minimizing B at fixed A and R. In fact, for the candidate, $\lambda (E p^j)' +(\lambda+1) E p^j=m E p^{j-1}-E[(m-1-K)_+]$ for all integers j≥1, by splitting at the cap.

The full reflected rival changes $B_+$ by +.000961541 and raises L by .007692325. For an illustrative direct test record U,V for the ordinary pair and W,Z for a fresh pair with the extra mark, all attempts included. The score $UV+\lambda WZ-m(U+V)$ has range $[1-2m,\lambda]$. Independent four-attempt preparations, known λ, perfect gates and no missing data give a sufficient **40,293,521 preparations** for a two-sided Hoeffding 99% radius at most half this score gap. This conservative count is separate from the study's Poisson pulse experiment. The squared gap, resource and calibration errors matter.

An upper confidence bound ε on $L(u)-L(p)$ also bounds transfer to another intensity ν>0. Apply Cauchy to the Poisson likelihood ratio divided by $\sqrt{K+1}$ and sum its second moment to get
$$
 |E_\nu(u-p)|\le\sqrt{\epsilon\; e^{(\nu-\lambda)^2/\lambda}
 \frac{1-e^{-\nu^2/\lambda}}{\nu^2/\lambda}}.
$$
At λ=8 the multiplier of $\sqrt\epsilon$ is .36318 for ν=10 but 9.65 for ν=16. This guarantees only a local practical extrapolation for finite precision.

## Attacking the extra reading

For **paired binary trials**, a hidden reservoir can correlate the outcomes. At each k use pass marginals u(k) of the full reflection and joint pass probability J(k). A shared uniform mark suffices for the four probabilities $(J,u-J,u-J,1-2u+J)$ if $\max(0,2u-1)\le J\le u$. No change to the individual pulse energy is required. Route refusals to the reservoir and count them.

* A two-cell change $J=u^2+d$ with $w_4d_4=D/5$ and $w_9d_9=-D/5$, $D=e^8[L(u)-L(p)]$, all other d zero, preserves the unshifted and one-mark pair readings. Two extra marks change the pair by −.000990149 relative to p.
* Even $J(k)=p(k)^2$ is feasible at every count with the reflected u marginals. This matches **every** extra-mark pair reading, plus the unshifted and one-mark means. The two-mark single-arm mean changes by −.000815554. Recording the conditional single-arm rates given K would distinguish the rival directly.

The script checks these constraints exactly. These are rivals to the binary intervention, outside the conditional independence assumption. They need pair coordination and do not reproduce all Poisson stream multiplicities. Randomly interleaved arms, checks of the common pilot and an independent measurement of conditional dependence are therefore substantive apparatus choices. No geometrical duration or length is inferred from these tests. The pilot exposure and intervention are supplied.
