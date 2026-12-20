# Restoring the charged cuts, parent and pump together

[Extension design](extension.md) · [Independent calculation](bubble.py) · [Results and complete fitted-source matrices](bubble.log) · [Inherited source coordinates](source.py)

**The branch survives in this approximation. The old visibility fails.** With the original LAW-0358 charged couplings, only **0.01497%** of pump entries convert in the bin. Even though all three exact returns recover the mixed fraction, the .002 absolute readout budget of the primary study is much larger than the entire signal. This is a separate physical test with its own couplings, using the [0358 generator](../LAW-0358/exchange.md). I received the extension, the 0359 source and earlier 0358 results. I used the common matrix V and bin routines and independently implemented the polarization, full scattering matrix and positive-frequency integral.

|Coupling and pump|Leading mixed cut at 4|Summed mixed cut at 4|Mixed among converted, finite bin|Weak work coefficient scaled to 4|Gaussian visibility at 4|
|---|---:|---:|---:|---:|---:|
|Original, pump port absent|.454418|.454710|—|1.739947|.526425|
|Original, port attached|.454418|.454710|.454710|1.739947|.526421|
|Doubled mixed amplitude, port attached|.769139|.769498|.769498|1.739800|.526386|

Here 4 in the last two columns is the drive amplitude, while 4 for the cuts is invariant squared energy. The original leading fraction lies inside the old ideal band [.451653,.457596]. The summed answer adds only repeated self-energy insertions. Agreement is a check at specified parameters, **not** an extension of the old positivity interval through a light cut. The doubled case changes the visibility by under .00004 relative to the loaded original, despite a large change in branching. The two cases differ in other calibrated responses. They are not an exactly matched rival pair.

## Free charged-pair bubble and mass convention

Retain the canonical neutral modes, parent coupling $h=.1$, source row vectors $A_i=(m_j V_{ij})_j$ and prescribed charged masses of the previous exchange study. With $c=\hbar=1$, set $k=e^{-1}(29/945)/h$. The Y couplings to $|L|^2,L^*H+H^*L,|H|^2$ use $k A_1,kt A_2,k A_3$, where $t=1$ or 2. Define $f=k^2(1,2t^2,1)$. The two distinguishable charge orderings give the middle factor of two. No symmetry factor for two identical real particles enters. Use physical charged propagators with tadpoles removed. The only loop retained is their free connected bilinear correlation. Fix the neutral mass counterterm by subtracting this bubble at zero. For ordered squared masses a,b and $d(x)=ax+b(1-x)$,

$$
 \Pi_{ab}(s)=-\frac1{16\pi^2}\int_0^1
 \log\!\left(1-\frac{(s+i0)x(1-x)}{d(x)}\right)dx.
$$

Combining two scalar denominators with x and subtracting the Euclidean loop at zero removes its constant logarithmic divergence. The interval where the logarithm's argument is negative has length $\sqrt{(s-a-b)^2-4ab}/s$ above threshold. Thus the upper-rim imaginary part is this length divided by $16\pi$, with zero below threshold. The subtracted spectral integral converges as $1/u^2$ at fixed s and large squared mass u. Positivity concerns the discontinuity, while $\Pi(-Q^2)\le0$. An additional free local polynomial is excluded by the prescription. At 4 the LL, LH and HH imaginary parts are .01985146, .01205985 and zero.

Write $C=A(\mathrm{diag}(m^2)-sI)^{-1}A^T$ and put $W=\mathrm{diag}(0,f_1\Pi_{LL},f_2\Pi_{LH},f_3\Pi_{HH},0,0)$. With X disconnected define $K=(I-CW)^{-1}C$. This K already contains the charged cuts. Attach the finite pump continuum **only** to X, dropping both direct pair continua from the primary model. Its transform J has semicircle support [0,12], $J(s)=2/(6-s-i\sqrt{s(12-s)})$ on the upper rim and the physical positive continuation below zero. Choose $g_P^2\operatorname{Im}J(4)=.04$ or zero. Then

$$
 \Sigma=h^2 K_{00}+g_P^2J,\qquad b_X=4+\operatorname{Re}\Sigma(4),
 \qquad D=b_X-s-\Sigma,\qquad
 R=K+h^2 K_{:0}K_{0:}/D .
$$

R measures sources on the neutral rows A, keeping direct charged preparation terms separate. Its row labels are external coordinates. The transformed mixed **internal** coupling t does not also rescale the meter. For spacelike arguments negative bubble insertions increase the bare Y stiffness. As $D(0)>0$ and both self energies are increasing there and below, the coupled Euclidean inverse has no tachyonic zero. This tests linear stability. Quartic stabilization, mass renormalization of the charged sector beyond the supplied poles, vertex loops, final-state interactions beyond this separable chain, radiation and secondary decays are outside the calculation.

Retuning fixes a real-axis crossing, not the complex pole. Continuing the upper rim through the two open charged cuts and the pump cut gives $s_\star=3.999899-.040262i$ for the loaded original and $Z_\star=-1/D'(s_\star)=1.00651-.00253i$. The complex residue is not a probability. With the pump off the imaginary part of the pole is about $-2.69\times10^{-6}$. The code integrates the logarithm analytically across the two open cuts using the two roots of its numerator. The low root retains $+i\pi$ and the high root $-i\pi$ in $\log(-r)$ on continuation. The closed HH term uses real-parameter quadrature.

## Which readings are predictable?

The difference of K and its adjoint gives the three partial self-energy cuts
$$
 \gamma_i=h^2|K_{0i}|^2 f_i\operatorname{Im}\Pi_i,
 \qquad \sum_i\gamma_i=h^2\operatorname{Im}K_{00}.
$$
Replacing K by C here gives strict first nonzero order in the bubble coupling. In the summed model the pump conversion probabilities at s are $4g_P^2\operatorname{Im}J(s)\,\gamma_i(s)/|D(s)|^2$. The ratio in the table divides integrated mixed conversions by all integrated conversions, weighted uniformly in s on $[1.98^2,2.02^2]$. This avoids treating a complex residue as a population. The doubled mixed result differs from the historical .76404 benchmark because the underlying vertex is now momentum dependent.

As a separate check invert the full 13-dimensional inverse propagator M before eliminating Y. Its negative imaginary part in this band factors as $UU^T$ with real columns for P, LL and the charge-even mixed channel. The orthogonal mixed combination is dark. The open-channel matrix $I+2iU^TM^{-1}U$ includes direct pair-to-pair exchange. Its symmetry and unitarity and the agreement of its pump column with the partial-cut calculation pass $10^{-11}$ at quadrature points. Integrated deficits $(.000149715,.000081688,.000068127)$ recover .45471049 using the [three-return predictor](predict.py). Even without missing flux, the doubled model's three deficits differ by less than .002 each. An actual .002-meter exclusion fails here. The port can carry a single incident quantum. This scattering experiment is distinct from the infinitesimal classical test below.

For the external normalized source on row 0 use the [0358 exponential protocol](../LAW-0358/bath.md). Write $R_{00}(s)=\int d\rho(u)/(u-s)$ with positive dressed weights. The free bubble and loaded pump have positive imaginary parts in the upper half-plane. Taking the inverse with negative imaginary part of the inverse propagator gives a positive response measure. Equivalently regulate the positive pair continuum and absorb its static shift in the neutral mass matrix before removing the cutoff. The full response falls as $1/s$ up to subleading logarithms. Then the work at quadratic order for drive amplitude $\lambda$ and vacuum contrast curvature are determined by
$$
 W^{(2)}=\lambda^2R_{00}(-4)/8,\qquad
 G=\frac2\pi\int_0^\infty\frac{R_{00}(-v^2)-R_{00}(-4)}{4-v^2}\,dv
 =\int\frac{d\rho(u)}{\sqrt{u}(u+4)} .
$$
The last identity follows by canceling $4-v^2$ and integrating the reciprocal quadratic. This avoids missing an extremely narrow line on the physical axis. At $v=2$ take the continuous limit. The code uses $v=2\tan\theta$ and even quadrature order. The clamped control gives .52783663 for $\exp(-\lambda^2G/4)$ at $\lambda=4$. The loaded value misses that by .001416, beyond .0005. This exponent at finite amplitude assumes a Gaussian surrogate for the common spectral measure. A charged composite force can have higher connected correlations. Only the quadratic coefficients transfer without that extra assumption. The pump port is initially empty here. A driven one-quantum input and the coherent detector are not assumed to coincide with this vacuum.

An exact degeneracy explains the equal work entries. The semicircle gives $J(-4)=\operatorname{Re}J(4)=1/9$. The real-axis mass adjustment cancels pump loading at this one spacelike point. At zero the original $R_{00}$ shifts from 1.002499 to 1.002517 and at −2 from .929799 to .929800. The [log](bubble.log) contains all upper triangles ordered by row.

With fixed coordinate wavevector 2 along x and imposed spatial strain $\mathrm{diag}(1+2\epsilon,1-2\epsilon,1)$, the signed derivative is $8R'(-4)$ if the entire response depends on the invariant s, including the pump kernel. Loaded parent, U(1) and singlet SU(3) projections are +.218979, +.218399 and +.207775. Interchanging axes reverses all signs and a diagonal wavevector gives zero. The test assumes identical covariant deformation of the apparatus and fixed external source strengths. It measures static strain, not an emitted gravitational wave.

[Code](bubble.py) checks 128 versus 256 nodes for the bubble, visibility and bin integrals to absolute $10^{-8}$ and separately checks the three strain orientations by finite differences. This is numerical refinement, not a rigorous error enclosure. The two-body model works in imposed metric units and does not fix the light cone, charge, gravitational coupling, detector gains or local subtraction from event records.
