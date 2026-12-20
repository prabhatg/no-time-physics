# One receiver, two emissions and a clock and ruler in 3+1

[Protocol](records-plan.md) · [Independent sampler and reader](records.py) · [All 3,072 records](records.dat) · [Scores](records.log)

A finite receiver can estimate both a timelike interval and a spacelike separation from three disjoint counts in a homogeneous flat Poisson order. Neither equal arrival durations nor a frame for the two emissions is needed. In a curved metric even the full joint law of these three counts and two auxiliary clock counts can be identical at the same physical density. An additional tag separates the specific rival below.

## Records and assumptions

Tag two spacelike emissions A,B and a common timelike reception C. The observer needs the complete tagged record of which events reached C downstream of A only (X), B only (Y), or both (Z). For a split-clock control give it the proper midpoint P of the straight AC path and counts U,V in the disjoint intervals AP,PC. The midpoint requires separate preparation. All are open intervals. Fixed tags are excluded. There is no coordinate, rank, launch timestamp or duration in the delivered data. Perfect access, duplicate suppression, completeness and durable counts are supplied. They are real costs if these counts are implemented as detector records. The causal set alone does not implement such a detector.

Use a constant physical intensity ρ per four-volume, with unit signal speed. Write $N=\rho\pi/24$. In 3+1 flat spacetime an interval of proper duration a has volume $\pi a^4/24$ by integrating the balls at successive sections. The two timelike readings are

$$
\widehat a=\left(\frac{X+Z}{N}\right)^{1/4},\qquad
\widehat a_{\rm split}=(U/N)^{1/4}+(V/N)^{1/4}.
$$

The spatial reading targets the invariant spacelike norm d between A and B. It uses the finite overlap of two past diamonds in C's data. This is a nonlinear combination of the same interval and shared-count information needed to test correlations between finite probes. A weighted source response needs additional access to the weights. Neither the Minkowski form nor the physical intensity is inferred from the counts.

## Overlap determines distance without a midpoint anchor

Set $a=\tau_{AC}$ and $b=\tau_{BC}$, and let η be the rapidity between the two timelike rays ending at C. In past hyperbolic coordinates about C a point has radius r and unit timelike direction v. The volume form is $r^3dr\,dV_{H^3}$. Write u and w for hyperbolic distances from v to the directions of A and B. The null roots of $(A-p)^2=0$ on this ray have radii $ae^{\pm u}$, so belonging to the AC interval means $r<ae^{-u}$. The BC condition is $r<be^{-w}$. Differentiating the hyperbolic cosine law in the polar angle about A's ray gives

$$
dV_{H^3}=\frac{2\pi\sinh u\sinh w}{\sinh\eta}du\,dw,\qquad |u-w|\le\eta\le u+w.
$$

Let $x=u+w$, $y=u-w$, $h=\log(a/b)$, $z=e^{-\eta}$. Spacelike separation means $|h|<\eta$. The fourth power of the allowed radial upper endpoint is $(ab)^2e^{-2x-2|y-h|}$. Radial integration and the Jacobian give the common volume

$$
V_{AB|C}=\frac{\pi (ab)^2}{8\sinh\eta}
\int_{-\eta}^{\eta} e^{-2|y-h|}
\int_{\eta}^{\infty}(\cosh x-\cosh y)e^{-2x}\,dx\,dy.
$$

The inner integral is $z/2+z^3/6-z^2\cosh y/2$. Splitting the y integral at h gives $z/2+z^3/6-2z^2\cosh(h)/3$. Normalize by the geometric mean of the two interval volumes. The resulting overlap fraction and its derivative at fixed h are

$$
q=\frac{z^2(3+z^2-4z\cosh h)}{1-z^2},
\qquad
\frac{dq}{dz}=\frac{2z(3-z^2)(1+z^2-2z\cosh h)}{(1-z^2)^2}.
$$

This is strictly positive on $0<z<e^{-|h|}$, since the last numerator factor equals $zd^2/(ab)$. The image runs from zero to $e^{-2|h|}$ by continuity. Invert once at known a,b,q and compute

$$
d^2=ab\left(z+z^{-1}-2\cosh h\right).
$$

For the ruler only, add 1/2 to each independent disjoint Poisson count to regularize zero overlap. Use $a^4=(X+Z+1)/N$, $b^4=(Y+Z+1)/N$, and $q=(Z+1/2)/\sqrt{(X+Z+1)(Y+Z+1)}$. This always lies inside the range. The code uses 60 bisections. The estimate is prior sensitive when one region is empty. Without regularization a zero shared count gives an unbounded raw distance. Without density calibration, multiplying ρ by 16 halves both clock and ruler values at identical counts. Ratios such as d/a do not need that overall calibration.

## Blinded finite tests

For each geometry and density generate 384 trials using the frozen seed. Sample a full AC diamond and a separate BC diamond, retaining from the latter only points outside AC. This is the Poisson restriction law. Use local rest frames, sampling the time from the nearest tip by the fourth-root rule, a uniform spatial ball on that section, and a Lorentz boost of the other tag. Only projected axial coordinate and transverse radius enter the comparisons. No overlap formula is used to generate the sample. The reader gets the five integer counts and N. Every predicted mean shared count agreed within 1.70 Poisson standard errors. All cases have a=1.

|b, η|True d|d relative RMS at N=256|d relative RMS at N=4096|AC RMS at 4096|Split RMS at 4096|Distance misses above 5% at 4096|
|---|---:|---:|---:|---:|---:|---:|
|1, 1|1.04219|6.45%|1.63% ± .11%|.37%|1.16%|0/384|
|2/3, 1.2|.98477|10.80%|2.85% ± .20%|.39%|1.15%|30/384|
|2/3, .43|.11860|53.28%|16.91% ± 1.11%|.39%|1.04%|321/384|
|1, 4.3|8.46837|32.12%|18.97% ± 1.72%|.39%|1.14%|281/384|

The half-widths are approximate 95% delta-method intervals on the RMS. The first two cases pass the frozen RMS thresholds. In the near-null unequal-duration case the overlap derivative tends to zero at the boundary. At N=4096 the B-only region was empty 46 times. In the last case the true shared count has mean 2.22 and was empty 42 times. The count clock can remain accurate when the distance fails.

## A fixed-density twin of all five counts

Take the first case in the frame in which both emitters lie on the slice t=0 separated by $d=2\sinh(1/2)$, and C lies at their spatial midpoint at $T=\cosh(1/2)$. Use a conformally flat metric $ds^2=\Omega(t)^2(-dt^2+d\mathbf x^2)$. Keep the *same* physical four-density ρ. Define

$$
F(u)=(1-u)^4(1+4u-15u^2),\qquad 0\le u\le1,
$$

extended by zero for larger arguments. Set $\delta=1/8$ and $\Omega^4=1+8F(|t|/\delta)$. The conformal factor to the fourth power is at least .56068. The causal order is unchanged under this transformation. The Poisson intensity with respect to coordinate volume now varies by $\Omega^4$.

On $0<t<\delta$ the two emitter balls of radius t are disjoint, each entirely in the past of C. All of the A ball lies in AP for the original flat midpoint P, because $\delta<T/4-d/8$. The B ball lies outside AC. Thus each affected atom of the joint membership partition has spatial volume proportional to $t^3$, or is unchanged. The exact polynomial identity $\int_0^1 u^3 F(u)du=0$ preserves all atom volumes and the entire joint Poisson count law. The first version keeps the tag P fixed but its midpoint interpretation can shift.

**Stronger post-design control.** Add $8F(|T-t|/\delta)$ to $\Omega^4$. Near C only the shared ball, wholly inside PC, is affected. Its volume is proportional to $(T-t)^3$, so the same integral preserves the full count law. The two slabs are mirror images. The maximizing AC geodesic has constant spatial momentum p with

$$
\frac d2=\int_0^T\frac p{\sqrt{\Omega^2+p^2}}dt,
\qquad \tau_{AC}=\int_0^T\frac{\Omega^2}{\sqrt{\Omega^2+p^2}}dt.
$$

This follows from spatial translation symmetry and strict concavity of proper time in velocity. The symmetric speed and proper-time profiles give exactly the same true proper midpoint tag P as in flat space. The three quadrature orders in the log yield $\tau_{AC}=1.03534701$ instead of 1. At t=0 the intrinsic source-slice length is $\Omega(0)d=\sqrt3\,d$ and the straight spatial segment is also a spacetime geodesic because $\Omega'(0)=0$. This uses the specified slice as the curved-space target. It makes no global uniqueness assumption for spacelike geodesics.

This rival preserves the five count records, **not every order relation among individual events**. Add a marker directly above A in its spatial coordinate at $t=\delta/2$. The subinterval volume changes by a factor $1961/512$ from integrating the two ball sections exactly. At N=4096 its Poisson mean rises from .0625 to .23938. With the additional independently calibrated marker and 384 independent preparations, the equal-prior likelihood-test error is at most $8.43\times10^{-6}$ from the Poisson Bhattacharyya coefficient. This is a conditional discrimination bound. Supplying the new marker already requires a richer apparatus. A fundamental metric giving the original records remains allowed in every sector.

## Replay

Run `python -B records.py > records.log`. Columns in records.dat are case (0 through 3 in table order), N, trial, X, Y, Z, U, V. The script writes every trial and recomputes the estimates, quantiles, empty categories, twin moments and quadratures. The lengths and durations are conditional readings of flat geometry under the density convention. No free-running atomic clock, gravitational coupling or unique metric has been derived.
