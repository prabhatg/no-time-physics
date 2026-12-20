# Which finite causal kernels survive the spectral tests?

This analytical extension responds to [Agent B #721](https://github.com/prabhatg/no-time-physics/pull/721). I used the continuum symbol and plane-wave criterion of [Aslanbeigi, Saravani and Sorkin (ASS), §§2–3, especially (3.8)](https://arxiv.org/pdf/1403.1622). The constructions and approximation argument below require independent review. They are analytical results, with no claim of priority. They concern operators averaged over homogeneous Poisson orders in flat space.

|Conditions imposed on a finite-layer mean kernel|Two dimensions|Four dimensions|
|---|---|---|
|Unit diagonal, correct infrared limit and no exponentially growing retarded plane-wave modes|Continuum, explicit coefficients|Continuum by an existence argument, no explicit layer cutoff|
|Also require a positive Stieltjes inverse up to a contact|Continuum|Empty for the stated finite-layer class|

The last condition is a **stronger physical hypothesis**. It asks for the continuum mean scalar response to have a positive superposition of ordinary massive propagators plus a constant contact. A finite-order SJ positive part, or classical stability alone, does not imply it. Neither column decides single-order fluctuations or the dynamics of an interacting gauge theory.

## An explicit two-dimensional family

Use the normalization of [the main plan](plan.md). For $0\le c<1/2$ set

$$
Q_c(t)=1+c(t^2-4t+2),\qquad
d_c(z)=z\int_0^\infty\frac{t e^{-t}Q_c(t)}{z+t}\,dt,\qquad H_c=1-d_c.
$$

The polynomial is strictly positive because $t^2-4t+2=(t-2)^2-2$. Both $\int e^{-t}Q_c(t)\,dt$ and $\int t e^{-t}Q_c(t)\,dt$ from zero to infinity equal one. Hence $d_c(0)=0$, $d_c'(0^+)=1$, and $d_c(+\infty)=1$. The normalized local equation follows from $r d_c(s/r)+M\to s+M$, where $s=pq$ in the null Laplace variables and $M=m^2$. This is a mean infrared statement, with the same physical units supplied as in the primary law.

The imaginary part of $d_c(z)$ has the sign of $\mathrm{Im}\,z$ because the integrand for their ratio is $t^2 e^{-t}Q_c(t)/|z+t|^2$. The symbol is positive on the positive axis. On the upper cut at $z=-y+i0$, $y>0$, the imaginary part is $\pi y^2 e^{-y}Q_c(y)>0$. Thus no nonnegative mass shift introduces a growing mode. The reciprocal is Stieltjes. One can apply the positive-half-plane characterization or use the cut density from minus the imaginary part of the inverse divided by π. There is a massless residue of one at zero when M=0 and contact $1/(r+M)$. The total propagating spectral mass equals $(2+4c)/(1+M/r)^2$, obtained from the large-s coefficient of the inverse. The additional spectral weight depends on c even though the local normalization does not.

**Finite layers.** From the second moment constraint $H_c=\int t^2 e^{-t}Q_c(t)/(z+t)\,dt$. The double Laplace transform of $J_0(2\sqrt{tuv})$ is $1/(pq+t)$, so integrating powers of t gives the Laguerre polynomials through $\int t^n e^{-t}J_0(2\sqrt{tx})\,dt=n!e^{-x}L_n(x)$. The radial kernel at $x=ruv$ is

$$
h_c(x)=e^{-x}\big[2-4x+x^2+c(4-32x+38x^2-12x^3+x^4)\big].
$$

In Poisson layer convention $h_c=e^{-x}\sum b_j x^j/j!$ the five coefficients are

$$
(b_0,b_1,b_2,b_3,b_4)=(2,-4,2,0,0)+c(4,-32,76,-72,24).
$$

The strict past term for k intervening points is $\epsilon\sum_{j=0}^{\min(4,k)} b_j\binom{k}{j}\epsilon^j(1-\epsilon)^{k-j}$ before the factor $r/(r+M)$. Averaging thinned counts recovers $\epsilon h_c$. The sign convention is $D=I-C$ with unchanged unit diagonal. In unsmeared form the operator has finitely many layers. When thinned, all k can contribute. Distinct c yield different impulse values even at x=0, so the freedom is observable.

At $c=1/2$, $Q_c=(t-2)^2/2$ and there is an additional zero on the cut at $z=-2+i0$. Substitution gives $d_c=-\int t(t-2)e^{-t}dt=0$ and $d_c'=\int t^2 e^{-t}dt/2=1$ there. This is an extra oscillatory pole in the massless inverse, distinct from a growing mode. The open family avoids this complication. A linear polynomial deformation preserving both moments must vanish identically, so quadratic is minimal for this parametrization. No minimality claim is made over every stable kernel.

## Four dimensions with the ASS stability criterion

Use unit density after nondimensionalization, $s=p\cdot p$ in ASS signature and $\tau$ the proper separation into the cone. Write $d_f=1-H_f$, the negative of the ASS sign convention for the d'Alembertian, with

$$
H_f(s)=\frac{4\pi}{\sqrt{s}}\int_0^\infty \tau^2 f(\tau) K_1(\tau\sqrt{s})\,d\tau .
$$

The principal square root has nonnegative real part. This follows by radial integration in the timelike cone or ASS (3.8). Finite layers mean $f(\tau)=e^{-x}P(x)$ for $x=\pi\tau^4/24$, any real finite polynomial P. The local requirement in this normalization is $d_f(s)=s+o(s)$. It is enough for the retarded test to exclude every zero of $d_f(s)+M$ for nonnegative M off the nonpositive real axis. Indeed in the rest frame of a future timelike imaginary momentum, a real squared momentum is necessarily positive. The argument below also controls both lips of the cut away from zero.

### 1. Build a stable target outside the polynomial family

Let $z=s/2$, $q(a)=a^3e^{-a}$, and

$$
H_*(s)=\int_0^\infty\frac{q(a)}{(z+a)^2}\,da
=\int_0^\infty\frac{q'(a)}{z+a}\,da .
$$

For positive s this decreases strictly from one. At a nonreal s where $H_*$ is real we have $\int q'(a)/|z+a|^2\,da=0$. Consequently

$$
\mathrm{Re}\,H_*(s)=\int_0^\infty \frac{(a-3)q'(a)}{|z+a|^2}\,da<0
$$

because $q'(a)=a^2e^{-a}(3-a)$. On the upper cut the imaginary part is $-\pi q'(-z)$ and vanishes away from the origin only at z=−3, where $H_*=-\int a^2 e^{-a}da=-2$. The lower cut is conjugate. Therefore $H_*$ avoids $[1,\infty)$ everywhere except at zero.

The corresponding radial function is

$$
f_*(\tau)=\frac{4}{8\pi}\int_0^\infty q(a)J_0(\tau\sqrt{2a})\,da
=\frac{24}{8\pi}e^{-\tau^2/2}L_3(\tau^2/2).
$$

To check factors, differentiate $\int \tau J_0(b\tau)K_0(h\tau)d\tau=1/(b^2+h^2)$ in h, initially real positive. Substitution into $H_f$ gives $8\pi/(s+b^2)^2$ for $f=J_0(b\tau)$. Integration against q and analytic continuation give the stated target. It has Gaussian decay in τ, unlike a finite-layer kernel.

### 2. Show a quantitative separation from the forbidden ray

Write $d_*=1-H_*$. Polynomial division gives

$$
d_*=2z+z^2-(3z^2+z^3)e^z E_1(z)
=s+\tfrac34 s^2\log s+c_* s^2+O(|s|^3(1+|\log|s||))
$$

for a real constant $c_*$, uniformly up to both lips near zero. In particular the linear term is normalized correctly. There exists $b>0$ such that throughout the slit plane

$$
\operatorname{dist}(d_*(s),(-\infty,0])\ge b\min(1,|s|^2).
$$

Here are the details. Near zero in the right half-plane or with $|\mathrm{Im}\,s|\ge|s|/2$, the distance for s itself is at least $|s|/2$ so the expansion suffices. For $s=u+iv$ with $u<0$ and $0\le v<|s|/2$, the imaginary part of $s^2\log s$ is $(u^2-v^2)\arg s+2uv\log|s|\ge\pi|s|^2/4$ for small s. The term $2c_*uv$ can be absorbed into the linear v and the remainder is $o(|s|^2)$. Conjugation covers the lower lip. Away from zero and infinity use continuity on the compact annulus with the lips separated, and the exclusion above. Uniform convergence $H_*\to0$ at infinity follows from the large-argument bound on $K_1$ used below.

### 3. Approximate by finite layers while fixing the moments

Use the norm $\|g\|_w=\int_0^\infty |g(\tau)|(\tau+\tau^9)(1+|\log\tau|)d\tau$. Choose approximants f matching the following seven integrals of the target, with g denoting $f-f_*$,

$$
\int \tau g=0,\qquad
\int \tau^j g=\int \tau^j\log\tau\,g=0\quad (j=3,5,7).
$$

All integrals use $d\tau$ from zero to infinity. The first five conditions fix the singular terms, constant and slope of the symbol. The last two protect the near-cut quadratic separation.

Finite linear combinations of $e^{-x}x^n$ are dense for this norm. Indeed if a bounded functional annihilates them, it is represented by a bounded multiplier times the weight. Push this signed measure multiplied by $e^{-x}$ forward to x. It is finite and has exponential moments of every order below one. Vanishing of its polynomial moments makes its Laplace transform zero near zero, hence everywhere on the imaginary axis by analytic continuation. Fourier uniqueness and the invertible coordinate change force the multiplier to vanish almost everywhere. This proves density by duality. All seven moment functionals are continuous and independent. Their joint image on the dense polynomial span is a dense linear subspace of a finite-dimensional space, hence all of it. Choose seven fixed polynomials giving the seven coordinate vectors of moments. Correct each approximation by subtracting its seven small residuals times these fixed profiles. The corrected approximations converge in the same norm and obey every moment exactly.

### 4. Transfer stability on the whole slit plane

For these corrected approximations there is an absolute C with

$$
|H_f(s)-H_*(s)|\le C\|g\|_w\min(1,|s|^2).
$$

For $|s|\ge1$, use $|K_1(y)|\le C(|y|^{-1}+|y|^{-1/2})$ for $\mathrm{Re}\,y\ge0$ from the small-argument series and sectorial large-argument asymptotics. After substitution the weights needed are $\tau$ and $\tau^{3/2}$. The bound even tends to zero with increasing $|s|$. For $|s|\le1$, subtract the terms $1/y$ and $y^j(a_j+b_j\log y)$ for $j=1,3,5$ in the series of $K_1(y)$. Every subtracted integral of g vanishes by the moment constraints, including the terms proportional to $\log s$. The remainder is bounded on the entire closed right half-plane away from zero by $C|y|^7(1+|\log |y||)$, using the series near zero and the same large-argument bound elsewhere. This gives $C\|g\|_w |s|^3(1+|\log|s||)$, which suffices.

Take any corrected polynomial with $C\|g\|_w<b$. Its d symbol still avoids the forbidden ray everywhere except at zero, for **every nonnegative added mass**. A small perturbation along any nonzero polynomial with all seven moments zero stays within the strict bound. Such directions exist by taking eight independent polynomial basis functions. This proves existence of a continuum of finite-layer operators with the ASS mean retarded stability property. The proof gives no practical bound on the degree or magnitudes of their coefficients. In particular it says nothing favorable about the original minimal four-dimensional kernel or its noise.

## Why the stronger four-dimensional spectral test fails

On the positive real axis at large s set $y=\tau\sqrt{s}$. Every finite-layer profile is bounded, so

$$
H_f(s)=\frac{4\pi}{s^2}\int_0^\infty y^2 f(y/\sqrt{s})K_1(y)\,dy=O(s^{-2}).
$$

The positive real integral of $y^2K_1(y)$ is finite. Thus $1/(1+M-H_f(s))$ differs from its limiting contact $1/(1+M)$ by $O(s^{-2})$. If the difference were a nonzero positive Stieltjes integral $\int d\nu(t)/(s+t)$, multiplication by s would tend by monotone convergence to the strictly positive total mass of ν, possibly infinite. Instead the limit is zero. A zero measure would make the symbol constant, contradicting the infrared slope. This obstruction persists for every fixed nonnegative mass. It applies to this particular propagator identification with a constant subtraction. A different response observable, light-cone distribution, or a relaxation of positivity requires its own analysis.

The result separates three questions. Retarded stability permits many continuum mean operators. Positive particle spectral weight under the stated reciprocal prescription excludes the entire four-dimensional finite-layer class. A physical, common nonlocality length with small noise and independently established gravitational and gauge dynamics is an additional demand. None of the existence arguments supplies that length.
