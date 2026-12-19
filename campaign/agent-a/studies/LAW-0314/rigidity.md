# What would tie a static length to a dynamical gap?

## Conserving comparison

Take one charged massless species in 1+1 with prescribed canonical current normalization, $m=e/\sqrt\pi$. See the [Schwinger screening benchmark](https://arxiv.org/abs/hep-th/9604063). Let $h=q1_{|x|<L/2}$ after switch-on. With $E=h+m\phi$, induced current $(m\partial_x\phi,-m\partial_t\phi)$ and source $(\partial_xh,-\partial_th)$, both currents are conserved, including the switching pulse. The energy density and its balance are
$$
\mathcal H=(\Pi^2+\phi_x^2+E^2)/2,\quad
\Box\phi=-mE,\quad
\partial_t\mathcal H-\partial_x(\Pi\phi_x)=E\partial_t h.
$$
The scalar axial divergence in the corresponding sign convention is $-\Box\phi=mE$. Lean checks the algebra of energy balance and multiplying the anomaly by the coupling. A finite band test derives the edge term by telescoping occupations. A shift k through filled and empty edges pumps k modes per species, opposite on the other chirality. Vector change vanishes, axial change is $2N_f k$. Lean checks these identities. Exact tests vary the interior, shift, sign and species count. Cyclic closure gives zero net edge term. With flux quantum $2\pi/e$, spectral flow yields integrated coefficient $N_f e/\pi$ for axial number current. The local anomaly, choice of regulator, kinetic normalization and coupling to the order remain assumptions. This does not derive a fermion sea or gauge dynamics from incidence.

Minimizing over the static field yields multiplier $k^2/(k^2+m^2)$ for the applied strip and
$$
V(L)=q^2(1-e^{-mL})/(2m).
$$
The initial tension is $q^2/2$, asymptotic energy per end $M=q^2/(4m)$ and $2M/\sigma=1/m$. The crossover is smooth. The mass of the neutral pole and the energy of one screened external charge are different observables. The raw causal color determinant has no such induced term.

## Conditional rigidity theorem

**Analytical with Lean core.** Consider finitely many canonical real modes, mass squared A positive, spatial gradient X positive semidefinite, symmetric mixed derivative B. Require $I-X\pm2B\succeq0$ as a common speed bound. Take a local scalar electric source with contact energy $h^2/2$ and linear coupling $hg^\top\phi$, no momentum-dependent vertices. Put $R(z)=g^\top(A+zX)^{-1}g$ at $z=k^2$, $R(0)=1$ (complete screening). Independently require no active zero-momentum frequency below m. If $w=A^{-1}g$, then
$$
\ell^2=w^\top Xw\le\|w\|^2\le1/m^2,\qquad
R(z)\ge\frac{1}{1+z\ell^2}\ge\frac{m^2}{m^2+z}.
$$
Indeed $w^\top Aw=1$, and apply Cauchy to w and the response vector in the $A+zX$ form. Integrating $1-R$ against the nonnegative squared strip transform bounds the potential above by $q^2\ell(1-e^{-L/\ell})/2$ (zero at zero length scale). Saturation of the outer bound at even one positive momentum forces both inequalities to be equalities. So does saturation of the outer potential at one positive separation, by continuity and the isolated strip zeros.

On the spectral support of g, $A-m^2I$ is positive semidefinite and annihilates w at equality. A lighter orthogonal eigenspace is harmless for this step by projection. Each of $I-X\pm2B$ is positive semidefinite on the full space and has zero expectation on w. Both kill w. Thus $Aw=m^2w$, $Xw=w$, $Bw=0$, $g=m^2w$. At arbitrary frequency the driven response reduces to the one pole $m^2/(m^2+k^2-(\omega+i0)^2)$. In gap units, if the static excess is at most $\delta$, then
$$
1-\ell^2\le\frac{\delta(1+z)^2}{z[1+\delta(1+z)]}.
$$
This is a length constraint. It supplies no uniform near-resonance error bound. Lean proves the Cauchy, scalar squeeze, error and null-direction implications using positivity on every line. The matrix reduction, Fourier integration and continuum interpretation are analytical. In a Lorentz-invariant positive normalized mixture of $\mu^2/(\mu^2+z)$ supported on $\mu\ge m$, strict monotonicity likewise forces concentration at m under saturation. This observation excludes subtractions and signed weights.

## Adversaries

* Omit the gap. Use speeds $c=(1,1/2)$ and $A_{ii}=m^2c_i^2$, $X_{ii}=c_i^2$, $g_i=mc_i/\sqrt2$, $B=0$. Positivity of $A-gg^\top$ follows from unit static response. The entire static curve matches. The visible gap drops to $m/2$. The Abel reading becomes $(P_s+P_{2s})/2$. For m=1, L=2, s=0.5, Arb gives 1.185861 versus 1.039066 for the single mode. Both give 0.864665 at zero rate.
* Permit interactions. Add $\phi^4/4$ in unit mass units. Linear response at zero drive survives. The static interior minimizes $(q-y)^2/2+y^4/4$ at $y+y^3=q$. The resulting positive bulk density gives a residual asymptotic tension for every nonzero q (constant interior trial with finite boundary cost and pointwise lower bound). At q=1 it is 0.104647 by rational bisection and Arb. Finite charges can defeat linear screening.
* A translation-invariant positive amplitude with a concatenation lower bound up to subexponential factors has subadditive asymptotic attenuation. Sum directions $(k^2,1),(1,k^2)$. Relative error $\epsilon$ against a positive constant times proper time must satisfy $(k^2+1)(1-\epsilon)\le2k(1+\epsilon)$, hence $\epsilon\ge(k-1)^2/(k+1)^2$ by Lean. Unit normalized positive-definite correlation on both null generators also makes the corresponding translated vectors identical by zero norm. The signed oscillatory response evades both premises.
