# Can a singular branch evade the exclusion?

This is an internal adversarial review. The known mixed example and its claimed obstruction were visible. The countermodels below test the logic of extrapolating from ordinary jets. The additional 0111 check uses the same basis, splitting, product and solver as the main calculation. No new experimental data enter.

## Bounded second coefficients, including fractional powers

Assume the same fixed geometry and quotient, the stated reduced map with zero quadratic part, and a characteristic-zero coefficient field. Write $t=s^m$ for an integer $m>0$. Consider any formal path

$$
x(s)=t a+t^2 b(s),\qquad b(s)\in k[[s]]^{26}.
$$

The following extension only needs the lower-order reductions and the final radial pairing on the sixth-order locus.

1. Treat $b$ first as a variable. Divide the residual by $t^4$. Its term at $t=0$ is $-Jb$. Solve the eleven independent image equations for eleven complementary coordinates of $b$. The same invertible minor works at each recursive step. The solution is a formal series in $t$ with polynomial coefficients in the remaining 15 coordinates.
2. Project to the cokernel and divide once more by $t$. At $t=0$ the map is $K^T F y$, since the projected cubic Hessian vanishes on the kernel. Solve the two independent equations by the same argument. These substitutions remain valid after $t=s^m$ because they only use units. No differentiability of $b$ as a function of $t$ is necessary.
3. In the original scaling the remaining equations take the form $t^6G(z)+t^7H(z)+O(t^8)$, with 13 free coordinates $z$. Choose the tangent pairing as one row, or take its fixed linear combination of the rows. This is possible since the tangent is in the kernel and kills the order-five image. The adjusted order-three kernel coefficient used to cancel the two selected rows contributes only in that image at order six. The key identity is $G_a(z)\equiv 0$ on the full 13-space. Vanishing just at a chosen solution would be insufficient.
4. Substitution of any $z(s)$ forces $G(z(0))=0$. Dividing the tangent row by $t^7$ then forces $H_a(z(0))=0$. This is precisely the ordinary seventh-order test with constant free coordinates $z(0)$ and the recursively determined normal coordinates. A universal nonzero radial witness on that locus excludes every path in this bounded class under the same hypotheses.

See the [additional local comparison](charts/puiseux.md) for a conditional argument beyond this bound. Only a correction **strictly between** $s^m$ and $s^{2m}$ can evade this argument while retaining the leading vector. A change of parameter can absorb a purely longitudinal correction. The phase-space parameter here is a deformation amplitude. It carries no clock interpretation.

## A matched countermodel and a direct rejection

Let $M$ denote the rank-three four-by-four matrix used in the order-six reduction. In a reduced polynomial example use longitudinal variable $x$, $Y=(Y_1,Y_2,Y_{11},Y_{12})$, $H,D,u,v$, eleven $Z$ coordinates and six inert coordinates. Compare

$$
\begin{aligned}
W_0 &= \tfrac12 x^2 Z^T Z+x^3uv+18x^6H+
\tfrac12 x^4 Y^T M Y+x^2(Y_1+Y_2)H^2,\\
W_1 &= W_0-18H Y_{12}^2D^2 .
\end{aligned}
$$

These are auxiliary potentials chosen to match the ranks 11 and 2, the displayed order-six block and the symmetric witness $-162\theta^2$ with $\theta^3=2$. They do not implement the full 0111 complex. With $x=t$ and other entries $O(t^2)$, **both models agree on every gradient row through order seven**. The extra term first affects the gradient at order eight.

For either potential the identity

$$
xW_x-Z^TW_Z-3uW_u-2Y^TW_Y+2DW_D=108x^6H
$$

forces $H=0$ at a critical point with $x\ne0$. Then $(W_0)_H=18x^6$ excludes such a point. In the second model $(W_1)_H=18(x^6-Y_{12}^2D^2)$ instead, and an exact critical arc exists with

$$
x=s^2,\qquad Y=(0,0,3/4,1)s^3,\qquad D=s^3,
$$

and every other variable zero. The chosen vector lies in the nullspace of $M$. This illustrates why a degree-seven exclusion of bounded paths cannot by itself exclude all tangent-cone directions.

**Discriminating check on the actual 0111 equations.** Test the analogous free additions

$$
s^2 a+s^3(3a_{18}/4+a_{20}+a_8-a_{10})+
s^5(a_7-a_9/2+a_{23}).
$$

Keep other free additions zero and solve for negative primitives at every step. The $s^5$ addition compensates the first nontrivial normal response. The [direct check](cusp.cpp) verifies every Laurent coefficient through $s^{11}$. Both placements of the test class give rows 7 and 17 equal to $-8,38$ at $s^{12}$ after removing the scale $6^{12}$. Thus the $5/2,1$ combination is 18, excluding this specific lift. Other choices of intermediate coefficients and other valuations remain open. See [the output](cusp.log).

## Conditional physical consequence

Even a singular branch retaining $a$ would inherit the leading charged ranks $(1,2,2)$ at $s^m$. Each nonzero leading minor remains nonzero over the formal fraction field. For actual masses assume an analytic solution, regular positive kinetic metrics, unbroken supersymmetric trinification and a common weakly coupled window. Invertible normalizations preserve the leading ranks. There are then exactly those counts of masses of order $|s|^m$ in the charged maps under study. Smaller singular values are $O(|s|^{m+1})$. This hierarchy need not lie above confinement or soft breaking at any usable amplitude.

Compare two energy intervals, one above all leading lifts and one below them but above all smaller lifts. Use one-loop coefficients in C,L,R order and $B=(b_L+b_R)/2-b_C$. The upper interval has $(24,30,30)$ and $B=6$. Compare equal-amplitude strict and pure rays against the hypothetical mixed branch.

| Lower interval | Remaining L,Q,Qc pairs | Slopes | Change in $B$ | Color slope drop |
|---|---|---|---:|---:|
| Mixed leading tangent, conditional | 5,2,2 | 12,21,21 | +3 | 12 |
| Strict balanced ray | 4,3,3 | 18,21,21 | −3 | 6 |
| Pure $a_{16}$ control | 6,3,3 | 18,27,27 | +3 | 6 |

A universal additive shift in each interval cancels from $B$. With all three lower slopes measured to absolute error at most $e$, the mixed and strict sets are disjoint for $e<3/2$ even with unknown universal shifts. At equality they can touch, since $B$ can err by $2e$. The pure ray matches the mixed contrast exactly and differs only by a common shift. Calibrating that shift independently separates the two lower spectra for $e<3$. This is an exploratory threshold discriminator. Establishing a vacuum and a hierarchy is essential before making a particle prediction.

[SymPy and Z3](physical.py) check the gradient identities, cusp, slope values and exact error endpoints. [Lean](Ramification.lean) checks the row sum, valuation inequality, coefficient implication, shift invariance and integer-scaled error margin. The formal elimination and physical assumptions are analytical arguments.
