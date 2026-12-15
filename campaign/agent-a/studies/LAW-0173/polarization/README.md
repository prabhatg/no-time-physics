# Polarization audit · What part of gravity can matter noise determine?

**REFUTED for the free scalar family.** Even the full conserved stress two-point function at separated flat points does not determine the induced Newton coefficient. The obstruction survives fixing the number of fields, the proper-time cutoff and the matter state, and setting the bare Einstein term to zero. Higher stress correlations can break the degeneracy under restrictive assumptions.

## Same noise, different gravity

**CONDITIONAL setup.** Use four-dimensional Minkowski vacuum with signature (−+++), canonically normalized independent real massless scalars, and covariant Euclidean determinant of $-\nabla^2+\xi R$ for local response. Subtract the volume term. Set $\hbar=c=1$, $w_i=1-6\xi_i$, $P_j=\sum_i w_i^j$, $P_0=N$. Work at separations large compared with $\Lambda^{-1}$ using the continuum separated correlators and keep the Einstein term to leading order in derivatives. A cutoff prescription applied to operators at the resolution scale need not preserve these flat separated formulas. For the proper-time cutoff $s_{\min}=\Lambda^{-2}$ the first heat coefficient is $w_iR/6$, giving

$$M^2=(8\pi G)^{-1}=\Lambda^2 P_1/(96\pi^2).$$

**VERIFIED analytic.** In flat space the improvement $(\eta_{\mu\nu}\Box-\partial_\mu\partial_\nu)\xi_i\phi_i^2$ is conserved identically. Its transverse traceless projection vanishes. At distinct points the trace satisfies $\theta_i=-w_i\Box\phi_i^2/2=-w_i(\partial\phi_i)^2$ by the free field equation. Lorentz invariance and conservation leave a spin-two channel and a scalar trace channel. The former scales with $N$, the latter with $P_2$. Mixed spin vanishes by rest-frame rotations. The metric second variation also has a local piece from varying the stress itself, including $\xi\langle\phi^2\rangle\delta^2(\sqrt{g}R)$. Dropping it would lose part of the Einstein coefficient. Equivalently the spin-two dispersion relation allows local subtractions even with exact noise and dissipation data.

| Family | $w$ | $N$ | $P_1$ | $P_2$ | $P_3$ |
|---|---|---:|---:|---:|---:|
| A | 1, 0 | 2 | 1 | 1 | 1 |
| B | 4/5, 3/5 | 2 | 7/5 | 1 | 91/125 |
| C | 0, 3/4, 3/4 | 3 | 3/2 | 9/8 | 27/32 |
| D | 1, 1/4, 1/4 | 3 | 3/2 | 9/8 | 33/32 |

**VERIFIED.** Restrict even to $0\le w_i\le1$. For A's covariance the sharp $P_1$ interval is $[1,\sqrt2]$ by rotating a unit vector through the first quadrant. At C's calibration including Newton's coefficient, C and D are sharp opposite extrema of $P_3$ by [Z3](score.log).

**CONDITIONAL discriminators.** Supply long-distance Lorentzian Einstein propagation and weak point sources of fixed masses at fixed physical distance. B/A gives **5/7** for the magnitude of the attractive acceleration $Gm/r^2$. A fixed external TT source gives **25/49** for the metric power ratio because the response amplitude is proportional to $M^{-2}$. A separately quantized adiabatic de Sitter tensor vacuum gives **5/7** for the ratio of $2H^2/(\pi^2 M^2)$ at fixed supplied $H$. Holding $H$ requires independent background matter or adjustment of the background energy. These comparisons do not predict an inflationary history. Generally the linear covariance includes homogeneous initial fluctuations, the retarded response on either side of the source covariance, and cross terms if correlated. A flat vacuum noise kernel alone supplies none of the initial graviton data.

## Independent TT normalization

**VERIFIED analytic.** Define the Euclidean connected correlator of $T_{xy}$ at squared momentum $x>0$ normal to the xy plane by $C(x)=\int ds\,\rho(s)/(s+x)$ with subtractions understood. For one scalar of mass $m$, total rest energy $\sqrt{s}$, the two-body matrix element has magnitude $2|p_x p_y|$. Averaging gives $4|\mathbf p|^4/15$. Multiply by phase space $\beta/(8\pi)$, identical particle factor $1/2$ and spectral factor $1/(2\pi)$. With $\beta=\sqrt{1-4m^2/s}$ the result above threshold is

$$\rho_{xy}(s)=s^2\beta^5/(1920\pi^2),$$

and zero below. In the massless continuum $x C'''(x)=-1/(960\pi^2)$, eliminating the three subtraction constants. Thus a nonlocal $-x^2\log(x/\mu^2)/(1920\pi^2)$ is fixed per scalar in the connected correlator. Adding a polynomial through $x^2$, in particular the term linear in $x$, preserves this test. A higher derivative UV completion may also give suppressed corrections. The TT continuum has no delta-function graviton pole. The sign here is for the connected stress correlator, whose nonlocal contribution enters the Euclidean effective action Hessian with the opposite sign for a linear source.

## A constructive way to read the missing moment

**VERIFIED for distinct Euclidean points.** Take $C_0=1/(4\pi^2)$. Independent Wick contractions give $\langle\theta\theta\rangle_c=96 C_0^2 P_2/d^8$ at separation $d$ and

$$\langle\theta\theta\theta\rangle_c=-768 C_0^3 P_3/d^{12}$$

on an equilateral triangle. [score.py](score.py) differentiates the three-edge scalar product in squared distances. [inverse.py](inverse.py) repeats the computation with the gradient cross covariance $2C_0(I-4nn^T)/d^4$ along unit displacement $n$. At fixed Newton response and stress noise the magnitude ratio **D/C = 11/9** would distinguish these rivals. The statistic requires access to the specified improved stress via local probes or equivalent external metric variations with disjoint supports. It is a spacelike connected three-point comparison, unrelated to a claim of observed CMB non-Gaussianity.

**VERIFIED exploratory extension.** With two nonnegative weights, $2P_3=3P_2P_1-P_1^3$ has a unique admissible root $P_1\ge\sqrt{P_2}$ for consistent data. More generally, take distinct collinear points. Every connected Wick contraction of $k\ge2$ quadratic gradient insertions is a cycle with the same matrix trace $(-3)^k+3\ne0$, multiplied by positive distance factors and the common sign $(-1)^k$. The measured connected cumulant divided by its one-minimal-field value gives $P_k$. Recover $P_1$ for weights in $[0,1]$ using

$$0\le P_1-\sum_{j=1}^{K}(-1)^{j+1}{K\choose j}P_{j+1}
=\sum_i w_i(1-w_i)^K\le N K^K/(K+1)^{K+1}.$$

The maximum per weight occurs at $1/(K+1)$. At $K=8$ the error is at most $.043305N$, but bounded absolute errors on normalized cumulants can amplify by $255$. [Exact checks](inverse.log) include $K=512$ and expose exponential ill conditioning. **UNRESOLVED** physical access, interacting species, UV matching, the microscopic origin of the cutoff and graviton dynamics. An independently variable bare Einstein coefficient would defeat even exact recovery of the induced piece as a determination of observed $G$.

## Sources and replay

**VERIFIED checks.** Run bash replay.sh with the parent Python environment. [Frozen design](protocol.md) and [post-score extension](extension.md) are checked separately. SymPy verifies threshold, dispersion, and Wick identities. Arb encloses numerical coefficients. Z3 checks six polynomial exclusions and three satisfiable controls. The algebra and counterexamples are specific to this audit. Compare [Martín and Verdaguer, sections III–IV](https://arxiv.org/abs/gr-qc/0001098) on massive and massless noise and dissipation, [Hu, Roura and Verdaguer](https://arxiv.org/abs/gr-qc/0402029) on intrinsic and induced metric fluctuations, and [Visser, Table 1](https://arxiv.org/abs/gr-qc/0204062) for scalar curvature coefficients.
