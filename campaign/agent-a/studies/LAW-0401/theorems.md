# Ultraviolet law, branch selection and its failure set

**The splitting is exact in a specified system of equations. No gravitational prediction of a unique mass survives the tests here.** This replicates [Eichhorn and Held, Eqs. 1–6 and Fig. 1](https://arxiv.org/pdf/1803.04027), building on their [earlier top study](https://arxiv.org/abs/1707.01107). The proof of the relation is prior art. What we test is whether the physical solution exists and whether the calibrated mass transfer is protected.

## What equations are being solved?

Take $t=\ln(k/k_0)$, $h=1/(16\pi^2)$, $X=g_Y^2$, $T=y_t^2$, $B=y_b^2$ and $C=9g_2^2/4+8g_3^2$. Use SM hypercharge $Q=T_3+Y$ with $(Y_Q,Y_t,Y_b)=(1/6,2/3,-1/3)$. In the five-variable, one-loop truncation above a sharp crossover, gravitational dressing is represented by constants. There is no equation for gravity in this first problem.

$$
\dot g_i=g_i(h b_i g_i^2-f_g),\qquad (b_Y,b_2,b_3)=(41/6,-19/6,-7).
$$
$$
\dot y_t=y_t[h(9T/2+3B/2-C-17X/12)-f_t],
\quad
\dot y_b=y_b[h(9B/2+3T/2-C-5X/12)-f_b].
$$

The coefficients of X are $3(Y_Q^2+Y_i^2)$ and $b_Y=(19+36(Y_b^2+2Y_Q^2+Y_t^2))/6$. No CKM, thresholds, light Yukawas, Higgs self-coupling feedback or higher operators in this system. Below crossover all f vanish. Use $\theta=-\mathrm{eig}(\partial\beta)$, so positive θ is a UV-attractive direction whose amplitude must be measured.

## Joint solution and the role of the common term

Let $A=f_g/h$, $F=f_b/h$, $D=(f_t-f_b)/h$. For $f_g>0$ the only real non-Abelian fixed point is zero. On the branch with all three remaining couplings nonzero we can divide by each. Then

$$
41X=6A,\qquad
54T+18B-17X=12(F+D),\qquad
18T+54B-5X=12F.
$$
$$
3(T-B)=X+D,\qquad 6B=F-X/12-D/2.
$$

Thus **one independent up-minus-down dressing removes the relation**, even after specifying X and B. In the common case $T-B=X/3$ and $B>0$ requires $f_y>f_g/82$. Equality is a branch collision with a marginal direction. At the paper's rounded inputs (.0097,.0001188), the excess is only $5.07317\times10^{-7}$. Independent rounding of the first number alone spans this margin.

[Lean](Work.lean) proves the divided-equation subtraction, exact witness family, common edge, negative-B exclusion, determinant, transverse identity and sign comparisons for lower and higher paths. [Z3 checks](cross.py), [trajectory checks](critical.py) and [gravity checks](pt.py) supplement the finite steps. The continuum RG approximation, global ODE comparison and physical truncation assumptions are separate.

## Which directions move the answer?

At the published point $(g_Y^*,y_t^*,y_b^*)=(.473455786,.273374247,.003654046)$. In the unsquared five-coupling chart the Jacobian is block triangular. Squaring is nonsingular only at nonzero coordinates. Keep g₂,g₃ unsquared. The eigenvalues of the Yukawa block equal those of
$J=h\left(\begin{smallmatrix}9T&3T\\3B&9B\end{smallmatrix}\right)$.
Its determinant is $72h^2TB$. Positive trace, determinant and real discriminant imply two irrelevant directions.

|Coordinate|θ|Consequence|
|---|---:|---|
|Weak and color|+.009700 each|Two relevant amplitudes. Supply g₂ and g₃.|
|Hypercharge|−.019400|Irrelevant on the selected interacting branch. Calibrates f_g when gravity is unspecified.|
|Two Yukawa modes|−.004259382, −.0000006764|Both irrelevant, one extremely weakly so.|

**Linear test passes narrowly. Finite-scale version fails without additional inputs.** Neither relevant eigenvector changes the splitting to first order in g₂ or g₃ at zero. But the critical surface bends. For a single gauge perturbation g with coefficient c in C, the coefficient u of $g^2$ in $(T,B)$ obeys

$$
(2 f_g I+J)u=2hc(T,B)^T,\quad
u_T-u_B=\frac{4 f_g h c (T-B)}{\det(2 f_g I+J)}>0.
$$

Numerically the two curvatures in this expansion are .089994 and .319977. Thus both relevant directions change the finite-scale splitting. The coefficient in the fixed-point equation is still selected in the truncation. Even universal dressing does not make that equation an invariant along the flow.

At $10^{19}$ GeV the [independent integration](critical.md) gives $3(T-B)/X=2.52610$ and $y_t=.434499$. At 173 GeV the published anchors yield .965457. Starting at crossover with the limiting Yukawas instead gives .751841. This is a numerical check of the published path, distinct from the new [bottom-matched forecast](matching.md).

## Two stronger counterexamples

1. **Select another branch with the same gravitational constants.** With the same gauge data and same bottom coupling at a common weak reference, every strictly smaller positive top coupling runs to the quark-Gaussian UV point. For a ratio to the critical solution, its logarithmic derivative is a positive weighted sum of the two squared-ratio deviations from unity. Starting with one lower and one equal forces both to decrease. The UV reference has positive top square bounded away from zero, forcing both ratios to zero. Increasing the initial top instead makes the ratio grow at least as fast in log derivative as a positive multiple of its square minus one, giving a finite pole. See the [comparison proof](critical.md). With X interacting and both quarks zero the Yukawa θ values are $f_y+h(17,5)X/12$, both positive at the EH inputs. That is four relevant and one irrelevant matter directions. The joint trajectory is an **upper boundary** for the top coupling at fixed bottom and fixed matching in this system. Choosing equality requires a principle. This is consistent with the upper-bound mechanism in the earlier paper.
2. **Hold the UV point and all five exponents fixed.** Add $-h\delta_i g_3^2 y_i$ above the transition. It vanishes to first order there in the unsquared gauge variable. Retune only the bottom deformation to preserve the same bottom measurement with unchanged gravity and gauge paths. At $\delta_t=-1,+1$, the weak top changes by −1.764% and +1.693%. The coefficients are adversarial controls, not estimates of a new loop. The matched family has one remaining freedom. It uses two deformations if f_y is independently fitted again. The evidence model in the forecast uses the separate constant split, with one extra coefficient.

## Regulator and gauge test

[Full equations, results and root certificates](pt.md). The original equations contain no shape or gauge knob. We therefore combine them explicitly with [Giacometti et al.](https://arxiv.org/abs/2604.03033) at leading proper-time order. Its Reuter-like negative-L branch gives $f_g>0,f_y<0$ for all four SM cells. In fact the sign of the resummed tadpole is negative for **any** positive G, nonnegative regular gauge parameter and positive real threshold factors in that formula. This excludes the common nonzero bottom solution irrespective of small differences in G or L. With $g_Y^*$ between 5.86 and 7.21 even the formal perturbative gauge extrapolation is unreliable. For illustration, extrapolation alone gives .54478–.54558 at 173 GeV for the fixed crossover, far from the supplied .358. No Gaussian significance is warranted there.

The formal normalized relation has spread zero. The formal **difference** varies as X/3. There is **no real mass interval and no measurable spread across the four cells**. All fail the existence gate before a width comparison. On the fully Gaussian matter branch, each of the three gauge directions has θ=$f_g$ and the two Yukawas have θ=$f_y$. Adding the two gravity exponents gives five relevant and two irrelevant directions. This branch pins both quark masses to zero. On partially interacting branches one can instead lose a prediction or pin bottom to zero. See [branch signs](pt.log).

Even the normalized equality is a coordinate statement. An invertible finite redefinition $T'=T+uX$ near the positive point moves $3(T'-B)/X$ by 3u while conjugating the stability matrix. Transforming the matching prescription with it would preserve observations. A new physical operator, such as the mixed deformation above, is a different test. Scheme robustness of an observable demands both a real branch and consistent matching. The leading tadpole does not control all diagrams at large negative L. This result excludes this implementation, without excluding asymptotic safety generally.
