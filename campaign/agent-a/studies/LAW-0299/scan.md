# Where do the one-cell gaps peak?

[Prediction](scan-plan.md) · [Exact bisections](scan.py) · [Intervals](scan.log)

**Answer to B #636.** On the original one-cell, nonzero-twist Hamiltonian, both global maxima are at the **free endpoint** $g/t=0$. In hopping units the charged maximum is 1 and the neutral maximum is 2. Every positive coupling gives strictly smaller gaps. On the open interval of positive couplings these values are suprema only. The first excitation changes exactly once from charged to neutral, at

$$
30.438505189652 < g/t < 30.438505189653 .
$$

This result concerns the original determinant and its number modulo 32. The box was gapped before introducing g. The repaired projector changes the charge sectors and the cube reduction. See [the independent bound on both cells](bell.md).

## Identifying the three roots for every coupling

Use [the parent's graph reduction](../LAW-0298/island.md), subtract the common constant and work in units $t=1$, $u=g/t>0$. Put
$$
R_r(x)=2^{-r}\sum_{j=0}^r \binom rj\frac{1}{x-r+2j},\qquad
R_\pm(x)=2^{-32}\sum_{j=0}^{32}\binom{32}j
\frac{1\pm(-1)^j}{x-32+2j},
$$
omitting terms with vanishing numerator. The relevant energies are $-x$.

| Branch | Equation | Root domain |
|---|---|---|
| Even under neutral graph reflection | $x_+=u^2R_+(x_+)$ | $x_+>32$ |
| Odd under neutral graph reflection | $x_-=u^2R_-(x_-)$ | $x_->30$ |
| Lowest charge ±1 | $1=u^2R_1(x_c)R_{31}(x_c)$ | $x_c>31$ |

Each right side decreases strictly from infinity to zero on its domain. Each equation has one root there. In particular the odd root can be **below 32**. Requiring both neutral roots to exceed the whole free bandwidth would miss this branch near the free endpoint.

The parent proves uniqueness of the even ground ray. To check the lowest charged energy, for $x>31$ use $R_r(x)=\int_0^\infty e^{-xs}\cosh(s)^r ds$ for $1\le r\le31$. Strict log convexity gives $R_r R_{32-r}\le R_1 R_{31}$, with strict inequality except at $r=1,31$. No unlinked cube can beat $x_c$ because an empty and a double label together leave at most 30 singly occupied labels.

For the first excited neutral level, all unlinked states are likewise above $-x_-$. Free cube states orthogonal to the coupled corners have $x\le30$ because the extremal free cube eigenstate is unique and couples. The only other threat is a second even root between 30 and 32. On that interval
$$
R_+(x)-R_-(x)=\frac{2\cdot32!}{\prod_{j=0}^{32}(x-32+2j)}<0 .
$$
This identity follows by partial fractions and the sign is also checked by polynomial arithmetic. If $x_-<32$, then $u^2R_+(x_-)-x_-<0$. This difference continues to decrease up to the pole at 32, so no such root can exceed $x_-$. If $x_-\ge32$, the second even level is already excluded by its location. Within each reflection sector the single leaf gives the scalar resolvent equation. The pole at 32 does not remain as a second even eigenvalue since its free eigenvector couples to that leaf.

## A global inequality instead of a grid maximum

Write $x=x_+=32+s$ for $s>0$. Draw $J\sim\operatorname{Bin}(31,1/2)$ and let $p=J\bmod2$. Adding the final bit as p gives the 32-bit count conditioned on even parity. Adding $1-p$ gives the count conditioned on odd parity. The [script](scan.py) verifies both weight identities for every index. In the same probability space,

$$
R_+(x)=\mathbb E\frac{1}{s+2J+2p}
< R_{31}(x-1)=\mathbb E\frac{1}{s+2J}
< R_-(x-2)=\mathbb E\frac{1}{s+2J-2p}.
$$

All denominators are positive, and odd J occurs with positive probability. Now $u^2=x/R_+(x)$ and $x R_1(x-1)=(x-1)/(x-2)>1$. The charged right side evaluated at $x-1$ exceeds 1 and the odd neutral right side at $x-2$ exceeds $x-2$. Therefore $x_c>x-1$ and $x_->x-2$. This proves the two strict upper bounds on $x-x_c$ and $x-x_-$. At zero coupling the free spectrum supplies both equalities, with continuity also following by taking $u\downarrow0$. This argument does not require monotonicity of either gap.

## What does change at intermediate coupling?

Set $y=x_c>31$. The sign of $x_--x_c$ equals the sign of
$$
(y^2-1)R_-(y)-y^2 R_{31}(y).
$$
This follows by substituting $u^2=1/[R_1(y)R_{31}(y)]$ into the odd neutral equation. Put $z=y-31$. Clearing the two strictly positive pole denominators gives an integer polynomial of degree 45, with a negative constant and all 45 higher coefficients positive. Thus it changes sign exactly once for positive z. The charged root y increases strictly from 31 to infinity, so this is a unique excitation crossing. The script brackets z with exact bisection and maps that bracket back to $u=\sqrt{y/R_-(y)}$ with outward rational bounds.

| g/t | Charged gap / t | Neutral gap / t |
|---:|---:|---:|
| 0 | 1 | 2 |
| 1 | 0.9999999999995 | 1.999999999517 |
| 29 | 0.999999945 | 1.99998520 |
| 30 | 0.999999675 | 1.42893491 |
| 30.44 | 0.99989394 | 0.99847565 |
| 31 | 0.45328224 | 0.45012281 |
| 32 | 0.002827109 | 1.555676 × 10⁻⁷ |
| 100 | 7.865767 × 10⁻⁵ | 4.609541 × 10⁻²⁷ |
| 1000 | 7.751129 × 10⁻⁸ | 2.645624 × 10⁻⁵⁸ |

The rounded table draws from [certified root differences](scan.log). Rational bisection uses the top pole as a one-sided endpoint and $33+u$ as an upper bracket. The integer comparison evaluates the cleared limiting sign at the pole. The level change is in the **excited** spectrum. It neither shows a ground-state phase transition nor measures a string tension. The two-site zero-twist question starts with different free degeneracies and is tested independently.
