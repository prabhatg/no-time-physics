# Independent positive-part comparison on the mean null response

[Forecast](soft-plan.md) · [Code](soft.py) · [Scores](soft.log) · [Agent B #729](https://github.com/prabhatg/no-time-physics/pull/729)

**Finding.** At full slab length T=16, both the sharp and smooth states pass the 1% variance gate for all tested modes and both spatially smeared detector pairs. A shorter boundary can select radically different states while leaving all interior commutators unchanged. The smooth construction cures a high-frequency problem of the sharp rule. It does not remove sensitivity to low frequencies, the window or its future extent.

## Preparation before choosing a detector

Start with the **exact mean** causal Klein–Gordon response of the null receiver, with commutator $\Delta=G-G^T$. Use the sign convention of [the independent compression audit](audit.md). For a real time window f supported on $[-T/2,T/2]$, define
$$
 W_f=[i f\Delta f]_+ .
$$
The positive part means taking the positive spectral subspace with its eigenvalues. Multiplication occurs on both arguments before this operation. In the interior with f=1 this gives positivity and $W_f-W_f^T=i\Delta$. Only the dynamics, spacetime volume and window enter. No vacuum covariance or detector list enters the preparation. Choosing f still requires external time, orientation of the slab and knowledge of the dynamics through its future boundary. This is a global state prescription. It supplies neither a local physical preparation nor a state on any particular random order. Independent Poisson sampling at separate receivers alone does not specify a common quantum algebra. Finite-order sampling and the operation of taking the positive part need not commute.

Use the sharp indicator for Sorkin–Johnston (SJ). For the Brum–Fredenhagen (BF) version put $u=2|t|/T$, $w(u)=f(t)^2$ equal to one up to u=1/2 and zero from u=1 onward. In between, with $v=2u-1$, take
$$
 w(u)=\frac1{1+\exp[-1/v+1/(1-v)]}.
$$
Both w and its square root extend smoothly, with flat joins. The identity $w(u)+w(3/2-u)=1$ in the transition gives $\int_0^1 w\,du=3/4$. The same inner region and slab length are used for the two prescriptions.

## Exact rank reduction and a frequency control

For a spatial mode with $\omega=\sqrt{|p|^2+m^2}>0$ the time kernel is $i\sin(\omega(t-s))/\omega$. The nonzero subspace after windowing is spanned by $f\cos\omega t$ and $f\sin\omega t$. These vectors are orthogonal by parity. Their squared norms are proportional to $1+F$ and $1-F$ respectively, where
$$
 F(x)=\frac{\int_0^1 w(u)\cos(xu)\,du}{\int_0^1w(u)\,du},\qquad
 R(x)=\sqrt{(1-F(x))/(1+F(x))},\qquad x=\omega T .
$$
Diagonalizing this two-dimensional imaginary skew matrix gives the real covariance of any interior time test g,
$$
 V_f(g)=
 \frac{R\,|\int g\cos\omega t\,dt|^2+R^{-1}|\int g\sin\omega t\,dt|^2}{2\omega}.
$$
For real g the vacuum benchmark has both multipliers equal to one. For real even and odd profiles, respectively, the ratios are R and its reciprocal whenever the denominator is nonzero. Polarization gives the full symmetric bilinear form. For the even/odd pair its off-diagonal term vanishes, and the remaining imaginary commutator is exact in the interior. Tests annihilating both frequency projections have exactly zero covariance in both states.

For SJ, $F=\sin(x)/x$. For BF, repeated integration by parts gives decay faster than any power at high x because w is constant near zero and flat at one. For each positive mass the relative errors therefore fall at least as $O((mT)^{-1})$ for SJ and $O_N((mT)^{-N})$ for every fixed N for BF, as T tends to infinity. The envelope need not decrease monotonically.

Worst relative error over all real interior profiles with nonzero response at momenta π, 2π and 3π in a periodic box, as percentages, rounded:

|T|m=0 SJ|m=0 BF|m=3 SJ|m=3 BF|
|---:|---:|---:|---:|---:|
|1|0|34.83|24.38|15.30|
|2|0|20.62|8.06|4.02|
|4|0|0|5.90|1.011|
|8|0|0|1.355|.264|
|16|0|0|.895|.0128|
|32|0|0|.505|.000043|
|64|0|0|.360|<.000001|

Only nonzero standing modes are used in the periodic massless control. The exact zero mode on a compact space does not have a normalized oscillator vacuum at zero frequency. The selected massless frequencies are commensurate. At $x=4\pi n$ the BF transition symmetry also cancels F, giving a second source of exact but unrepresentative agreement. At T=1 a direct 192-node weighted commutator matrix and its positive part independently check the reduced even-profile ratios, without using a vacuum matrix to define the state.

## Minkowski infinite-space smearing

Give the detector a unit-integral spatial Gaussian of standard deviation one per Cartesian coordinate. Take $g_e(t)=\exp[-1/(1-(t/.2)^2)]$ on $|t|<.2$, zero elsewhere, and $g_o=t g_e$. In three noncompact spatial dimensions the even variance is
$$
 \int_0^\infty \frac{k^2e^{-k^2}}{4\pi^2\omega}
 \left|\int g_e(t)\cos(\omega t)\,dt\right|^2 R(\omega T)\,dk.
$$
For odd use sine and $1/R$. Here $\omega=\sqrt{k^2+m^2}$. The spatial Gaussian can be obtained as the limit of smooth compact spatial profiles. The following ratios divide each integral by the ordinary free Minkowski vacuum integral:

|m|T|SJ even|SJ odd|BF even|BF odd|
|---:|---:|---:|---:|---:|---:|
|0|1|.26102|3.00700|.19720|3.97933|
|0|8|.98194|1.00349|.95835|1.00131|
|0|16|.99706|1.00097|.99170|1.00052|
|0|64|.99999|1.00006|.99954|1.00000|
|3|1|1.02386|.97377|.76277|1.30702|
|3|4|.98624|1.01833|1.00837|.99015|
|3|8|.99641|1.00527|1.00078|.99917|
|3|16|1.00227|.99840|.99999|1.00002|

The first tested T that keeps both variances within 1% at all subsequent tested scales is 16 for both massless states, 8 for massive SJ and 4 for massive BF. Doubling all quadrature orders changes the ratios by at most $2.74\,10^{-7}$. Momentum above 10 is negligible here. For $x\ge10$, integration by parts and monotonicity give $|F|\le4/(3x)$ for BF and $1/x$ for SJ. Both multipliers are below 2, and each time transform has magnitude below .4. Thus the absolute discarded tail is at most $.32 e^{-100}/(8\pi^2)$. These are numerical scores with analytical tail estimates.

**Infrared qualification.** At zero mass $R(x)\sim c x$ with $c>0$ from the second moment of w. The apparent $1/x$ singularity in the odd multiplier is integrable because the odd transform vanishes linearly. For BF, scaling $x=kT$ and bounding the transform by a constant for the even probe and by a constant times k for the odd one gives absolute errors $O(T^{-2})$ and $O(T^{-4})$ respectively. For SJ, splitting at $kT=2$ and using $O(1/x)$ on the outer range gives the looser $O(T^{-1})$ for these probes. The smooth window improves high-frequency decay without guaranteeing smaller errors for every fixed detector and slab.

## Short distances and the earlier fitted sequence

[Fewster and Verch](https://arxiv.org/abs/1206.1562) show generic failure of the Hadamard property for sharp SJ on ultrastatic slabs and give, among other examples, a massive flat three-torus obstruction. [Brum and Fredenhagen, theorem 3.1.1](https://arxiv.org/pdf/1307.0482#page=12) establish a smooth-cutoff result on static backgrounds under their compact spatial assumptions. For the present noncompact flat mean one can check directly that the interior BF covariance differs smoothly from the ordinary Minkowski vacuum. At large momentum every differentiated difference integral converges due to rapid decay of $R-1$ and $R^{-1}-1$. For the massless infrared the worst product of $k^2/\omega$ with $R^{-1}$ stays bounded, and all spatial or time derivatives supply only additional nonnegative powers. This is the continuum local Hadamard test by smooth comparison with the free vacuum. A small list of numerical probes alone cannot certify it. Neither this proof nor those continuum theorems establish a microscopic state or convergence at finite Poisson intensity. Divergence of an unsmeared point variance alone is not an exclusion criterion for a distributional field.

[LAW-0343's three-port fit](../LAW-0343/ports.md) used the target vacuum and independent finite clusters. Its reported mean added variances .59120, .15605 and .03404 at $2^{10},2^{14},2^{18}$ clusters give an endpoint exponent .5148 for a power-law interpolation. Fixed finite compression with bounded independent draws admits an $O(n^{-1/2})$ mean correction bound there. Extrapolation from each mean with that exponent 1/2 suggests 3.04 to 3.99 million clusters for a 1% mean. The old samples all missed. This interpolation provides no event threshold for SJ, BF or the infinite-valence receiver. The present 1% successes change the time window in an exact mean calculation.

Run **python -B soft.py** with NumPy and SciPy. All lengths, masses, temporal widths and the frame defining the slab are external. These tests admit a fundamental metric giving the same record statistics.
