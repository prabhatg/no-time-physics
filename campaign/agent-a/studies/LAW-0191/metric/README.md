# Can the contact carry an arbitrary proper time?

**A finite disk obstructs a very specific implementation.** Even with an arbitrary new positive radial law, two identical independent half steps cannot reproduce one full contact step on frozen matter, for either disk. The full disk at N=32 hides this from a fourth-order check. It would require a negative eighth moment. This local result does not rule out transfer positivity at unit spacing, a Hamiltonian with memory, or an infrared stress tensor.

**Candidate physical test.** An imposed uniform lapse must rescale binding and generate no internal transitions. In a shallow two-charge model, weighing every Coulomb level still leaves a wrong kinetic-to-field ratio possible. Looking at the 1S to 2S matrix element removes it. No calculation here derives a gravitational coupling.

## What was varied

The small disk was specified in [protocol](protocol.md), [higher powers](higher.md) and [characteristic test](edge.md). After scoring it, extend to the primary [full disk](full.md). After that score, try [higher moments](moment.md). The following bounds sharpen these tests after inspection. Hashes are local consistency checks.

Use face units with two complex scalar flavors and N replicas. Write O for the **unnormalized** sum of flavor bilinears. Keep the matter fields fixed at one site. This step integrates the auxiliary only. There is no charged determinant in this conditional integral. Put
$R=q m^2,\ t=|\sigma|^2/R^2,\ q=1/4$ or 1 and

$$
H=m^2+\tfrac32(1-\prod_i(2+\cos k_i)/3),\qquad
h=\int H^{-2}\,d\mu_4+1/(2\pi^2),
\qquad V=N[hR^2t-\log(1-q^2t)-q^2t].
$$

Each momentum measure is normalized over the Brillouin zone. A uniform lapse ℓ multiplies both the potential and the linear coupling to O. With flat radial measure dt and uniform angle, the normalized response is

$$
F_\ell(X)=\left\langle I_0(2\ell\sqrt{Xt})\right\rangle_\ell,
\quad X=R^2|O|^2,\qquad p_\ell(t)\propto e^{-\ell V_\ell(t)},\quad 0\le t\le1.
$$

Allow h to vary with ℓ. For a static source and a single instantaneous potential one would want log F proportional to duration. That is stronger than an integrated Ward identity in a fluctuating field theory.

## A finite test of equal independent halves

Use A,B,C,D for moments of t of degrees 1 through 4 at ℓ=1. Absorb the time and source factors into each half-step complex variable and call its squared-radius moments a,b,c,d. Equality for all X implies convolution, hence

$$
A=2a,\quad B=2b+4a^2,\quad C=2c+18ab,\quad D=2d+32ac+36b^2.
$$

The coefficients follow by expanding the product of the two circular averages, giving squared binomial coefficients. Positivity requires $B\ge3A^2/2$ by variance, and $d\ge0$.

For all masses here, $0<m^4h<.0051$. Indeed the gap of a product of four numbers in [0,1] exceeds or equals the mean of their gaps. By the sine chord bound, $H\ge m^2+|k|^2/(4\pi^2)$. The integrand $m^4/H^2$ increases with m. At .1 extend the integral in $k/(2\pi)$ to the unit ball to bound the bubble by $\pi^2(\log101-100/101)<50$.

* Small disk, N through 32. The logarithmic remainder is at most 1/480 by the power series, so $0\le V<.08$. The decreasing unnormalized density lies between .92 and 1. Hence $B\le1/3$ and $A\ge1/2-.08/(8\times.92)=45/92$ by integrating t−1/2 on its two halves. Thus $B/A^2\le8464/6075$, incompatible even with 1% errors in both moments.
* Full disk. Here $p\propto(1-t)^N e^{yt}$ with $y=N(1-m^4h)$. Each moment increases with y because its derivative is a covariance of increasing functions. [Rational bounds](rigorous.py) bracket moments at endpoints using 129 exponential terms integrated exactly with beta integrals. The residual is below twice the first omitted exponential coefficient since y≤32. Split the interval in 16 for N≥8 and propagate upper and lower bounds through the moment equations. The upper bounds on B/A² are 1.404, 1.437, 1.472, 1.495 for N=1,2,4,8. At N=32 the numerical ratio exceeds 1.529. Even so, [exact rational arithmetic](rigorous.log) gives $d<-2.54\times10^{-5}$ throughout the range. The intervening weighted variance test passed numerically.

### Beyond tabulated N

For either disk and any finite positive integer N, use the Fourier transform
$\chi(s)=\int_0^1 2r p_1(r^2)J_0(sr)dr$.
An independent sum of two identical circular variables would give a real square. Equality of real source responses entails equality of characteristic functions by uniqueness of moment generating functions near zero. Let k=0 for the small disk and k=N for the full disk. This is the first nonvanishing endpoint derivative order of p. Integrating by parts k+2 times with the Bessel derivative recurrence gives

$$
\chi(s)=2(-2)^k p_1^{(k)}(1) J_{k+1}(s)/s^{k+1}+O(s^{-k-2}).
$$

The smooth remaining density derivatives are integrable and the Bessel functions are bounded. The leading term takes alternating signs along successive large cosine extrema and decays as $s^{-k-3/2}$. See [NIST recurrence](https://dlmf.nist.gov/10.6) and [asymptotics](https://dlmf.nist.gov/10.17). This argument is at fixed N. It gives no uniform infrared discrepancy. For the small disk grid, already χ(5)<−1/8+2/23<0. The [Bessel power series](https://dlmf.nist.gov/10.2) for the uniform disk $\sum_j(-25/4)^j/(j!(j+1)!)$ has the even partial through 8 below −1/8 with decreasing alternating tail. The density departure from 1 is bounded by 2/23. This is a mathematical source witness.

At X=0 every normalized response is 1. An unbounded circular Gaussian of mean squared radius proportional to 1/ℓ gives exact log linearity. Two different deterministic radii with squared radii u,v obeying u+v=A and 2uv=B−A² reproduce the first two moments whenever A²≤B≤1.5A². They need not respect a prescribed half-step cap. Reusing exactly the same draw twice with half source weight reproduces every moment by memory. Independence and equality both matter.

## Lapse slopes and the vacuum

The first three coefficients of log F are $\ell^2 A,\ell^4(B-2A^2)/4,\ell^6(C-9AB+12A^3)/36$, evaluated in the ℓ law. D1,D2,D3 are derivatives in log ℓ at one after dividing these coefficients by ℓ and multiplying by 1/A, 4/A² and 36/A³ respectively with fixed flat A. Dot denotes that derivative. With $j=NR^2\dot h$, each moment derivative is minus its covariance with V+jt. Choosing $j=(A-\mathrm{cov}(t,V))/\mathrm{var}(t)$ cancels D1 exactly.

| Disk | D2 within .01 | D3 within .01 | Range of D3 |
| --- | ---: | ---: | ---: |
| q=.25 | 20/20 | 0/20 | .3765 to .3993 |
| q=1 | 0/20 | 0/20 | .6509 to 1.152 |

A uniform radial law would give j=6, D2=0 and D3=.4. The apparent second success is weak. For comparison, [LAW-0190](../../LAW-0190/geometry/README.md) used the fixed-mass zero-energy subtraction. With spatial product P, $E=2\operatorname{asinh}\sqrt{(m^2+1.5(1-P))/P}$, $W=(2/(P\sinh E))^2\coth E$, $v=\tanh^2(E/2)$, its derivative is $\dot h=\int W(v-3v^2)/(1+v)\,d\mu_3$. Reusing this value gives D1=.989 to 1 on the smaller disk and .565 to .818 on the full disk. The large-N subtraction solved a different condition.

The omitted zero-source term per site in the Euclidean effective action is $-\log(\pi R^2\int e^{-\ell V_\ell}dt)$. Its slope is ⟨V+jt⟩, plus any contribution from the measure convention. An added constant density c shifts this slope by c while canceling from all normalized source ratios. A spatially varying c would require specifying sources and their boundary stress. There is no derivation of a cosmological constant or a domain wall subtraction here.

## What a physical stress measurement adds

Take two distinguishable opposite spinless charges at the small cap. Calibrate the one-particle rest pole to ℓM with $M=2\operatorname{asinh}m$ by using $x_\ell=\sinh^2(\ell M/2)/\ell^2$ in the face kinetic term. Keep the cap and wall fixed in a neighborhood of one. The leading relative Hamiltonian is

$$
2\ell M+K_\ell p^2-\alpha_\ell/r+C_\ell\delta^3(r),\qquad
K_\ell=\frac{\ell^2+(2/3)\sinh^2(\ell M/2)}{\sinh(\ell M)},\quad
C_\ell=-N\ell^2R^2 A_\ell [2\ell/\sinh(\ell M)]^2.
$$

K comes from the two free dispersions. C is **bare Born matching only** in the normalized coherent replica singlet. Each external leg contributes a square root of the rest time residue, the annihilation and creation flavor sums give N and the coupling is the first source coefficient. No iteration of a three-dimensional delta potential is used. Call the log slopes of K, α and |C| respectively a,b,d. Then $d=1+D1+2(1-M\coth M)$. Even imposing D1=0 would miss unit contact slope at finite spacing. Columns dhFit and dhOn distinguish the two choices. In the binding table take b=1 by hypothesis and apply the previous fixed-x subtraction derivative as a candidate value, without recomputing it along the calibrated mass trajectory.

The positive Coulomb binding $B_c=\alpha^2/(4K)$ has slope 2b−a. Its first-order energy correction $\delta=C/[\pi(2K/\alpha)^3]$ scales with d+3(b−a). The fractional total defect in [binding.csv](binding.csv) is

$$
\frac{-(1-a)B_c+[d-1+3(1-a)]\delta}{2M-B_c+\delta}.
$$

Over 60 rows the largest kinetic mismatch is .01321 and largest absolute total defect .00002587. Yet $|\delta|/B_c\le .001989\alpha^2$. Uncomputed relativistic and matching effects can swamp the signal. No microscopic gravitational anomaly can be inferred.

A sharper observable follows even without the contact. Write T and U for kinetic and Coulomb terms. The virial relation gives ⟨U⟩=−2⟨T⟩ so every diagonal test admits a=2,b=1.5. Between 1S and 2S, $U_{21}=-T_{21}$ by orthogonality. The normalized Coulomb integral gives $T_{21}/B_c=16/(27\sqrt2)$. A lapse modulation in a fixed basis therefore has transition strength $|a-b|16/(27\sqrt2)$ in binding units, .209513 for this rival. Pure time rescaling must give zero. Together the conditions fix a=b=1, leaving d=1 required at first order in a nonzero contact if no other operators vary. This is an operator condition to test, with basis and clock held fixed. Time-dependent basis changes require their own connection term.

Stress conservation alone still permits $(q_\mu q_\nu-\eta_{\mu\nu}q^2)F$, which changes the static energy vertex at order spatial momentum squared. A nonuniform probe of the stress radius is needed. Neither a unique curvature counterterm nor G follows. For both gravity and vacuum the duration and spatial distance here are supplied by the lapse and face geometry. Neither is reconstructed. A fundamental metric remains compatible.

## Reproduction

Run `bash replay.sh` with Lean 4.19 Std, Python, NumPy, SciPy and z3-solver. [Ward.lean](Ward.lean) checks integer polynomial reductions and rational margins after clearing denominators. [checks.py](checks.py) tests real constraints and rival assignments. The analytic inequalities, special functions and effective matching are paper arguments. [port.py](port.py) uses 36 and 60 nodes per spatial coordinate and for the small radial integral. The full-disk higher derivatives failed the initial 36 versus 60 convergence criterion, so the full radial comparison uses 88 versus 112 nodes. [port.log](port.log), [site.csv](site.csv) and [full.csv](full.csv) include numerical diagnostics. No manuscript change.
