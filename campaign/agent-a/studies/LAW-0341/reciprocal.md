# Independent physical audit of the source, readout and detector

[Forecast](reciprocal-plan.md) · [Finite realizations and probe calculation](reciprocal.py) · [Results](reciprocal.log). Run `python -B reciprocal.py > reciprocal.log`. The independent input is the smooth four-dimensional [response target of LAW-0340](../LAW-0340/port.md). All numbers use the supplied nonlocality scale as unit length. The local completion below uses an ordinary wave operator in Minkowski space. Substitution of a finite-layer kinetic operator is a separate test at the end.

## Which response can be reciprocal?

Let $A=1+M$ with $M\ge0$, $P=1+s/6$, and

$$
H(s)=\int_0^\infty\frac{a^3e^{-a}}{(s/2+a)^2}\,da,
\qquad R=\frac{1}{A-H}-\frac1A .
$$

A source that couples to a single canonical scalar observable and reads the same observable has Euclidean susceptibility $\langle v,(s+K)^{-1}v\rangle$ for nonnegative self-adjoint mass-squared matrix K. Its leading high-s coefficient is $\|v\|^2/s$. A nonzero vector therefore cannot give R, which behaves as $24/(A^2s^2)$. The same exclusion holds for any nonzero positive Stieltjes measure after subtracting a constant contact. A mixed susceptibility is permitted to have signed spectral weight. Reciprocity means exchanging drive and readout leaves that mixed response unchanged.

**Construction.** Take continuum mass-squared label $t=2a$, measure $d\mu(t)=a^2(3-a)^2e^{-a}dt/3$, vector $b(t)=1$, and multiplication T by t on $L^2(\mu)$. Then

$$
J(s)=\langle b,(s+T)^{-1}b\rangle=P H,
\qquad \int d\mu=4,\quad \int\frac{d\mu}{t}=1,
\quad \int\frac{d\mu}{t^2}=5/6 .
$$

Add a single real scalar y to the field $\phi(t)$, writing $\Psi=(\phi,y)$. Set $\lambda=\sqrt{6/A}$ and

$$
K=\begin{pmatrix}T&-\lambda b\\ -\lambda b^*&6\end{pmatrix},
\qquad X=\langle b,\phi\rangle/A,\qquad Y=\lambda y.
$$

In signature $(+,-,-,-)$ use Lagrangian density $\langle\partial_\alpha\Psi,\partial^\alpha\Psi\rangle/2-\langle\Psi,K\Psi\rangle/2+j_X X+j_Y Y$. The bounded off-diagonal coupling preserves self-adjointness on the domain of T plus the single coordinate. The potential form obeys

$$
\langle\Psi,K\Psi\rangle
=\|T^{1/2}\phi-\lambda T^{-1/2}b\,y\|^2+6(1-1/A)y^2 .
$$

The isolated field has nonnegative energy. Integrating the equations against $\partial_0\Psi$ gives $dE/dt_{\rm lab}=\int (j_X\dot X+j_Y\dot Y)d^3x$ in the absence of boundary flux. A prescribed drive supplies the work. The coupled oscillator below makes one source dynamical. Time evolution and the light cone are supplied here. No causet state or metric follows from this action.

Eliminating the continuum field leaves the Schur complement $S=s+6-\lambda^2 J=(s+6)(1-H/A)$. Direct block inversion gives

$$
\chi(s)=
\begin{pmatrix}P R & R \\ R & 1/[P(A-H)]\end{pmatrix}.
$$

Thus the **repaired response is an identical-port susceptibility** and the old signed R is the reciprocal cross response. Both drive vectors remain fixed when s varies. In a source-free region $X=P(\Box)Y$ by the y equation. Differentiating a retarded response also differentiates its step at coincidence. Algebraically $\chi_{XX}=P^2\chi_{YY}-P/A$ and $\chi_{XY}=P\chi_{YY}-1/A$. Omitting the contacts gives a different susceptibility. The old R itself remains impossible as the identical-port response. For $K_0=T\oplus6$ the finite-rank determinant identity at $s>0$ is

$$
\det\big[I+(K-K_0)(s+K_0)^{-1}\big]=\frac{S}{s+6}=1-H/A .
$$

It follows by the same Schur elimination, without assigning infinite absolute determinants to either bath.

## A hidden line and a normalization test

At $M=0$ the vector $(\lambda T^{-1}b,1)$ is a normalizable massless eigenmode of squared norm 6. Both ports have unit residue, with the same sign. At $M>0$ the form has no zero eigenvector. The continuum still extends to zero. A positive M has not opened a physical mass gap.

A second eigenvector $v_6=(\lambda (T-6)^{-1}b,1)$ exists for every M. Here division is applied only to b as a function of t. The zero of the measure at 6 makes it square integrable and in the domain of T. In fact

$$
\int\frac{d\mu}{t-6}=0,\qquad
\int\frac{d\mu}{(t-6)^2}=1/3 .
$$

Hence $Kv_6=6v_6$, $\|v_6\|^2=1+2/A$, the X component of this state vanishes and the Y spectral weight is **$6/(A+2)$**. This is an embedded eigenvalue. Its cancellation in the continuum requires the zero and the tuning of the bare y mass. Shifting the bare 6 while keeping the same form factor removes the eigenvector at 6. At any other positive t the pole in $\phi$ would be nonintegrable. The detector specific to Y can reveal the line, at angular frequency $\sqrt{6}$ only at zero spatial momentum. A spatially localized detector averages over the dispersion of this mode.

For the continuum of modes away from t=6 the free equation fixes $X=(1-t/6)Y$ in spectral components. Thus the Y measure away from 6 is the X measure divided by $(1-t/6)^2$. Its total there is $6/A-6/(A+2)=12/[A(A+2)]$, including a possible zero atom. X measurements alone leave the line weight undetermined. One could project it out of Y or add any multiple of a new independent field at mass squared 6, preserving the free relation and the two entries involving X. Calibrating the Y norm to $6/A$ and imposing the free relation fixes the missing weight. This calibration is an added requirement.

### Is M a conventional mass shift?

This additional analytical check uses a fixed unit source $v=(b/2,0)$, corresponding to $X_{\rm can}=AX/2$. It removes the M-dependent overall gain of X. Its first two spectral moments are

$$
\langle v,Kv\rangle=10,\qquad \|Kv\|^2=144+24/A.
$$

The first follows from $\int t\,d\mu=40$ and the second from $\int t^2d\mu=576$ and the off-diagonal matrix element. In any common-domain realization $K_M=K_{\rm base}+M B$ with $B\ge0$ and the same fixed source, the first moment would force $Bv=0$ by positivity. The second could then never change. Thus the dependence cannot be obtained by a positive additive mass matrix alone under these hypotheses. Here M changes the mixing. Equivalently in the variables $y/\sqrt A$ and φ the coupling is fixed but the kinetic normalization of the extra mode varies with A.

## Finite systems with both calibrated poles

For ordinary Gauss–Laguerre abscissae and weights $(a_i,w_i)$, replace T by $\operatorname{diag}(2a_i)$ and b by $\sqrt{2/3}\,a_i(3-a_i)\sqrt{w_i}$. The three normalization moments and the two embedded-mode identities reduce to polynomial quadrature of degree at most four after cancellation. For $N\ge3$ they are exact. The dark vector can be written with components $-\lambda a_i\sqrt{w_i/6}$ and final coordinate 1, with no division near a node. The finite checks include the zero mode where present, the embedded line, both source norms, the zero leading cross moment and the next cross moment $-24/A^2$. Matrix solves and eigensums pass the absolute 1e−9 gates.

The continuum response for the numerical comparison uses $z=s/2$ and $1-H=2z+z^2-(3z^2+z^3)e^z E_1(z)$, evaluated separately from the finite diagonalization.

|M|Maximum absolute error at N=3|Maximum at N=128|Y residue at 6|
|---:|---:|---:|---:|
|0|.60295|1.24 × 10⁻⁶|2|
|1|.02159|2.77 × 10⁻⁸|1.5|
|3|.00329|3.79 × 10⁻⁹|1|

The maximum is across all entries and $s=1/4,1,4,16$. These are floating comparisons on the prescribed grid. Finite N gives a rational response, so matching every frequency of the cut with finitely many modes is impossible. Even the static detector below accumulates a larger discrepancy from small momenta in the massless case.

## A dynamical detector with backreaction

Let the detector coordinate d have unit inertia and bare frequency 1. Couple it by a potential $-g d\int f(\mathbf x)X(\mathbf x)d^3x$, with a supplied real rest-frame aperture whose squared Fourier norm induces the radial probability $w(k)dk=4k^2e^{-k^2}dk/\sqrt\pi$. The total energy including this interaction is conserved for constant g. The aperture and its support apparatus break translation and boost invariance. Their recoil must be included for a closed momentum budget. A single rigid distributed aperture is an effective oscillator model. A microscopic implementation would need causal communication across the aperture.

At imaginary frequency squared s let $C(s)=\int_0^\infty w(k)\chi_{XX}(s+k^2)dk$. Eliminating the field with retarded boundary conditions gives detector susceptibility $[1+s-g^2 C(s)]^{-1}$ on that axis. Minimizing the static quadratic form over the field gives the stiffness margin $1-g^2 C(0)$. A negative margin also gives a real growing solution because $C(s)$ decreases on the positive axis and the denominator eventually becomes positive. The energy infimum at zero mass can be approached using a small momentum cutoff. None of the checks needs a normalizable static minimizer there.

The total X spectral weight gives $C(0)\le 8/A^2$. For M=0 the unit massless residue gives $C(0)\ge2$. Therefore g=1/4 is safely below threshold in all cases, and g=1 is unstable for M=0, without numerical integration.

|M|Continuum C(0)|N=128 C(0)|Margin at g=1/4|Detector response at s=1, g=1/4|Margin at g=1|
|---:|---:|---:|---:|---:|---:|
|0|2.507524|2.506953|.843280|.512943|−1.507524|
|1|.2239724|.2239722|.986002|.502381|.776028|
|3|.0458310|.0458310|.997136|.500530|.954169|

The continuum integral truncates at k=12. The omitted contribution is bounded by $(16/(A^2\sqrt\pi))\int_{12}^\infty e^{-k^2}dk$ from the same spectral sum. For finite eigenvalue t the independent integral equals $2[1-\sqrt{\pi(s+t)}\,\mathrm{erfcx}(\sqrt{s+t})]$. The table uses double precision. An algebraic response evaluated at s=1 for the unstable case in the log is not a stationary detector prediction.

## Does replacing the common kinetic operator preserve positivity?

For a finite matrix acting on events and an independent internal mass matrix, replacing s by a common kinetic operator B transfers the Schur algebra wherever the indicated resolvents exist. It does **not** by itself supply a positive-energy quantum evolution. On the mean, if a normalized four-dimensional finite-layer symbol has $B(s)=1+O(s^{-2})$ at large positive physical squared momentum, the canonical response $\chi_{XX}(B(s))$ approaches $\chi_{XX}(1)$ with correction $O(s^{-2})$. The derivative is finite and strictly negative there by positive spectral weight. The same conclusion holds for finite truncations and a positive finite limiting kinetic coefficient.

After constant subtraction the resulting nonconstant function cannot be a positive Stieltjes response in physical squared momentum. Multiplication by s sends the correction to zero, whereas for a positive measure it would tend to the strictly positive total mass or infinity. This obstruction uses the [large-momentum estimate](../LAW-0340/family.md) and a fixed, frequency-independent source. It concerns the composition of mean symbols. Averaging inverses of random orders is a different operation. A local kinetic term left at high momenta, different physical probes, or a weakened spectral condition would change the test. The reciprocal local bath repairs the stated target with its own kinetic operator. It does not establish the same ultraviolet repair for the discrete equation.
