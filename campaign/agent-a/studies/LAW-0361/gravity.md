# What the order fixes about gravity

[Supplement responding to B #763](gravityplan.md) · [Main calculation](gravity.py) · [Numerical and interval outputs](gravity.log) · [Independent moment enclosure](moment.md) · [Path implementation](links.md) · [Alternative](transfer.log)

**Result.** A definite dimensionless Einstein coefficient can be computed in one continuum completion. It fails as a prediction of the bare order. In particular, for a positive scalar spectral representation with a nonzero massless pole and only a constant contact, the normalized log determinant cannot have the required finite individual Einstein moment. This obstruction also applies to otherwise stable replacement operators with those properties. It does not rule out all forms of induced gravity.

## From a measured layer to a spectral function

Take four dimensions, retarded causal precedence and flat Lorentzian signature −+++. Write $L$ for the nonlocality length, $\ell=\rho^{-1/4}$ for the point spacing and $z=L^2 k_E^2$ on the positive Euclidean axis. Set $a=4/\sqrt6$, $c_4=\pi/24$. The same four signed layer weights measured by the [detector](instrument.md) give
$$
 H(v)=1-9v+8v^2-4v^3/3,\qquad
 J(z)={4\pi\over\sqrt z}\int_0^\infty dr\,r^2 K_1(\sqrt z r)e^{-c_4r^4}H(c_4r^4).
$$
Here r is proper separation divided by L. With the [Benincasa–Dowker convention](https://arxiv.org/pdf/1001.2725) and [Aslanbeigi, Saravani and Sorkin, Eq. 2.14](https://arxiv.org/pdf/1403.1622), the signed symbol is $-F(z)/L^2$, $F=a(1-J)$. Poisson averaging thinned layer counts produces the polynomial divided by the exponential. The Bessel transform requires the whole continuum of source positions. An instrument measuring one interval does not yet realize that integral.

**Positive form derived here.** Let $y=r^2$, $D=y\partial_y$, and $v=c_4 y^2$. Acting on $e^{-v}$ with $(D+1)(D+2)(D+3)/6$ gives $e^{-v}H(v)$. Replace $K_1(x)$ by $x^{-1}\int_0^\infty e^{-t-x^2/(4t)}dt$. Transfer the three derivatives to $e^{-zy/(4t)}$ under dy. They supply $(zy/(4t))^3/6$ since $D^*=-D-1$. Boundary terms vanish for positive z and t. Integrating t gives
$$
 J(z)=\frac{\pi z}{24}\int_0^\infty y^2 e^{-c_4y^2} K_2(\sqrt{zy})dy
     =E[e^{-zT}],\quad T=Y/(4U),\quad
 Y=\sqrt{V/c_4},\quad V\sim\mathrm{Exp}(1),\quad U\sim\mathrm{Gamma}(2,1)
$$
with independent V,U. This T is an integration variable, not elapsed time. The signed Bessel formula and the positive expectation agree numerically at .1, 1 and 10. The independent [Arb bounds](moment.log) give $F(1)$ in [.561276235,.561280024].

Since $ET=\sqrt6/4=1/a$ and $ET^{3/2}<\infty$, integrating $0\le 1-e^{-u}\le\sqrt u$ gives
$$
 1-\tfrac23 a E[T^{3/2}]\sqrt z\le F(z)/z\le 1 .
$$
Thus the signed symbol tends to $-k_E^2$ at low momentum. [Lean](Transport.lean) proves this limit from the displayed squeeze, with the integral and moment identities established here on paper. The density of Y is $2c_4 y e^{-c_4y^2}$. Replacing the last exponential by one gives $J\le 8\pi/z^2$ since $E U^2=6$. Rescaling y by z gives equality asymptotically by dominated convergence. Thus the kinetic symbol saturates, leaving a contact in the inverse.

## Which determinant is being computed?

A finite retarded matrix on a topologically sorted order is triangular. With constant diagonal d its determinant is $d^N$ regardless of the strict past entries. Its inverse can propagate signals, yet this determinant generates no variable bulk curvature at fixed N. Taking an ensemble symbol, continuing to Euclidean momenta, then taking a logarithm is a different operation.

For the latter prescription assume a smooth four-dimensional Riemannian background, negligible boundary terms, small curvature and derivative expansion. For each Laplace-type $D=-\nabla^2+E+m^2$ choose
$$
 \Gamma=\tfrac12\operatorname{Str}\log[F(L^2D)/a].
$$
The choice of reference a removes the constant high-frequency value before tracing. The unnormalized log has a divergent trace of the identity in a continuum mode count. A field measure and a prescription for contact terms are essential. Fixed total four-volume removes variation of a constant volume term, as in [0353](../LAW-0353/volume.md), leaving an integration constant Λ. It does not justify replacing a background-dependent measure or removing arbitrary curvature terms.

For $W=\log(a/F)$ the first heat coefficients give
$$
 \Gamma_R=-\frac1{192\pi^2 L^2}\sum_i C_i M_i\int\sqrt g\,R,\qquad
 M_i=\int_{m_i^2 L^2}^\infty W(z)\,dz .
$$
This uses the Laplace heat trace with signed coefficient $C_i/6$ multiplying R. For BD, $W=\sum_{j\ge1}J^j/j$ is a positive Laplace mixture, so the moment follows also by integrating the exponential at each proper time. The bulk volume moment $\int z W dz$ diverges logarithmically even after contact removal. One may separate it before taking the finite bulk R coefficient by imposing the fixed-volume variation. This is a formal leading derivative coefficient, without a construction of the full renormalized nonlocal gravity theory. See the [0352 derivation and sources](../LAW-0352/spectrum.md) and [Solodukhin on contact terms](https://arxiv.org/abs/1502.03758).

|Species|Signed heat weight C|Contribution to $L^2/\ell_P^2$ in the massless prescription|
|---|---:|---:|
|Real scalar, $E=\xi R$|$1-6\xi$|$(1-6\xi)M/(12\pi)$|
|Weyl, squared operator with $E=R/4$|$-6(2/6-2/4)=1$|$M/(12\pi)$|
|Gauge vector, Feynman gauge, complex ghost pair|$6(4/6-1-2/6)=-4$|$-M/(3\pi)$|

These are the stipulated spin completions including the measure for ghosts. Scalar propagation on a flat order alone does not derive the spin, gauge-fixing or BRST completion. Even the geometric scalar operator tends to $\Box-R/2$ under its usual curved approximation. Taking $\xi=0$ therefore costs a choice of completion or compensation. Applying $\xi=1/2$ identically to the scalar multiplets instead makes all three totals below negative.

**Enclosures.** From $W\sim\log(a/z)$ at zero and $W\sim8\pi/z^2$ at infinity the Einstein moment exists. The [independent calculation](moment.md) encloses $M_{BD}$ in **[6.830807869, 6.831372182]**. Direct positive Gauss integration at 240, 480 and 960 nodes per dimension gives 6.83130187. As a separate analytical screen, Jensen on independent positive T sums gives
$$
 a\zeta(2)\le M=\sum_{j\ge1}\frac1j E[(T_1+\dots+T_j)^{-1}]\le E[1/T]\zeta(2)
$$
by convexity and the harmonic-arithmetic inequality. This M replaces the old first moment in the curvature coefficient. It is outside the normalized [0352](../LAW-0352/spectrum.md) cutoff class with finite fixed volume moment. Applying that class's bound $A_1\le1$ here would be wrong. For $x=m^2L^2\le10^{-6}$, concavity and $F(.1)>.088$ imply $M-M_i\le x[1+\log(a/(.88 x))]\le.000015434$. Multiply by **absolute** weights when summing errors. Near a cancellation the massless sign need not survive.

## Predicted coupling and a held-out response

Match to $-\int\sqrt g R/(16\pi\ell_P^2)$ in the dimensionless action. Then
$$
 g_*={G\hbar\over c^3\ell^2}=\frac{12\pi}{\sum_i C_iM_i}(L/\ell)^2,\qquad
 \ell/\ell_P=1/\sqrt{g_*}.
$$
The Standard Model with n extra singlet Weyls has $C=1+n-24\xi$. The [MSSM convention](../LAW-0353/soft.md) has 98 real scalars, 61 Weyls and 12 vectors, giving $111-588\xi$. The quark and gluon subtotal is $36-4(8)=4$. Here are outward-rounded **conditional** massless intervals at L=ℓ. The second model is defined below.

|Content|ξ|BD g*|BD ℓ/ℓP|Rational g*|Rational ℓ/ℓP|
|---|---:|---:|---:|---:|---:|
|SM|0|5.51852–5.51899|.42566–.42569|8.32647–8.32648|.34655–.34656|
|SM + 3|0|1.37963–1.37975|.85133–.85138|2.08161–2.08162|.69310–.69311|
|SM + 3|1/6|undefined|—|undefined|—|
|SM + 4|1/6|5.51852–5.51899|.42566–.42569|8.32647–8.32648|.34655–.34656|
|MSSM|0|.049716–.049721|4.48468–4.48488|.075013–.075014|3.65115–3.65116|
|MSSM|1/6|.42450–.42454|1.53476–1.53483|.64049–.64050|1.24951–1.24952|

SM alone changes sign through zero at 1/24. SM + 3 vanishes at 1/6. A fourth light Weyl keeps it positive over the full interval but supplies neither stability nor a relic abundance. [Z3](gates.log) checks the thresholds. The [log](gravity.log) labels ξ by its denominator, with 0 denoting minimal coupling.

**Second observable, fixed before evaluation.** With three extra Weyls at ξ=0 and the given determinant, impose $k_E\ell_P=1$. The source-normalized inverse scalar response relative to a local massless scalar is $F(z)/z$ at $z=CM/(12\pi)$. The L dependence cancels in this particular ratio. BD gives **.6227014–.6239746** from a separate monotone Arb sum. The rational case gives **.8158776–.8158777**. Both require a calibrated off-shell source with no added contact interaction. A massless on-shell speed measurement cannot make this comparison.

The spacing test fails. Holding spacing fixed and doubling L multiplies g* by **four**, outside the 1% gate. More seriously, at identical flat F take a scalar operator $F(L^2D)+\alpha L^2 R F'(L^2D)$ with symmetric ordering. To first order in constant curvature this just shifts ξ by α and changes C by $-6\alpha$ per real scalar. No flat response, layer clock or passive transfer fixes α. A fixed-volume constraint cannot remove this ambiguity.

## Stability and a general obstruction

[Aslanbeigi et al., Sec. 3.2](https://arxiv.org/pdf/1403.1622) found two unstable zeros in minimal 4D and reported no stable 4D finite-layer choice in their search. [Belenchia et al.](https://arxiv.org/abs/1411.6513) discuss a different pole prescription and a positivity problem. The Euclidean integral above makes no claim of a stable Wick rotation. Use instead an explicitly solvable generalized **path** operator, outside that finite-layer family, as a controlled alternative:
$$
 F_2=a[1-(1+z/(2a))^{-2}],\qquad
 1/F_2=1/a+1/z-1/(z+4a).
$$
Both free propagation poles have real nonnegative squared mass, so no exponentially growing free pole is required in the rational continuum. But the massive residue is negative. Integrating $2\log(z+2a)-\log z-\log(z+4a)$ gives $M_2=4a\log2$. Even this free-pole stability fails for the proposed finite-density [causal path implementation](links.md) at L=ℓ. An interval calculation isolates a growing pole near $1.01398783+1.52696938i$ in the dimensionless Laplace variable of the infinite-volume mean. A two-interior-point counterexample shows why a path sum and a layer count are distinct. No stable, positive, finite-moment 4D layer operator has been assumed by fiat.

**General bound.** Suppose a physical scalar's Euclidean two-point function has constant contact $1/a>0$, unit massless residue and a nonnegative Källén–Lehmann remainder. Then $G_E=1/F\ge1/a+1/z$. Thus
$$
 W=\log(aG_E)\ge\log(1+a/z)\ge a/(a+z).
$$
The last function has divergent integral. Even a nonzero positive spectral weight in a bounded mass range suffices by the same comparison with a shifted denominator. The stable positive control $F_1=az/(a+z)$ attains the first inequality and fails finiteness. The BD moment is finite only because at least one hypothesis must fail. This proof is about a physical scalar, a fixed contact subtraction, and an **individual** moment. It is not a restriction on all gauges or all nonlocal effective theories.

### An exploratory escape by cancellation between species

Allow two different positive contact scales $b_s,b_v$ in $F_1$. Use the SM + 3 weights +52 for scalars and Weyls at ξ=0, −48 for vectors and ghosts. The leading divergence cancels precisely when $b_v/b_s=13/12$. A common simultaneous upper limit gives the exact signed moment
$$
 M_{net}=52 b_s\log(13/12).
$$
The [test](transfer.py) varies $b_s$ and reproduces this limit numerically. It predicts $F_s/z=1/[1+52\log(13/12)/(12\pi)]=.90057123$ at the same Planck momentum independently of $b_s$. This is a new falsifiable relation **within that prescription**. It exchanges a common operator for a sector-dependent one. The scalar propagator differs from ordinary propagation only by a contact, so separated-source propagation alone cannot test it. A local source counterterm, changed field content or different relative regulator breaks the prediction. No fully gauge-invariant interaction or positive quantum completion for all species has been constructed.

## Which experiment distinguishes the competitors?

With the same reference matter and a free positive continuum Einstein moment, one can match either gravitational coefficient by spending a scalar input. A local massless propagator then gives ratio 1. Under a hypothetical Gaussian measurement of the second ratio with error σ the descriptive score is $(r-r_i)^2/\sigma^2+2k$, k=0 for either fully specified candidate and 1 for that fitted continuum moment. At σ=.01 and synthetic r=.623 the scores are below .010 for BD, about 372 for the rational model and 1423.29 for the local rival. This merely illustrates resolution and omits the separate physical failures. If the rival can add local probe contacts, its prediction changes. With no measured second ratio, there is no empirical ranking.

[Lee et al.](https://doi.org/10.1103/PhysRevLett.124.101101) tested gravity down to 52 μm and constrained a gravitational-strength Yukawa range to below 38.6 μm at 95%. This is over 30 orders in length from the target and a different potential. [Anderson and Carone](https://arxiv.org/pdf/2406.12073) quote 4.7 TeV at 95% for their nonlocal QCD model, about 15 orders in energy below Planck momentum. Neither experiment tests the off-shell ratio above. Bounds on Lorentz violation constrain additional symmetry breaking. The stipulated Lorentz-invariant symbols retain the ordinary massless shell. No experimental bound on event spacing follows here.

### A measure counterexample to the cancellation

This exploratory check was added after seeing the attractive .90057 ratio. For every positive dimensionless eigenvalue z, introduce a free real mode φ with precision z and an independent local auxiliary η with precision b. Couple every probe to $y=\phi+\eta$. The variance of y is **exactly** $1/z+1/b$ for all z, so even a complete set of flat Gaussian measurements cannot distinguish this implementation from $F_b=bz/(z+b)$. In variables $(y,\phi)$ the quadratic form has precision
$$
 K=\begin{pmatrix}b&-b\\-b&z+b\end{pmatrix}.
$$
The visible Schur complement is $F_b$. However, the full determinant is $bz=(z+b)F_b$. Integrating out φ without discarding its normalization restores a factor $z+b$ for each mode. After removing only the constant b, the full logarithm is $\log z$. This is the original unsuppressed determinant. The [finite determinant check](transfer.py) is a finite matrix identity test on 41 eigenvalues for each of two b values. It uses no fitted gravitational response.

Apply the identity formally to the same signed Laplace determinants, with the appropriate statistics for the auxiliary factors. This is an algebraic measure rival. It does not construct an interacting gauge theory. At the 52 versus −48 weights the restored heat moment with a temporary upper spectral boundary R becomes $4R(1-\log R)$ in the fixed reference units. The numerical [comparison](transfer.log) exhibits the divergence while the marginal integral approaches 4.16222 at unit scalar contact. Changing the log reference shifts a term linear in R but cannot remove the leading logarithm times R. The scalar example alone suffices to establish the ambiguity. Even the entire flat off-shell response can agree while the gravitational effective action changes. The cancellation needs a microscopic reason to choose the marginal measure. A scalar-source experiment cannot provide it.
