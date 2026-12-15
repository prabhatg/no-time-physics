# Mean on a fixed smooth test

**CONDITIONAL analytical result.** In flat 3+1 with signature −+++, fix the detector x and a Poisson past of intensity $h^{-4}$. Set $a=x-y$, $b=y-z$. Both are future-directed in this chart. Write $H(a,b)$ for the windowed real trace of $U_{xy}U_{yz}U_{zx}-I$. A smooth compact window in z suffices since both legs are causal and their times add. Extend the smooth integrand off the cones with a compact cutoff equal to one on the relevant compact portion. For this proof the window is fixed, unity near the origin. Only the evaluator uses the metric, density conversion, directions and test connection.

Open intervals on consecutive legs are disjoint. Inserting the endpoints into the Poisson sum leaves all other points Poisson, as follows by shifting the summation index by two in the finite-volume Poisson series. Hence the expectation is exactly
$$
\frac{8}{3h^4}(L_h\otimes L_h)H,\qquad
L_h f=h^{-4}\int_{J^+(0)}e^{-q}(1-9q+8q^2-4q^3/3) f(a)\,d^4a ,
\qquad q=\frac{\pi}{24h^4}(t^2-r^2)^2 .
$$
The interval volume follows by integrating the two three-ball cones of common radius at most half the rest duration. Independence here concerns counts for one inserted chain only.

## Direct distributional calculation

Take $v=t+r$, $w=(t-r)/v$, $c=\pi/24$ and let the bar denote the angular average at $t=v(1+w)/2$, $r=v(1-w)/2$. Mellin inversion on $0<\Re s<1/2$ gives the upward integral divided by $2\pi i$ of

$$
 h^{4s-4} c^{-s}\Gamma(s)(1-2s)(1-s)(1-2s/3)\,
 \frac{\pi}{2}\int_0^\infty\!\int_0^1
 v^{3-4s}w^{-2s}(1-w)^2\bar f\,dw\,dv .
$$

Shift to $\Re s=13/8$, subtracting residues because the closure goes clockwise. To justify the shift, split at $v=1$ and subtract the Taylor polynomial to degree two in each small variable independently on the unit square. The joint remainder is bounded by $C v^3 w^3$ by the mixed integral remainder formula. Terms polynomial in one variable give denominators $4+j-4s$ or $1+k-2s$, with the remainder in the other variable integrable on the new line. The part $v>1$ requires only the w subtraction. These bounds are uniform on fixed compact supports in a finite derivative norm, and the gamma factor decays exponentially up the contour.

The multiplier kills the simple pole at $1/2$. At $5/4$ the linear time jet contributes the continued integral of $(1-w)^2(1+w)$ against $w^{-5/2}$, equal to $-2/3+2-2+2/3=0$. Angular averaging removes the linear spatial jet. At $1$ and $3/2$ only coincident poles survive the multiplier zeros. Their double coefficients in the angular integral including $\pi/2$ are $\pi/16$ times the $v^0 w^1$ and $v^2 w^2$ Taylor coefficients respectively. These are $-2 f(0)$ and $\Box f(0)/4$, the latter from

$$
(1-w)^2\left[(1+w)^2\partial_t^2 f(0)/8+(1-w)^2\Delta f(0)/24\right].
$$

Thus $L_h f=f(0)+h^2\sqrt6\,\Box f(0)/4+O(h^{5/2})$. The bound applies also after differentiating in external parameters. Since $H(a,0)=H(0,b)=0$, replace both $L_h$ by $L_h-\delta_0$ **before** taking the limit. Applying the uniform bounds successively gives $\Box_a\Box_b H(0,0)+O(h^{1/2})$ for the density mean. This excludes surviving remote terms even for two near-null legs with distinct directions. Sharp or scale-dependent windows and rough order data evade this argument.

## Curvature and a rival

With Hermitian generators, $D=d+iA$ and $[D_\mu,D_\nu]=iF_{\mu\nu}$, choose a local gauge making $A(x)=0$. The linear Taylor jet integrated along the triangle gives the oriented antisymmetric derivative times half its parallelogram area. Products of line integrals start at degree four in this gauge. Thus $U_{xy}U_{yz}U_{zx}-I=\pm iF(a,b)/2+O((|a|+|b|)^3)$. The real trace is exactly minus half the squared Hilbert–Schmidt norm of that difference by unitarity. Its degree-four jet is $-\operatorname{tr}(F(a,b)^2)/8$. Two wave operators give $-\operatorname{tr}(F_{\mu\nu}F^{\mu\nu})/2$. This includes the commutator. For constant spatial Pauli generators the ordered-product test gives −8 in SU(2) and in its SU(3) embedding. The Abelian unit electric and magnetic tests give +1 and −1, and a pure gauge gives zero on each triangle.

**REFUTED uniqueness from affine loop calibration.** Change the supplied Abelian mapping to straight transports of $A'_\mu=A_\mu+\lambda\partial^\nu F_{\nu\mu}$. The extra one-form is constant on affine F, preserving every closed phase there. By the Bianchi identity $F'=F+\lambda\Box F$. For $F_{01}=t^2$ near zero, with $A_1=t^3/3$, the rival gives $4\lambda^2$ instead of zero at the detector. Z3 witnesses $\lambda=1$ in evaluator units. It needs an extra length squared and a derivative coupling. This changes the test-to-transport identification, leaving the straight Wilson theorem intact. A second-derivative pulse discriminates these two mappings, while a further $\Box^2 F$ correction could still survive it.
