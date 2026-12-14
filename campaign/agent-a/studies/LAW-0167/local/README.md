# Can the same fluctuations measure separation and duration?

**VERIFIED distinction.** A fluctuating homogeneous history does not determine a spatial correlation law. Two stochastic models can give identical records on every single comoving worldline considered in isolation, yet predict different angular increments on one observer's sky. The following test of a *specified local extension* is separate from a fit of the homogeneous expansion. It also gives a possible distance measurement without the acoustic ruler. It presupposes a causal propagation law and a highly restricted geometry.

## Local hypothesis and its adversary

**CONDITIONAL.** Fix a flat FLRW reference geometry with conformal time η from a common initial hypersurface, light speed one, scale factor a and no horizon wrapping. Sprinkle at constant intensity ν per physical four-volume. Each element carries a centered independent mark of variance one. Let W(A) be the sum over a region divided by √ν. Then
$$
{\rm Cov}(W(A),W(B))=|A\cap B|,\qquad
X(x)=W(C_x)/\sqrt{V_x},\qquad
\rho(x)=\gamma\bar M_P^2 X(x)/\sqrt{V_x},
$$
where $C_x$ is the past cone down to the initial surface and $V_x=|C_x|$. Only shared elements contribute to covariance. The centered count $(N-\nu V)/\sqrt\nu$ has the same covariance law, but the count and the independent marks are different random variables. The density formula uses continuum volume in its denominator. Replacing it by a random count changes the precise distribution and needs a rule for zero counts. A circular selection of the cones using the same noise would require a new proof.

**VERIFIED comparator.** On a comoving line the cones are nested, so X has the law of a normalized independent-increment process sampled at V. Copy one such realization to all spatial positions. This new field agrees in every one-line distribution and has equal-epoch correlation one at every distance. The local field loses correlation at finite separation. In the Gaussian limit any mixture
$$
X_q=\sqrt q\,X_{\rm local}+\sqrt{1-q}\,X_{\rm global}
$$
with independent components has that same one-line law. At finite Poisson density one can instead split the intensity in proportions q and 1−q with the two components normalized using the *total* intensity before summing. Poisson superposition again preserves the entire one-line law. The primary test has q=1. The common mode is an extra hypothesis. It cannot be introduced as evidence for a local causal rule.

## Cone identity

**VERIFIED geometry.** Set
$$
V(\eta)=\frac{4\pi}{3}\int_0^\eta a(y)^4(\eta-y)^3dy.
$$
For two events with comoving separation d, conformal lag $h=|\eta_1-\eta_2|$ and $u=(\eta_1+\eta_2-d)/2$, write L for intersection four-volume. For $d\le h$ the smaller cone is contained in the larger, hence $L=V(\min\eta_i)$. For $d>h$ and $u\le0$ take L=0. Otherwise the lens of two spherical sections has radii $r_i=\eta_i-y$ and volume
$$
\frac{\pi}{12d}(r_1+r_2-d)^2[d^2+2d(r_1+r_2)-3(r_1-r_2)^2].
$$
Expanding in $u-y$ gives a ball term and its radius derivative. Integrating the sections to u gives the compact identity
$$
\boxed{L=V(u)+\frac{d^2-h^2}{4d}V'(u)},\qquad
{\rm Corr}(X_1,X_2)=\frac{L}{\sqrt{V_1 V_2}} .
$$
See [Zuntz §§III–IV and appendix](https://arxiv.org/pdf/0711.2904) for the earlier overlap approach. This derivative form also checks the null boundary. Primes here mean conformal derivatives.

**VERIFIED joint constraint.** At equal η and $0<d<2\eta$, $\partial_d L=-V'(u)/4-dV''(u)/8<0$. Thus if V as a function of conformal time is independently known, mean overlap in this domain identifies d. Two larger separations such as 3η and 4η have identical zero overlap and identical pair-count laws. For a time lag h at a fixed site the correlation is $\sqrt{V(\eta-h)/V(\eta)}$. At small matched conformal separations d=h the equal-epoch spatial to same-site temporal ratio of increment variances tends to **1/2** for the local law. For the mixture it tends to q/2. There is no dependence on γ or the expansion history in this limit. This follows by expanding $2(1-{\rm Corr})$. A common nonzero smooth multiplicative readout and smooth mean do not change the leading ratio.

## An independent distance test on a single light cone

**VERIFIED exploratory reduction.** Work away from z=0, with infinitesimal redshift and sky-angle separations. Define R, T and M as ensemble mean squares of increments of $X_q$ between emission events separated radially by |δz|, transversely by |δθ| radians, and by both, respectively. For a given epoch put
$$
h=c|\delta z|/H(z),\quad b=D_M|\delta\theta|,\quad
F=H D_M/c,\quad k=b/h,\quad g=\sqrt{1+k^2},\quad A=V'/V .
$$
Here η is in comoving length units. On one observed light ray the two emission events are null separated. Their cones nest. Transverse emitters are simultaneous at fixed redshift in this reference cosmology. For mixed pairs $d=\sqrt{h^2+b^2}$ to first order. Expanding the lens at the midpoint gives local increment variance $A(d^2+h^2)/(2d)$ at leading order. Consequently
$$
R\sim Ah,\quad T\sim qAb/2,\quad M/R\to 1+q[(g+g^{-1})/2-1].
$$
For q=0 the transverse increment is zero. If $S_\theta=\lim T/|\delta\theta|$ and $S_z=\lim R/|\delta z|$, then
$$
\boxed{2 S_\theta/S_z=q F}.
$$
The homogeneous rival gives zero despite identical single-line temporal data. For the local law the inferred F should equal the transverse/radial distance ratio from BAO. For arbitrary fixed q>0 a mixed pair removes the q degeneracy:
$$
\lim\frac{(M-R)^2}{T^2}
=\frac{(g-1)^3}{(g+1)g^2}.
$$
The right side increases strictly for g>1, with logarithmic derivative $(4g+2)/[g(g-1)(g+1)]$. Thus it fixes k and F for given angular and redshift separations. The transverse/radial slope ratio then fixes q. At k=1 the purely local M/R is 1.06066017 and $(M-R)/T=0.12132034$ for any q>0. For small k the mixed excess M/R−1 is only $qk^4/8$ at leading order.

**CONDITIONAL independent targets.** The table gives $S_\theta/S_z$ for q=1 propagated from [DESI DR2 II Table IV](https://arxiv.org/abs/2503.14738), using the marginal F values from the [earlier input](../../LAW-0166/survey/desi.txt). These are targets for a new map. They do not measure any stochastic source or score its existence.

| z | slope ratio per radian |
|---:|---:|
| .510 | .311 ± .0085 |
| .706 | .446 ± .0105 |
| .934 | .6115 ± .0095 |
| 1.321 | .974 ± .0225 |
| 1.484 | 1.193 ± .068 |
| 2.330 | 2.259 ± .0485 |

**UNRESOLVED readout.** There is no direct map of X here. Peculiar velocities, selection and finite angular and redshift kernels change this prediction. Independent detector noise adds an intercept and smoothing can eliminate the linear cusp entirely. A differentiable field with a finite mean-square derivative has increment variance of second order. A continuous-increment approximation requires many elements in the differing shells. Taking arbitrarily short differences of a single finite realization is not an ensemble measurement. A test needs independently characterized transfer, split-map noise cross-checks, externally chosen windows, enough independent patches and control of shared volume. Do not infer distances by assuming the DESI targets and then score the same targets.

## Spatial stress test at recombination

**VERIFIED arithmetic on the reference geometry.** For a power-law weight $a(y)^4\propto y^n$ and $s=d/(2\eta)$ between zero and one, the equal-time correlation is
$$
(1-s)^{n+3}[1+(n+2)s/2] .
$$
In radiation and dust, $n=4,8$ respectively. At one physical Hubble radius $s=1/2,1/4$, the correlations are 5/256 and 1594323/16777216. For a flat dust and radiation reference use $a=H_*\sqrt{\Omega_r}\eta+H_*^2\Omega_m\eta^2/4$ with density coefficients 0.3 and 0.00009 for matter and radiation. Let x be the ratio of quadratic to linear terms at emission. Then $x=(\sqrt{1+a\Omega_m/\Omega_r}-1)/2$ and $s=(1+x)/[2(1+2x)]$. The five weights are proportional to $\binom4i x^i B(5+i,4)$ for $n=4+i$. Evaluate σ of ρ divided by $3\bar M_P^2H^2$ and of its difference across one Hubble radius in the same units.

| Reference | Correlation local | $H^4V$ | Single σ / γ | Difference σ / (γ√q) |
|---|---:|---:|---:|---:|
| Radiation | .019531 | .014960 | 2.72529 | 3.81632 |
| Dust | .095029 | .033849 | 1.81179 | 2.43747 |
| Dust and radiation at z=1099 | .058849 | .025505 | 2.08721 | 2.86359 |

**CONDITIONAL proxy only.** Imposing a $10^{-5}$ rms ceiling directly on the last density contrast, as if the temperature transfer were unity, needs $q\le1.220\times10^{-7}$ at γ=.01 and $q\le1.220\times10^{-11}$ at γ=1. For Gaussian q=1 and γ=.01, the probability one predetermined pair has contrast below $10^{-5}$ in absolute value is less than 0.000279, bounded by interval length times maximum density. These numbers are not CMB likelihoods. γ near unity also invalidates a small-perturbation interpretation of the reference history.

**CONDITIONAL comparison to published tests.** [Barrow Eq. 6](https://arxiv.org/pdf/gr-qc/0612128) estimated an order $10^{-5}$ amplitude constraint with local horizon-scale fluctuations. [Zuntz §V](https://arxiv.org/pdf/0711.2904) quoted bounds near $10^{-6}$ and $10^{-7}$ in zero-velocity and zero-shear closures respectively. Their parameters and transfers must be matched before reuse. [Zwane, Afshordi and Sorkin §2](https://arxiv.org/pdf/1703.06265) question the assumption of local classical generation and instead evolve perturbations of a prescribed homogeneous history using a fluid prescription. A fit under that assumption cannot validate the local overlap law. For an isolated stress $T_{\mu\nu}=-\rho(x)g_{\mu\nu}$, the covariant divergence is $-\partial_\nu\rho$. Ordinary conservation requires constant density. A varying or rough field needs compensation, a different stress or modified gravity. Metric backreaction and gauge-consistent source transfer are missing. No contradiction theorem for all causal sets follows.

## Are the counters a clock or a ruler?

**VERIFIED sampling statements.** Under a 3+1 Minkowski embedding an interval between two timelike events has volume $\pi \tau^4/24$ in natural units. For mean count m the estimator $(24N/\pi\nu)^{1/4}$ has fractional rms scatter about $1/(4\sqrt m)$ at large m by linearization. Finite samples include empty intervals and the fourth root is biased. For equal-volume past cones the shared count conditional on total n in the first cone is binomial with success probability L/V. Conditional on a nonempty first cone this gives a noisy inverse separation estimator on the strict monotonicity interval. Recording empty and unmatched cones is essential. For a uniform rescaling of lengths by two and intensity by 1/16 all count laws and causal relations are unchanged. This model cannot set an absolute scale without an independent density or equivalent calibration.

**CONDITIONAL interpretation.** A causally well-behaved continuum and local volume form motivate the reconstruction problem. See [Eichhorn, Surya and Versteegen](https://arxiv.org/abs/1809.06192) and [Boguñá and Krioukov](https://arxiv.org/abs/2401.17376) for related spatial estimators. Here dimension, homogeneity, initial slice, observing frame and embedding are supplied. A spatial diameter and a timelike interval are separate inferences. Counting can operationalize both under those assumptions. Neither fundamental nor emergent status is decided by this demonstration.

**VERIFIED clock distinction.** For a hypothetical direct causal counter, compensated new counts in predictable disjoint exposures have zero conditional mean, with variance equal to the mean exposure count. This gives a candidate local recording process. It grants no atom access to the causal count or to the action marks. A common gravitational redshift affects coordinate rates and optical links. There is no derived extra intrinsic tick variance for minimally coupled co-located clocks comparing proper intervals. The [T619](../../../../../docs/theory-B232-T620.md) independent unlimited-fuel law remains $4/3+62/(3L^2)-32/L^3$, giving 51/32 at L=8. The B232 conditional mean criterion requires private dynamics and integrable stopping with prescribed endpoint potentials. Shared hidden exposures change cross-covariances and cannot be used to establish independent agreement. Keep failed routes, deletions, winding and reset work. No pairing by final reading. Independently moving the rail links changes spatial pitch even if the count laws are preserved.

**VERIFIED replay.** Run bash local/replay.sh with Python 3.12 and z3-solver 4.15.4. [Protocol](protocol.md) and [additions](additions.md) were hashed before their numerical tests. [Code](cones.py) checks 13 algebraic implications, 153 independent evaluations of the overlap polynomial and rational enclosures with Machin π and integer square-root bracketing. [Log](cones.log) gives lower and upper integers times the indicated power. The angular and mixed tests are exploratory analytic deductions. Conformal geometry, stochastic assumptions, transfer to observations and causal interpretation are outside the solver.
