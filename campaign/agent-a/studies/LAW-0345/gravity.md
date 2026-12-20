# Does a vacuum inferred from work support a stable geometry?

[Forecast](gravity-plan.md) · [Independent evaluator](gravity.py) · [Results](gravity.log)

**The same matter modes soften a geometric degree of freedom and predict its dynamical mixing with a pair excitation.** Two bare geometries give opposite answers about stability. This independent physical audit received the proposed work formula and ground covariance. It uses its own generator and a separate coupled evolution with no repeated ground-state projection.

## Model and work inference

Take a single classical deformation $g$ with unit inertia, a bare potential $U=kg^2/2+bg^4/4$, and real canonical matter coordinates q with Hamiltonian $(p^T p+q^T K q)/2$. In supplied oscillator units put $\hbar=1$,
$$
K=\operatorname{diag}(1,4)+gD,\qquad
D=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad |g|<2 .
$$
For example, g could represent an off-diagonal deformation mixing two spatial modes. This truncation supplies the geometric coupling. No spacetime metric equation, equivalence principle or Newton constant follows. Time comes from an external drive and Hamiltonian clock, spatial mode support and the conversion of strain into length are external. A fundamental metric matching all records remains possible.

Drive independent copies at clamped g through ports $e_1,e_2,e_1+e_2$. Each oscillator's final excess energy is half the squared modulus of the force transform at its own frequency, by integrating the driven equation for $p+i\omega q$. The transform of $e^{-st}$ on positive times is $1/(s-i\omega)$. Polarization therefore gives the full $R=(s^2 I+K)^{-1}$ from ideal works $u^TRu/2$. All rates here denote a continuum prediction evaluated by numerical quadrature, with unbounded duration and exact gains. A reservoir supplies the force and absorbs reset energy. A clamp at rest sustains stress without moving. Release uses a fresh copy.

The instantaneous ground energy $E=\operatorname{tr}\sqrt K/2$ has gradient and curvature
$$
E'=\tfrac12\operatorname{tr}(XD)=\frac1{2\pi}\int_0^\infty\operatorname{tr}(RD)\,ds,\qquad
E''=-\frac1{2\pi}\int_0^\infty\operatorname{tr}(RDRD)\,ds ,
\qquad X=\tfrac12 K^{-1/2}.
$$
Differentiate the ground eigenvalue equation against its normalized bra for the first equality, integrate each positive mode for X, then differentiate the inverse using $R'=-RDR$. On compact subintervals with gap the derivative is dominated by a constant times $(s^2+\lambda_{\min})^{-2}$ with a uniform positive lower bound on eigenvalues. The trace in the second integral is the squared Frobenius norm of $R^{1/2} D R^{1/2}$. Hence every nonzero **affine** deformation strictly softens the ground energy, including a pure mixing with $[K,D]\ne0$. For nonlinear K add $\operatorname{tr}(XK'')/2$, of unrestricted sign.

In this example $E=\sqrt{5+2\sqrt{4-g^2}}/2$ by squaring the sum of the two positive frequencies. Both first frequency slopes vanish at the origin but $E''(0)=-1/12$. All seven integrations agreed with the two analytic derivatives within $2\times10^{-16}$ absolute. Static equilibrium requires $U'+E'=0$. For $k=1/16$ the origin is unstable, and $b=1/8$ gives local minima at $\pm0.431702432$ with positive stiffness 0.041479636. The rival $b=1/4$ changes the minima to $\pm0.296457864$ while preserving **every** clamped matter work at every g and the full linearized release at zero. A geometry-only term can also change k, which is independently calibrated here. A nonlinear restoring-force measurement would test b. No relaxation or global stability at the boundary is asserted.

## Release without a reset bath

Use a classical coordinate driven by the quantum expectation, $\ddot g=-U'-\langle q_1q_2\rangle$. The symmetrized covariance S of $(q,p)$ evolves by $\dot S=LS+SL^T$ with $L(q,p)=(p,-Kq)$. This closure is exact for the chosen hybrid dynamics with zero means. It omits quantum fluctuations of geometry. Matter energy changes by $\dot g\langle q_1q_2\rangle$, exactly balancing mechanical power. Evaluating the static ground force at every instant would miss the delayed response.

At zero strain $q_1q_2$ connects the vacuum only to one quantum of each species, energy gap 3 and matrix element $1/\sqrt8$ from the normalized oscillator coordinates. To first order its excited amplitude in the frame of the ground phase satisfies $i\dot c=3c+g/\sqrt8$. Thus $y=2\operatorname{Re}c/\sqrt8$ obeys
$$
\ddot y+9y=-3g/4,\qquad \ddot g+kg=-y .
$$
This recovers the static susceptibility $1/12$ and predicts the squared frequencies from $(k-z)(9-z)=3/4$. The sum of roots is positive and their product changes sign at precisely $k=1/12$. This distinguishes the energy curvature from the actual normal frequency.

Prepare $g(0)=10^{-6}$, zero velocity and the **unstrained** vacuum. The generator independently evolves all 16 covariance entries and the geometry. At 301 readings per case through time 30, the maximal error in strain divided by initial strain was $3.43\times10^{-8}$ or smaller. Absolute energy drift was below $2\times10^{-15}$ in these synthetic trials.

|Bare k|Lower squared frequency|Upper squared frequency|Final strain / initial|
|---|---:|---:|---:|
|1/16|−0.020642635|9.083142635|36.88966|
|1/8|0.041282658|9.083717342|0.96618|

Both decoupled controls recovered the bare motion. The upper matter frequency in those controls has zero geometric residue. All four deterministic releases passed. The strongest test is to hold the bare stiffness and mixing independently fixed, then look for both hybrid branches and the onset of instability. A different state, extra excitations or geometric counterterms remain physical alternatives. This finite Hamiltonian experiment supplies no estimate of a cosmological constant.
