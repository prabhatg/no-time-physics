# Two emitted profiles, delayed fields and a finite-time theorem

[Registered tests](orders-plan.md) · [Single-order solver](orders.cpp) · [Independent evaluator](orders.py) · [Trials](orders.dat) · [Results](orders.log)

The new S rule shifts the mean closer to the local target in several tests. **Its combined RMS error is worse than the original J rule in all four high-density settings.** Which kernel gives the smaller mean error depends on the probe. A finite-time mean convergence theorem for the whole class below also explains why measuring such convergence cannot resolve an infinite-delay pole.

## Observer, source and causal propagation

In a flat Poisson cone $0<t<1,\ |\mathbf x|<1-t$ of intensity $\rho=\ell^{-4}$, insert four alternative final probes at the spatial origin and times $1/4,1/2,3/4,1$. The probes do not enter one another's interval counts. Apply the two real pulse profiles $J_p(t,\mathbf x)=h(t)\cos(px_1)$ with $h(t)=\sin^2(4\pi t)$ on $[0,1/4]$ and zero outside, p=0 or 6. The source is prescribed before any reading. All histories share the same sprinkling within the cone. The receiver records the resulting signed field. No interior site or source event is discarded. The causal support, mass, coefficient table, physical density, pulse duration, positions, orientation, phases and receiver times are supplied. Only the propagation step uses the ranks and order. A fundamental metric with matching records is compatible.

For $j=1/(2\pi\sqrt6)$ the matrix entry at $y\prec x$ is $j\ell^2 b_{N(y,x)}$ with open interval count N. The coefficient lists extended by zeros are J=(1), S=(3,−4), D=(2,−2), Q=(3,−7,4). In causal order solve $\psi=J_p-m^2G_0\psi$ then read $\phi=G_0\psi$ at each final probe. The solver uses the population count of intersections of past and future bit sets with early termination above rank three in the final run. Direct intervening-site scans check a subset of ranks on the first order of each density. Causal support ensures a later change cannot affect an earlier sample. Distinct prescriptions never use distinct order draws.

## Independent continuum predictions

The whole relevant past of each receiver is included. Let $\alpha=\pi/24$ and $W(s)=e^{-s}\sum_i b_i s^i/i!$. On an inserted pair of duration u and radial distance r, the mean mark is $W(\alpha\rho(u^2-r^2)^2)$. In the finite chain expansion the inserted chain sites lie outside successive open intervals, and the intervals are pairwise disjoint. After conditioning on the chain sites, independent Poisson counts therefore give exactly the convolution series of the mean strict kernel. Absolute convergence for fixed $\ell>0$ on finite cones follows from bounded weights and the ordered time simplex. Angular integration of the spatial profile gives the time kernel
$$
K_{\ell,p}(u)=4\pi j\sqrt\rho\int_0^u r^2\operatorname{sinc}(pr)\,W(\alpha\rho(u^2-r^2)^2)\,dr,
\qquad \operatorname{sinc}(z)=\sin(z)/z.
$$
The deterministic mean obeys $Y=K_{\ell,p}*(h-m^2Y)$. The local target is the convolution of h with $\sin(\omega u)/\omega$, $\omega^2=p^2+m^2$, using u at zero frequency. The independent Python evaluator integrates the radial kernel with Gauss–Legendre nodes and solves the time Volterra equation by the trapezoid rule. Both endpoint terms vanish. Changing radial nodes from 64 to 96 and time subintervals from 1024 to 2048 changed all final readings by at most $4.5\times10^{-12}$, clearing the registered $10^{-5}$ gate. These are numerical checks, not interval enclosures.

## Finite-time theorem after the tests

The following derivation extends the mode comparison to general smooth sources. Consider the mean zero-mass operator $A_\ell$ on a fixed causal cone up to time T, with $C^1$ sources f extended by zero before time 0. For direction n, define $g(r)=r f(t-u,\mathbf x+r\mathbf n)$ and $r_y=\sqrt{(u^2-\ell^2 y)_+}$. Let brackets denote uniform angular average. Substituting $y=(u^2-r^2)/\ell^2$ gives
$$
(A_\ell f)(t,\mathbf x)=2\pi j\int_0^T du\int_0^\infty W(\alpha y^2)\langle g(r_y)\rangle dy.
$$
The four lists satisfy $2\pi j\int W(\alpha y^2)dy=1$ by the moments of the half Gaussian. Replacing $r_y$ by u gives the ordinary massless retarded cone operator A. Since $0\le u-r_y\le\min(u,\ell^2 y/u)$ and g has bounded radial derivative, integration over $u\le\ell$ then $u>\ell$ gives $A_\ell f-A f=O_T(\ell^2(1+\log(T/\ell)))$ uniformly for bounded $C^1$ sources as $\ell\downarrow0$.

More sharply, $\partial_r g(r)=f(t,\mathbf x)+O(u)$ for $0\le r\le u$. For $u>\ell$ approximate $r_y-u$ by $-\ell^2 y/(2u)$. The absolute error is bounded by $2\ell^4 y^2/u^3$, including $y\ell^2\ge u^2$ by direct comparison. This integrates to $O_T(\ell^2)$ against the absolute weights. The error from the $O(u)$ derivative remainder is also $O_T(\ell^2)$. The $u\le\ell$ region gives $O(\ell^2)$ directly. Thus
$$
(A_\ell-A)f=
-c_b\ell^2\log(T/\ell)\,f+O_T(\ell^2),\qquad
c_b=\pi j\int_0^\infty y\,W(\alpha y^2)dy
=\frac{\pi j}{2\alpha}\sum_i b_i .
$$
The leading coefficient is $+\sqrt6/\pi$ for J, $-\sqrt6/\pi$ for S and zero for D,Q in the convention for $c_b$. In particular an apparent improvement of S need not persist at higher density since this leading term has the same absolute size as J.

For fixed m define $R_\ell=(I+m^2 A_\ell)^{-1}$ and $R=(I+m^2 A)^{-1}$. On bounded sources the time kernel in absolute norm is bounded by $C_b u$ with $C_b=2\pi j\int |W(\alpha y^2)|dy$ independent of $\ell$. The jth iterated convolution of this majorant acting on a unit constant is bounded by $C_b^j T^{2j}/(2j)!$. Both resolvents are uniformly bounded for fixed m,T. R preserves the stated $C^1$ regularity by differentiation of the translated zero-extended source. The exact difference $A_\ell R_\ell-AR=R_\ell(A_\ell-A)R$, followed by $R_\ell-R=-m^2 R_\ell(A_\ell-A)R$, yields
$$
(\mathbb E G_m-G_{m,\mathrm{local}})f
=-c_b\ell^2\log(T/\ell)\,R^2 f+O_{T,m,f}(\ell^2).
$$
Here $\mathbb E G_m$ denotes the expected output map of the sampled equation on prescribed f, and $G_{m,\mathrm{local}}=AR$. A generic delayed massive reading still receives the filtered correction when f itself vanishes at reception. These constants are not uniform in arbitrarily large mT. The result controls neither individual fluctuations nor stability at unbounded delay.

For a massless source separated from the reading by a fixed positive time gap, the contact term vanishes. Taylor expanding $g(\sqrt{u^2-\ell^2 y})$ in $\ell^2y$ at zero gives successive powers $\ell^{2q}$ times the moments $\int y^q W(\alpha y^2)dy$ for spatially smooth sources. On $\ell^2 y\le u^2/2$ the derivatives are bounded by the gap and smoothness. The complementary half-Gaussian tail is smaller than any power. For D and Q the first moment vanishes, and for Q also the second by $3-(3/2)7+(15/8)4=0$. Hence D has at worst fourth-order and Q sixth-order delayed massless **mean** bias for these fixed-gap smooth tests. They can still be noisy on individual orders.

## What the sampled orders actually show

Statistics below use the four-vector of readings. Divide the Euclidean norm of the predicted mean bias, the norm of sample SDs, and the RMS Euclidean error by the norm of the local target vector. CI gives 95% bootstrap intervals on the combined RMS over the 96 independent orders per setting. The two fields, masses and kernels on each order are paired. Last column counts opposite signs to the local target at the last receiver. No entire order had zero emissions. The raw file includes every draw.

|ρ=4096, p,m|Kernel|Predicted bias|SD norm|Combined RMS [CI]|Last sign flips|
|---|---|---:|---:|---:|---:|
|0,0|J|.0813|.127|.149 [.140,.157]|0|
|0,0|S|.0466|.461|.464 [.425,.504]|2|
|0,0|D|.0413|.282|.284 [.262,.307]|0|
|0,0|Q|.0186|.655|.654 [.593,.714]|3|
|0,3|J|.364|.310|.499 [.468,.530]|0|
|0,3|S|.210|1.225|1.243 [1.142,1.350]|40|
|0,3|D|.137|.728|.742 [.680,.806]|26|
|0,3|Q|.0543|1.845|1.849 [1.663,2.045]|41|
|6,0|J|.318|.403|.508 [.482,.533]|1|
|6,0|S|.0924|1.674|1.694 [1.551,1.825]|38|
|6,0|D|.171|1.003|1.022 [.939,1.099]|27|
|6,0|Q|.0718|2.369|2.386 [2.190,2.591]|44|
|6,3|J|.505|.500|.696 [.660,.734]|8|
|6,3|S|.244|2.141|2.198 [2.019,2.385]|53|
|6,3|D|.236|1.253|1.289 [1.188,1.388]|38|
|6,3|Q|.0819|3.030|3.049 [2.805,3.300]|52|

All 48 primary settings across all densities miss the .05 combined target. At the highest density the S/J ratios of sample SD norm are 3.64, 3.95, 4.15 and 4.28 in table group order. The paired bootstrap intervals all exclude one. S clears the forecast of smaller massless homogeneous mean bias at 4096 in the deterministic comparison. The sampled bias norms .0747 versus .0788 are close and do not establish the ranking alone. At 1024 the deterministic ranking reverses (.1256 versus .1228). At 4096 for p=6 and m=3 the S final mean is predicted to be −.00268 whereas the sample mean was +.00423 with SD .03717. Such a sign reversal is possible at this sample size. The largest discrepancy over the 192 primary individual predicted means was 2.97 sample standard errors after rounding up, with no multiplicity adjustment. For this same S setting the empirical 95th percentile of the centered reading norm relative to target is 3.45 and the maximum is 5.13.

These are coarse finite-box trials. The tested $m^2\ell^2$ is .5625, .28125 or .140625 for m=3. They cannot establish small-mass pole locations, laboratory-scale precision or a typical late-time limit.

## Supplemental T rule after the primary comparison

A requested follow-up used the limiting coefficients T=(5,−25,36,−16) on the identical samples. All 64 original outputs per order were byte-identical after the extension. T has the same unit cone moment and the same first two vanishing higher moments as Q. Therefore its fixed-gap massless smooth mean also has at worst sixth-order bias. The following entries are for T only. These use the limiting weights even at m=3. They do not test a finite-mass retuning.

|ρ=4096, p,m|Predicted relative bias|Relative SD|Combined RMS [CI]|Last sign flips|
|---|---:|---:|---:|---:|
|0,0|.01082|2.890|2.882 [2.631,3.127]|35|
|0,3|.03439|12.699|12.813 [11.038,14.618]|53|
|6,0|.05497|9.725|9.759 [8.994,10.526]|57|
|6,3|.08245|23.562|23.486 [20.792,26.029]|44|

All twelve supplemental cases miss 5% combined RMS. At 4096 the predicted homogeneous massive bias is below 5%, yet each of the two massive responses has more than ten times S's SD norm. For p=6,m=3, the centered 95th-percentile error norm relative to the local target reaches 44.09 and the maximum reaches 53.76. No finite-order noise requirement should be inferred from the spectral mean alone.

## Replay

Run `python -B orders.py > orders.log` with NumPy, SciPy and g++ 17 mode on an x86 CPU with POPCNT. The script builds a temporary executable. Rows of orders.dat give density, draw, number of events, number of emissions, then 80 outputs in nested order J,S,D,Q,T then p=0,6 then m=0,3 then increasing reception time. The log includes predicted means, sampled means, SDs and signed discrepancies in sample SE units, each a block of four. C++ random distributions depend on the library. The grid comparison and bootstrap statistics are numerical and share no fitted parameters with the local solution.
