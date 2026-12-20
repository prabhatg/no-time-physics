# Does the matter response determine its curvature coupling?

[Independent forecast](bridge-plan.md) · [Generator and test](bridge.py) · [Scores](bridge.log) · [Trial records](bridge.dat) · [Earlier curvature comparison](../LAW-0343/bridge.md)

**A conditional discriminator.** Two spatial modes on each of two round static backgrounds, with two response lags and a bulk event count on each, can recover the dimensionless coefficient ξ in a linear curvature potential. This needs no absolute tick length or calibrated response gain. A single background cannot distinguish mass from curvature coupling. Determining which coefficient was present in the simulated input does not explain why nature should select it.

## Inverse experiment

Take $ds^2=-dt^2+a^2d\Omega_3^2$, fixed during one preparation. The three-sphere has sectional curvature $1/a^2$ by the Gauss equation and the time direction is flat, so $R=6/a^2$. Restricting harmonic homogeneous polynomials of degree $n-1$ on four-dimensional Euclidean space to the unit sphere gives angular Laplacian eigenvalues $-(n^2-1)$ by separating the radial part. Their dimension is $\binom{n+2}{3}-\binom n3=n^2$, removing traces. For a real scalar with kinetic operator $-\Box +m^2+\xi R$ the frequency obeys
$$
\omega_n^2=(n^2-1)/a^2 +m^2+\xi R.
$$
Use an impulse and a linear readout selecting the same normalized mode with positive gain $g_n$. Let the sampling interval h be constant during each run but allowed to change between backgrounds. At lags one and two the output is $G_{j,n}=g_n\sin(j\omega_nh)/\omega_n$. Assume $0<\omega_nh<\pi$ in every resolved channel. Write
$$
p_n=\arccos^2\big[G_{2,n}/(2G_{1,n})\big],\qquad
b^2=(p_n-p_1)/(n^2-1),\qquad u=p_1/b^2 .
$$
Then $b=h/a$ and $u=(ma)^2+6\xi$. The third mode l tests $p_l/b^2-u=l^2-1$. The same two-lag vacuum formula gives $G_{1,n}/(2\sqrt{1-\cos^2(\omega_n h)})=g_n/(2\omega_n)$. The gain disappears in u but survives in absolute covariance. The impulse readings alone allow thermal populations at the same frequencies.

Let C be the total count in a whole spatial slab of width h at homogeneous four-density ρ. In the population equations replace C by its mean $2\pi^2\rho a^3 h$. For backgrounds i=1,2,3 define
$$
z_i=\sqrt{\frac{C_i/b_i}{C_1/b_1}}=\frac{a_i^2}{a_1^2},\quad
s=\frac{u_2-u_1}{z_2-1},\qquad
\hat\xi=\frac{u_1-s}{6},\qquad \delta=u_3-u_1-s(z_3-1).
$$
The relation uses $z_2\ne1$ and a common m, ξ and ρ. Thus $s=(ma_1)^2$ and δ vanishes for the entire linear family. Relative duration is $(b_i/b_1)\sqrt{z_i}$ while relative length is $\sqrt{z_i}$. The evaluator supplies mode identities, background family, uniform h within a run, total-volume access and equal density across runs. The inferred ratios use response records and counts. Absolute h, a and m are degenerate under $(a,h,m,\rho,g)\mapsto(ca,ch,m/c,\rho/c^4,g/c)$. If the density varies by run the z ratio is biased by $\sqrt{\rho_i/\rho_1}$. A fundamental metric with the same records remains allowed. Whole-sphere mode preparation and coverage are strong nonlocal resources.

## Counterexamples and scores

At $a_1=1$ the BD choice $(m^2,\xi)=(1,1/2)$ and the conformal choice $(3,1/6)$ agree in **all** modes and lags. At $a_2=2$ their first three modes differ by as much as .25728 in the selected raw gains. The exact inverse gives $(u_1,u_2,u_3)=(4,7,12)$ with $a_3=3$, hence ξ=.5 and the extra coefficient over conformal coupling is 1/3. A rival adding $F(R)=\gamma(R-R_1)(R-R_2)$ to the potential, $\gamma=.5$ in squared evaluator length units, agrees everywhere on the first two backgrounds. The held-out residual is $a_3^2 F(R_3)=20$ while the within-sphere dispersion test still passes. This three-background test cannot exclude higher powers chosen to vanish on all three.

The stochastic test uses the exact impulse solutions, independent multiplicative Gaussian perturbations of relative SD σ and independent Poisson counts. These are synthetic instrument errors. No order-to-frequency estimator or interacting geometry is assumed to have reached them. The gate requires $|\hat\xi-.5|<.05$ and $|\delta|<.1$. Table ranges are empirical 2.5 and 97.5 percentiles for valid trials. Singular, out-of-band cosine, inverted first two size estimates, nonpositive first lag and missing-count cases fail.

|Modes used|ρ|σ|Valid of 1024|Pass of 1024|Estimated ξ|Held-out δ|
|---|---:|---:|---:|---:|---:|---:|
|1,2|100000|1e−5|1024|791|.49884–.50120|−.163 to .155|
|1,2|100000|1e−3|956|7|.388–.616|−7.06 to 94.65|
|1,2|1000|1e−5|1024|728|.496–.504|−.175 to .194|
|1,2|1000|1e−3|951|5|.392–.611|−6.90 to 111.50|
|1,3 follow-up|100000|1e−5|1024|1016|.49930–.50075|−.0815 to .0715|

The original 95% forecast failed even for the precise settings. At the largest radius the squared-phase gap is only $3(.13/3)^2$. The follow-up held out n=2 and used a gap $8(.13/3)^2$ with fresh noise at the same total mode budget. It passed under the equal-relative-error assumption. Weaker high-mode coupling or aliasing may remove the advantage.

## Independent heat and species check

The spatial heat trace is
$$
K(s)=e^{-s[m^2+(6\xi-1)/a^2]}\sum_{n\ge1}n^2 e^{-sn^2/a^2}.
$$
Differentiate the Gaussian Poisson summation formula to obtain, for $v=s/a^2\to0$,
$$
\frac{K(s)e^{sm^2}(4\pi s)^{3/2}}{2\pi^2a^3}
=e^{-v(6\xi-1)}
\left[1+O(v^{-1}e^{-\pi^2/v})\right].
$$
Direct summation through n=120 passed the 1e−9 ratio test at $v=.04,.02$ and all three radii. For ξ=.5 the normalized values are .923116 and .960789, versus one for ξ=1/6. The first relative heat coefficient is $(1/6-\xi)R$. Integrating the flat Euclidean time momentum adds $(4\pi s)^{-1/2}$ per time length. Consequently the proper-time determinant has a volume divergence and, at ξ=.5, a curvature divergence. Finite bare gravitational couplings and the regulator remain independent. A constant vacuum term or change of the bare Einstein coefficient leaves these matter lag ratios unchanged on prescribed backgrounds.

An extra uncoupled species multiplies the total trace for identical copies while leaving the measured transfer unchanged. Even all resolved X transfers cannot certify the trace of a hidden Y sector. Conversely a separate Y measurement at the same two sizes can test whether the fitted ξ is common to the species, provided the hidden frequencies are resolved below aliasing. An abundance requires a state and history. No dark mass or Newton constant follows from the inverse.

Run **python -B bridge.py > bridge.log**. The data file is five consecutive blocks of 1024 trials in table order. Columns give three exact slab counts, ξ estimate and held-out δ at five significant digits, and status (0 invalid, 1 valid miss, 2 pass). Seeded code regenerates the individual lag perturbations and full precision estimates before rounding.
