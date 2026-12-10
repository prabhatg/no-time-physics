# What four count comparisons constrain

Write $C(d)=(d+1/d)/2$ for positive stretches. Let $x$ and $y$ be the two axial energy factors. In the supplied hyperbolic model, $a=C(x)$ and $b=C(y)$. For opposite equal first arms, the two cross-pair values of $C$ are $ab+z$ and $ab-z$. The signed term $z$ changes with the relative orientation. Define

$$L=(a^2-1)(b^2-1)-z^2.$$

Two nonzero motions off the same line give $L>0$. A collinear geometry gives $L=0$. The count residual $R$ subtracts the product of axial count $C$ values from the mean of the two cross-pair count $C$ values. It uses no numerical angle, but its interpretation still needs a test of noncollinearity and antipodal preparation.

## Exact algebra

For counts that follow the energy factors directly, $R=0$. For counts that square **each pair's** factor, use $C(d^2)=2C(d)^2-1$ to obtain

$$R=\frac{2(ab+z)^2-1+2(ab-z)^2-1}{2}-(2a^2-1)(2b^2-1)=-2L.$$

At right angles the stretches $17/11,15/8,24/11$ have $C$ values $205/187,289/240,697/528$. The first two multiply to the third. The squared-law residual is exactly $-1270129/6993800$. The distinct trio $11/3,4,33/4$ also obeys the product identity and has larger stretches on each edge. A zero residual alone therefore cannot certify the underlying energy factors.

## General exponent, analytical only

Assume a single power $k=d^\lambda$ on **all** pairs. Take $x,y>1$ and let $p=|\lambda|>0$. For $t\ge 1$ write $F(t)=\cosh(p\operatorname{arcosh}t)$. Then $C(k)=F(C(d))$. For $r>0$,

$$F''(\cosh r)=\frac{p\sinh(pr)}{\sinh^2 r}\left[p\coth(pr)-\coth r\right].$$

The function $q\coth q$ increases for $q>0$ because $\sinh(2q)>2q$. Thus $F$ is strictly convex for $p>1$ and strictly concave for $0<p<1$. At fixed $a,b$, the mean of $F(ab+z)$ and $F(ab-z)$ increases strictly with $|z|$ for the convex case and decreases strictly for the concave case. This follows by subtracting the two first derivatives at positive $z$ and using continuity at the endpoints.

At $|z|=\sqrt{(a^2-1)(b^2-1)}$ the cross arguments are $\cosh(\log x\pm\log y)$. Their transformed mean is exactly $F(a)F(b)$ by the hyperbolic addition identity. Moving into the interior gives $R<0$ for $p>1$ and $R>0$ for $0<p<1$. Exact closure there requires $p=1$ if zero response is excluded. The cases $\lambda=0$ and $\lambda=-1$ both give closure, so separate stretch and directional checks matter. Finite bins containing zero cannot select an exact exponent. Pair-dependent channels need not obey this argument.

## Machine-checked scope

* [Lean 4.14.0 with Std](Transverse.lean) proves the cleared rational identities in namespace `Transverse`. In `linearClosure`, `squareClosure` and `squareNegative`, the integer parameters stand for $a=A/n$, $b=B/n$, $z=Z/n^2$ with a common positive denominator. The squared residual is multiplied by $2n^4$. The theorem `squareResponse` gives the double-angle numerator identity after clearing the denominator of $C(p/q)$. The theorems `nominal` and `alternative` certify the two perpendicular product equalities.
* [Z3 4.13.3](support.smt2) uses exact reals. Queries 1 through 4 exclude counterexamples to the doubling identity, linear closure, squared residual and strict sign. Query 5 supplies a collinear witness. Queries 6 and 7 check the two trios, the ordering of their six stretches and the nominal squared residual.
* Lean's `signRecord` and Z3 query 8 check a separate algebraic fact. Given a nonzero real amplitude $t$ and a two-quantum amplitude $t^2$, changing the latter to $-t^2$ preserves its squared magnitude while reversing the signed coherence with a fixed reference. The amplitude law, reference preparation and contact dynamics are assumptions in this statement.

These checks do not establish the general real-exponent result, ray and detector dynamics, record completeness, physical feasibility of a channel or universality of a clock law.

Run from the study directory and compare with the [expected solver replies](support.expected).

```sh
lean Transverse.lean
z3 support.smt2 | diff -u support.expected -
```
