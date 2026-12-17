# Does a bounded early field remove the unwanted oscillation?

[Protocol](plan.md) · [Endpoint extension](extra.md) · [Code](audit.py) · [Results](audit.log) · [Algebra](Regular.lean) · [Parent](../../LAW-0244/history.md)

**Boundedness can leave one freely adjustable component of the oscillation while forcing the other.** In the test below the forced component alone exceeds the desired incoming amplitude hundreds of times. Changing the earlier trace while keeping its last value and slope, or allowing a finite preparation velocity, defeats this conclusion. I received the regularity question and the author's proposed nonlinear test. This is an independent linear calculation.

## Radiation control

Prescribe flat radiation expansion with x=mt, h=1/(2x) and r=ρ/(3M²m²)=1/(4x²). In the parent's notation take F=δ(x)r, where δ=Θ/ρ. Treat this trace as a first-order source on the zeroth-order background. Formally δ, the regular scalar offset and Y are first order. Changes of friction times Y′ are then second order. The background is **not** an exact solution for nonzero δ. We do not use it as the physical high-temperature equation of state. The trace relation Y=R/(3m²) would require including the metric perturbation. Metric proper time, the cooling calibration, m and the Friedmann scale are supplied. No absolute duration or distance is inferred from event order, and a matching fundamental metric survives.

    Y″+3Y′/(2x)+Y=δ(x)/(4x²).

Write u=x^(−1/4)J_(1/4)(x), v=x^(−1/4)Y_(1/4)(x) using first and second kind Bessel functions. They have Wronskian W=2/(πx^(3/2)). See [definitions](https://dlmf.nist.gov/10.2), [Wronskians](https://dlmf.nist.gov/10.5), [small-argument limits](https://dlmf.nist.gov/10.7) and [asymptotics](https://dlmf.nist.gov/10.17). At each X write (Y,Y′)=A(u,u′)+B(v,v′). With s=ln x the differential equation becomes

    Y_ss + Y_s/2 = δ/4 − x²Y.

The singular homogeneous mode behaves as x^(−1/2). If δ is positive and constant, removing that mode still leaves Y_s→δ/2 and a logarithmically divergent Y. The constant-trace B column in the log is a formal integral only. If δ tends to zero integrably in s, boundedness instead gives Y_s→0 and permits any finite Y(0). One can integrate the right side against 2[1−exp(−(s−t)/2)] from t=−∞ to s, adding Y(0). On a sufficiently early half-line the x²Y term gives a contraction in the sup norm. The remaining initial value varies A alone. Bounded Y and Y_s→0 imply B(0)=0. The determinant equation therefore yields

    B(X) = (π/8) ∫₀ˣ t^(−3/4) J_(1/4)(t) δ(t) dt,

where the upper limit denotes X. In particular imposing bounded Y is weaker than a condition on finite Y′ at the singular end. The latter generally fails for a logarithmically running trace. This mathematical boundary need not be reached by a finite reheating history.

## A nonzero quadrature

Take d=.001, δ=d f with f=[1+max(0,−ln x)/4]^(−2). The logarithm mimics running and its magnitude is a test input. For every X≥2 one obtains B>.05d.

* For X from 2 to 5/2, the interval [1/4,1] alone suffices. There f≥1/2, and the first two terms of the Bessel series after removing C x^(1/4) give the lower bound 1−x²/5. Here C=2^(−1/4)/Γ(5/4)>.84 by log convexity. The integral before multiplying by C on this subinterval exceeds .46. The next lower truncation 1−x²/5+x⁴/90−x⁶/3510 is positive to 5/2. The omitted alternating tail starts positive and decreases. For X≥5/2, integrating this truncation against x^(−1/2) on [1,5/2] adds at least .58 before multiplying by C.
* To bound the oscillatory tail set y=√x J_(1/4)(x), q=1+3/(16x²). Then y″=−qy. The derivative of y²+y′²/q is −q′y′²/q²≥0, and its limit is 2/π. Thus |y′|≤.8√q. On [b,X] with b=5/2, write the tail without d as −∫(x^(−5/4)/q)y″ dx. The weight decreases. One integration by parts bounds the magnitude by 1.6 b^(−5/4)/√q(b)<.51 including both endpoints.
* For the exploratory extension add (D−d)(x/X)^p to δ. Here X=1/(2√r) at the parent's 170 GeV section, D=F/r=.0170122 and p=(4+U/F)D/[2(D−d)]=1.83961. Since d ln x/dN=2 this matches F and F_N=U in the radiation control. The extra term is positive up to b. On the tail its integration-by-parts weight increases because p>5/4. The absolute tail contribution in units of d is at most 1.6√q(b)(D/d−1) X^(−5/4)/q(X)<.15 for X>67. Hence even here B/d≥(π/8)[.84(.46+.58)−.51−.15]>.08. This extension is calibrated separately for the two masses.

## How far from zero?

Use the [numerical sections](section.csv) from the parent Response.i in [inverse.py](../../LAW-0244/inverse.py) with its baseline profile. Compare z=(F+p₀,V₀) and define B₀=det[(u,u′),z]/W. Vary the free regular mode. The smallest Euclidean residual from z divided by k is exactly |B−B₀|W/(k‖(u,u′)‖), the perpendicular distance to a line. This linear diagnostic neglects the Φ powers of the parent's small-field projection. For X≥67 the same Sonin bound gives ‖(u,u′)‖≤.82 X^(−3/4). Using B>.05d and subtracting the entire norm of z gives conservative lower bounds 26 and 74 in the two cases.

| m (meV) | X | Minimum in units of target amplitude | With endpoint match |
|---:|---:|---:|---:|
| 5.43157 | 67.47 | 659.61 | 649.85 |
| 20 | 248.45 | 896.83 | 903.83 |

These are signals entering the electroweak calculation. They include no later evolution. In particular the parent zero-input condition at 170 GeV is expensive under this test, and a fully coupled calculation is needed to assess the importance of backreaction. The first profile does not even match the final thermal trace. Neither profile is a measurement of the anomaly.

## Rivals and checks

A pulse Δδ=da[(x−3)(5−x)]³ on [3,5], zero elsewhere, has a strictly negative B response per positive a. The Bessel factor is negative at both endpoints by its even-index upper truncations after orders four and six respectively (−709/8840 and −1174319/6014736 after removing C x^(1/4)). It has no two zeros there since on a segment between zeros ∫y′²=∫qy², whereas the Dirichlet lower bound is π²/4>max q. Thus it has no zeros there. A positive a cancels B−B₀ exactly for the endpoint-matched traces. Numerically a=11.77 or 11.76. The free A then cancels the other residual. This leaves the final trace and derivative unchanged. An earlier measurement of the trace would test the pulse. Its zero extension is twice continuously differentiable. A finite initial velocity change ΔY′ also shifts B by u ΔY′/W. At x=.01 changing dY/d ln x by about −.00367 cancels B−B₀ for the first 5.43 meV profile. This alternative relinquishes the bounded continuation through x=0.

The independent numerical checks integrate both the Bessel expression and the differential equation in log x. Start at s=−30 and −50 using the early convolution with the x²Y term dropped there. All three free offsets give matching B/d within 10⁻⁷ at X=2,10,100. Results also retain the power-law and null controls. Run `bash replay.sh` or `bash replay.sh --skip-lean`. Eight Lean results verify algebraic parts including the determinant identity, truncated positivity, rational floor arithmetic and projection inequality. Four Z3 exclusions and two witnesses check reduced controls. The Bessel, regularity and integration arguments are analytical. The inherited section conversion and pulse coefficients are numerical, with relative replay tolerance 10⁻⁶ and absolute 2×10⁻¹³.
