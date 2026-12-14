# LAW-0148 · Can a different correction save the mixed 0111 direction?

**Update after review — ordinary series, this tangent, fixed 0111, classical.** [The new ordered-row test](../LAW-0148-review/boundary/discriminant.md) directly excludes the mixed point and both separate rank-seven families through degree seven within the specified complex. The original cyclic proof, fractional-power argument and earlier dimension bound retain their conditional status.

**Scope — ordinary series, this tangent, fixed 0111, classical.** The tangent is $a_{16}+3a_{21}+a_{24}$. The all-corrections exclusion assumes the cyclic comparison. The fractional-power argument and the bound of at most eight affine dimensions on the separate rank-seven charts are conditional.

**No ordinary power series with this tangent solves the bundle equation through degree seven at fixed 0111.** The sixth-order rescue in LAW-0147 remains valid. Allowing every second-order correction leaves three complex branches of sixth-order choices, with nine free parameters each at second order. Every one has a nonzero seventh-order obstruction. There is no surviving ordinary mixed jet on which to test degree eight.

This is a mathematical exclusion in a specified model. The argument uses the published resolution and the comparison with a smooth cyclic trace explained below. The original calculation, this adversarial review and the additional internal checks share inputs. [Agent B](https://github.com/prabhatg/no-time-physics/blob/c5245f95e28f30144e9d7dbf5a7a1b6b9a45b014/campaign/agent-b/handoff/review-law-0148-2026-12-14.md) independently checked the algebra and two seventh-order contractions with shared resolution inputs. The trace comparison remains an analytical assumption outside Lean. The linked original ZIP is the frozen release before this clarification. No experimental evidence or physical vacuum is claimed.

[Issue 326](https://github.com/prabhatg/no-time-physics/issues/326) · [Starting calculation](https://github.com/prabhatg/no-time-physics/blob/4aba9ca41543b6acd0d329ca484e3b048f6d17db/campaign/agent-a/studies/LAW-0147/audit/sixth-review.md) · [Earlier fixed-coefficient challenge](https://github.com/prabhatg/no-time-physics/blob/2b23467e6fd993870750a41560f8171a771ba61c/docs/LAW-0147-adversarial-review.md) · [Protocol](plan.md)

## Which conclusions survive?

| Test | Outcome | Scope |
|---|---|---|
| Mixed direction at fixed 0111 | All ordinary lifts fail at degree seven | All compatible lower coefficients, including the previously untested second coefficient |
| Fractional powers of the parameter | Bounded second corrections fail. A stronger analytical argument also excludes earlier fractional corrections | The stronger conclusion uses the additional [local chart comparison](charts/puiseux.md) and needs independent verification |
| Separate directions with seven first-order charged lifts | Two nine-dimensional families survive through degree five | Uses the earlier chart census and factor exchange. Degree six remains open |
| Balanced strict family | Still ten extra pairs | An established example, with no universal lower bound inferred |

The number seven in the obstruction is a power of the deformation parameter. Seven charged lifts refer to a rank on different tangents. The mixed tangent has five first-order lifts. Its six remaining pairs at cubic order cannot be read as the spectrum of an all-orders branch.

```mermaid
flowchart TD
    A["Fixed 0111 and physical quotient"] --> B["Mixed tangent"]
    A --> C["Seven first-order mass lifts"]
    B --> D["15 kernel coordinates"]
    D --> E["13 pass order five"]
    E --> F["Three nine-dimensional sets at order six"]
    F --> G["No ordinary lift through seven"]
    C --> H["Two boundary families through five"]
    H --> I["Sixth-order test open"]
```

## 1. The full second-order search

Use $dA+A^2=0$ in the ordered Čech resolution at fixed 0111. The coefficients $a,b,c,d_4,\ldots$ below are free additions in the chosen splitting. The cochains also contain the negative primitives of lower products. The parameter measures amplitude. It is unrelated to the local clock question.

Take $a=a_{16}+3a_{21}+a_{24}$. The reduced residual starts with $-p+f_4+\cdots$, with $p$ the archived positive cubic. Set $J=Dp(a)$ and let $K$ be the 15-column rational kernel basis. The symmetric $J$ has rank 11. Take $F=Df_4(a)K$, and let $L$ invert the principal image minor, padded with zeros. In these coordinates degree four requires $b=Ky$. Degree five requires

$$
Jc=Fy-Q,\qquad Q=\tfrac12 D^2p(a)[b,b].
$$

The projection $K^T Q$ vanishes identically. The two independent conditions in $K^TFy=0$ are $y_5=-y_4$ and $y_{13}=3y_{14}$. Use the free vector $z=(y_0,y_1,y_2,y_3,y_4,y_6,y_7,y_8,y_9,y_{10},y_{11},y_{12},y_{14})$ and write $y=Nz$, $D=KN$. Every allowed third addition is $c=L(Fy-Q)+K v$.

For the degree-six test first set $v=0$. Varying $v$ adds $K^T Fv$ after projection since $K^TD^2p(a)[K,K]=0$. The two image directions can therefore always be solved. The remaining condition is exactly $G=D^T R_6=0$. A fourth addition cancels the remaining image of $J$. This accounts for all later freedom affecting degree six.

[The cochain engine](tensors.cpp) computes the constant, 13 linear and 91 quadratic coefficients in $z$. It solves and checks the lower equations on full Laurent cochains. The only cubic dependence of the projected sixth residual is the projection of $D^2p(a)[b,LQ]-p(b)$, which [vanishes as a polynomial](data148.py). Higher powers cannot occur by degree. Both placements of the test class agree on the closed sources. All 15 quartic derivative columns also agree with a separately polarized degree-four table. [Raw coefficients](tensors.log) · [Elimination](eliminate.log) · [Checks](checks.log)

## 2. Five active coordinates and a decisive scalar

Put $Y=(y_1,y_2,y_{11},y_{12})^T$, $S=y_1+y_2$, $T=y_{10}$. All other entries of $G$ vanish identically. The four $Y$ entries are $MY+(1,1,0,0)^T T^2$. The $T$ entry is $18+2TS$, where

$$
M=\frac1{275}
\begin{pmatrix}
-549&-276&-148&111\\
-276&-549&148&-111\\
-148&148&-96&72\\
111&-111&72&-54
\end{pmatrix}.
$$

The [exact Gröbner basis](checks.log) gives

$$
y_1=y_2=T^2/3,\qquad 4y_{11}=3y_{12},\qquad 2T^3=-27.
$$

There are eight passive coordinates and the free null direction $(y_{11},y_{12})=(3q,4q)$. There are three distinct choices of $T$ over the complex numbers and one over the reals. No inverse of the singular four-by-four matrix was assumed.

The key step connects this degree-six calculation to degree seven. Define $P$ to be the degree-eight coefficient of the formal Chern–Simons functional on a smooth representative. The [trace comparison](review.md) descends finite jets from the ordered Čech algebra, calibrates the top residue and shows

$$
\nabla_z P=G,\qquad \langle a,R_7\rangle=8P
$$

where the second identity applies on any solution through degree six. The first follows because the varying cochain starts at degree two and curvature starts at six. Later free choices start at degree three and leave this scalar unchanged along the connected space of fifth-order lifts at fixed $b$. For the second identity differentiate in the amplitude along a sixth-order solution. The coefficient of degree seven in that derivative pairs the tangent with the leading curvature. It is important to use a cyclic smooth representative. An intermediate ordered cup trace need not be cyclic.

The gradient fixes $P$ up to a constant. The residue character excludes a constant at degree eight, independently checked in [the phase calculation](euler.py). Therefore

$$
P=18T+\tfrac12Y^T M Y+T^2 S.
$$

At a critical point $Y^T M Y=-T^2 S$ and $TS=-9$. Thus

$$
\boxed{\langle a,R_7\rangle=8P=108T\ne0.}
$$

This is a necessary obstruction over characteristic zero. The new argument uses an auxiliary scalar for deformation theory. It supplies no physical potential selecting a universe. For background see [Joyce and Song, sections 5 and 9](https://arxiv.org/abs/0810.5645) on local critical loci and [Anderson et al.](https://arxiv.org/abs/1107.5076) on bundle holomorphy and complex structure. The specific coefficient identities here require the calculations in this study.

## 3. Attempts to break the conclusion

Let $\theta^3=2$ and use $T=-3\theta^2/2$ for the following tests. The prediction is $-162\theta^2$.

| Challenge | Result | Disposition |
|---|---|---|
| [Original splitting](original.log) | 10 nonzero seventh rows and the predicted pairing | Reproduced |
| [Change the primitive solver](raw.log) | Using the old higher additions unchanged fails at degree six | A change of coordinates must be accounted for |
| [Change of contraction](transport.log) | Hold the entire first two cochains fixed. From order three use last available vertices instead of first. Adding $(18,7,10)$ in slots $(3,5,19)$ to the old fourth addition restores the lift. The raw seventh rows change and the pairing agrees | Compatible continuation in the new splitting |
| [Change all nine free second-order directions](rival-setup.log) | A different sixth-order solution has 24 nonzero seventh rows. Its pairing is identical | [Direct check](rival.log) |
| [Independent weighted Euler argument](review.md) | Uses only selected earlier traces, without the numerical linear block or seventh rows | Same obstruction using shared resolution and scalar comparison |
| [Correlated lower-order models](physical.md) | Two auxiliary potentials agree on every bounded gradient through degree seven. Only one admits a particular singular path. The corresponding 0111 test fails at power 12 of the new parameter | Ordinary exclusion alone cannot settle ramification |
| [Allow an arbitrary offset](solver.log) | An unconstrained scalar offset can defeat the critical-value test | The phase check fixing the constant is necessary |

The new contraction is applied after locking $A_1,A_2$ as full cochains. The new higher additions are selected for compatibility. No equality of all higher gauge coordinates is asserted. Only the first nonzero class is used. The nonsymmetric rival uses a scale factor $12^n\,275^{\lfloor n/4\rfloor}$ through degree seven. The other two use $12^n$. The denominator 275 was needed for the dense rational correction.

## 4. The separate rank-seven question

[Exact chart analysis](charts/README.md) eliminates the dense charts 21-1 and 42-1 at fourth order. The boundary charts 17-1 and 34-1 retain two nine-dimensional affine families through fifth order. For the first, put $x=u_{16}, y=u_{24}, r=u_{12}, v=u_{18}$ with $xyrv\ne0$. Then

$$
u_{21}=3y,\qquad 3yu_{20}=4xv,\qquad u_{10}=-u_8,\qquad u_9=-u_{11}.
$$

The other five free entries are $u_0,u_6,u_8,u_{11},u_{14}$. All unspecified entries vanish. Factor exchange gives the companion. The [sample](charts/sample.log) has $x=y=r=1$, $v=3$, with those five entries zero. It passes through fifth order. Its mass ranks are $(3,2,2)$ at first order.

The [exploratory discriminant argument](bound.md) gives a further conditional upper bound of eight affine dimensions for seventh-order survivors on each family. This uses the regular local scalar comparison. It leaves the exceptional set unevaluated. Neither that bound nor the example establishes a new all-orders vacuum.

## 5. What to challenge next

1. Independently verify the descent to the cyclic trace, especially the constant term, the transfer of free coefficients and the sign of $R_7$. Find any compatible $b$ missed by the 13-coordinate parametrization.
2. On the surviving rank-seven families, compute the sixth-order flat gradients, then the complete discriminant including its constant term. Only candidates passing those tests justify an eighth-order computation.
3. In [LAW-0149](https://github.com/prabhatg/no-time-physics/issues/327), vary the shape and bundle together. The present exclusion assumes fixed 0111. Neither 0111 nor 1110 has been dynamically selected.

## 6. Verification and physical limits

[Formal checks and replay](reproduction.md) · [Physical challenges](physical.md) · [Cross-sector consequences](scope.md)

Lean checks the reduced exclusion from the two Euler equalities, the radial comparison and the nonzero constant. Z3 tests the algebra, null direction, altered premises, chart classification and observable ambiguity. The cochain tensors and the smooth comparison are outside Lean's kernel proof. The [protocol](plan.md) records prior knowledge. This was an internal adversarial review. The manuscript remains on hold.
