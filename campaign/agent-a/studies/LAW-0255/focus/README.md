# A sufficient return condition and a volume test for pressure

[Plan](plan.md) · [Enclosures](bounds.py) · [Results](bounds.log) · [Lean](Focus.lean) · [Z3](check.py)

In the flat scalar model, coherent data on a large ball can force a second visit to the well. A smooth truncation sharing the entire central germ can disperse without that visit. A separate virial identity shows why even successful local returns are inadequate evidence for radiation.

## A crossing from a supplied Cauchy section

Write t for the delay from the section near z=330. Use z=mI t_J and radii in mI⁻¹, so clocks and lengths are background inputs. Assume smooth solutions of y_tt=Δy+f(y), f=y³(1−y⁴)/4, on the relevant cones. Use a=.03 and b=.0002, independently chosen on a returning branch. This is conditional data. No claim is made that the simulated preparations have these bounds.

Suppose on a ball of radius T the initial field u and its derivative v satisfy

    |u−a| ≤ εa,     |∇u| + |v−b| ≤ εb.

In three space dimensions the free solution is the mean over unit directions n of u(x+tn)+t[n·∇u(x+tn)+v(x+tn)]. Its deviation from a+bt is bounded by ε(a+bt) throughout the contracting cone |x|≤T−t. Kirchhoff's formula adds the integral from 0 to t of (t−s) times the spherical mean of f(y(s)) at radius t−s. Each sampled point stays in the cone.

**Center.** Take ε=.0005, T=100. Integrate A''=f(A) with A(0)=a, A'(0)=b, and

    E''=E [3(A+E)²+7(A+E)⁶]/4,     E(0)=εa, E'(0)=εb.

Throughout the integration A is positive increasing and E is nonnegative increasing. The mean value theorem bounds the nonlinear remainder by that right side with E replaced by the cone sup of |y−A|. Hence |y−A|≤E by positive-kernel integral comparison. For instance the positive part of the excess satisfies a homogeneous Volterra inequality on any bounded subinterval, so it vanishes by Gronwall. At 99, A+E<.837. At 100, A−E>1.015. Thus the first center visit to y=1 occurs strictly between 99 and 100. The argument requires no spherical symmetry of the perturbations.

**Wider tolerance.** Take ε=.05, T=140. Through t=94 bound y between L and U solving the same homogeneous ODE with data multiplied by .95 and 1.05 respectively. On [0,.8], f is increasing. The Kirchhoff comparison therefore applies up to the first exit from this interval. Since L>0 and U(94)<.671 with positive derivatives, no such exit occurs by 94. Suppose there is no visit to y=1 anywhere in the contracting cone through 140. Then y stays positive by the positive free lower bound and f≥0 until a putative first zero. Retain the lower forcing f(L) through 94 only and discard all subsequent forcing in the center integral. This gives

    y(140,0) ≥ L(94)+46L'(94) > .22038 + 46×.01716 > 1.

This contradiction implies a visit somewhere in the cone. It need not be at the center. Extending the monotonicity of f to one would have been invalid.

Arb at 128 and 192 bits encloses the three comparison ODEs by Taylor orders 18 and 22. At every step the code verifies the displacement box Y+[−h,h]F(W) strictly inside W and positive homogeneous velocity throughout W. This bounds the integral curve by continuation, with degree-n remainder bounded by the Taylor coefficient of order n evaluated over W times hⁿ. The PDE implication uses the analytical retarded representation.

## Matching all central derivatives

Take smooth radial initial data (a,b)ψ(r/R) with R=10, ψ=1 on [0,.2], zero past 1, 0≤ψ≤1, |ψ'|≤2. Such a cutoff follows by smoothing a ramp from .25 to .95 over width .04. It agrees exactly with constant data in the inner radius two. Both may be embedded in larger boxes without boundary influence during the test. Their energy outside that inner ball is allowed to differ. The localized example has a zero field exterior, which is a plateau of nonzero potential energy.

For t<R the free amplitude is bounded by H=3a+bR. For t≥R the fractional solid angle subtended on the averaging sphere is at most (1−√(1−R²/t²))/2 ≤ R²/(2t²), from the tangent cap. Thus the free bound is HR/(2t). At t=R and x=0 the cutoff and its derivative vanish on the entire sampled sphere. The radial free bound on r|y| is aR+bR²/2 by the odd extension of ru and rv.

Bootstrap |y|≤M<1 and r|y|≤B. Then |f|≤|y|³/4. The radial Duhamel term for ry has kernel one half over |r−(t−s)|≤ρ≤r+t−s and integrand ρf. Dividing by r, the interval length ≤2r implies a contribution to |y| per ds bounded by BM²/4, also in the limit r→0. Without division by r, integrate min(ρM³,B³/ρ²)/8 over all ρ, splitting at B/M. The bound is 3MB²/16.

Starting at D=0 and B=aR+bR²/2, enclose the two cumulative errors by unit time slices. For free bound h on a slice, choose caps D*,B* with M=h+D* satisfying

    D+ (B*) M²/4 < D*,    B+3M(B*)²/16 < B*,

where B* denotes the cap in both right-hand increments. The code checks these strict inequalities before advancing to the upper endpoints of the left sides. It verifies M<.13 throughout all 175 units. This excludes even one visit to the well in that interval. The difference from the broad case is a direct failure of a criterion based only on local energy or central derivatives. No lifetime after 175 is inferred.

## Exploratory virial test

This extension was added after the focusing calculation. For p=y_t, including an optional scalar damping −gp, write Θ=4(1−y⁴)²−32p²+32|∇y|² for energy minus the spatial stress trace in plateau units. Direct substitution gives

    4−Θ = 4y⁸ + 32 [∂t(yp) − div(y∇y) + gyp].

The leading quartic term cancels. Boundary terms matter in a finite patch. In a periodic volume averaged over space and time define P=16〈p²〉, G=16〈|∇y|²〉, M=〈y⁴〉, N=〈y⁸〉 and D=16[Δ〈yp〉_space/Δt + 〈gyp〉]. Then

    P−G+4(M−N)=D,     〈Θ〉=4−4N−2D,
    〈energy〉=1+2G+5N−6M+D.

Assume scalar energy average one and D=0, for example undamped evolution with matched endpoints. Neglecting a nonzero endpoint is not justified by a few crossings. Then M≥5N/6. The average isotropic pressure is (4N−3)/3. Put X=y⁴, c=1/16, F=the spacetime fraction with |y|>.5. For M>c, Cauchy applied to (X−c) on X>c gives

    (M−c)² ≤ F (N−2cM+c²).

Nonnegative pressure requires N≥3/4, forcing **F≥81/173**. Radiation pressure at unit energy requires N=1, forcing **F≥1369/2073**. The bound follows by lowering M to 5N/6 and noting that (5N/6−c)²/(N−2c×5N/6+c²) increases for N≥3/4. Z3 checks both exclusions and a saturating relaxed moment witness. Such a moment witness need not solve the PDE. The fractions concern all spacetime samples, not just centers or well crossings. The bounds exclude sparse occupation as a complete explanation of the average pressure under these assumptions. They do not imply equilibration at any occupation and do not apply to the total pressure of a scalar plus an independent radiative bath.

Run bash replay.sh or bash replay.sh --skip-lean. Sixteen Lean results verify the algebraic implications including the virial identity. Seven UNSAT and three SAT checks cover finite inequalities and countermodels. The differential comparisons, Cauchy argument and three-dimensional Green function are analytical. No experimental or statistical fit.
