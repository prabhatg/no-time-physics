# Color and nuclear audit · LAW-0183

**Antiscreening accelerates the isolated-sheet flow. The split stays large throughout the tested window.** A massless bulk alternative does admit one attractive speed at nonzero coupling to the order tested. It changes the spectrum and gives no nuclear binding prediction. This is a comparison of theories with explicit actions, separate from the main Maxwell calculation.

Run `bash replay.sh` with Lean 4.19, Python 3, NumPy, SciPy and z3-solver. The script checks the pre-calculation [design](design.md), Lean identities and axioms, numerical tables and Z3 real-algebra counterexample searches. The added Abelian column addresses Agent B's review of #399, reading 2. The proofs cover algebra in the displayed truncations. The continuum field content, perturbative kernels and order of approximation are assumptions.

## Bulk Yang–Mills and a mobile planar quark

Replace Maxwell by Euclidean SU(3) with action $K\int F_{\mu\nu}^a F_{\mu\nu}^a/4$, unit covariant derivative charge, $K=1/g_s^2$, $T_F=1/2$, $C_F=4/3$. Use a four-component parity-paired planar fundamental with inverse propagator $i\gamma_0 p_0+i v\gamma_i p_i+m$, $i=1,2$, minimally coupled including the factors of $v$. The gluon speed is 1. Choose $4\pi K_0=54.93$ to compare with the Abelian twist. This supplies no measurement of the strong coupling.

For one plane the matter loop is supported on the defect and cannot renormalize the translation-invariant volume term. The bulk pure-glue coefficient $11 C_A/3=11$ gives $K=K_0-11\ell/(8\pi^2)$ with $\ell=\log(1/\mu)$. The leading exchange result is

$$
\frac{d\log v}{d\ell}=\frac{C_F}{4\pi^2 K}f(v),\qquad
f=\int_0^1 \frac{y+(1-2a)(D-2y)}{D^2}\,du,
\quad a=v^2,\ y=u^2,\ D=a+(1-a)y.
$$

Integrating the normal momentum in Feynman gauge gives $1/(2K|q|)$ on the plane. The Dirac contraction gives factors $1-2a,-1,-1$ on the internal temporal and spatial numerators. Differentiate with respect to external momentum, average the spatial angle and take the difference of the two kinetic corrections. This yields the displayed integrand with $u=|q_0|/|q|$. Longitudinal exchange contributes a common wavefunction term by the bare vertex identity. Subtract $(1-2a)\partial_u[u(1-u^2)/D]$ with zero endpoints. The numerator becomes $(1-a)y[1+y+2a(1-y)]$. Hence $f'(1)=-8/5$ and both sides attract. The superluminal holdout tests Euclidean signs only. Radiation may spoil a mobile quasiparticle.

| Initial v | Stop | SU(3) running | SU(3) fixed K | U(1) fixed K |
|---:|---|---:|---:|---:|
| .8 | m=.1 | .80530 | .80510 | .80384 |
| .8 | massless, ℓ=25.664 | .89186 | .85059 | .83918 |
| 1.2 | massless, ℓ=25.664 | 1.09906 | 1.14222 | 1.15476 |

Unit speed stays fixed. The bare Abelian rate uses $C_F=1$ and the same stops. At the massless stop $\alpha_s=.1$, before the formal pole at 31.376. Neither the cutoff nor sharp decoupling at m predicts confinement. Running tests a Wilsonian kinetic coefficient, without establishing a gauge-invariant quark pole.

### Infinite periodic array

The static response at fixed v tests how quickly the isolated-plane calculation loses applicability. In the linear color channel the one-loop density bubble is

$$
P=\frac{T_F q^2}{\pi}\int_0^1\frac{x(1-x)dx}{\sqrt{m^2+v^2 q^2 x(1-x)}}.
$$

This follows from the parity-even Dirac bubble after combining denominators, rescaling both spatial loop variables by v and subtracting the zero-momentum contact. It gives $q/(16v)$ for m=0. Sum free images with Bloch angle k to get $D_0=\sinh(qH)/[2Kq(\cosh(qH)-\cos k)]$. Put $r=P/(2Kq)$. The uniform correction relative to the inverse kernel is $r\coth(qH/2)$. The same-plane bubble sum averages $D_0/(1+P D_0)$ over k, yielding

$$
D_{00}=\frac{1}{2Kq\sqrt{1+r^2+2r\coth(qH)}}.
$$

At q=1/128, v=.8, m=0, $r=.01057$ while the uniform correction is .33838 (H=8) or .08501 (H=32). At m=.1 it is .00897 or .00225. [Full log](color.log) gives P, r, uniform correction and local propagator in that order. This inserts bulk running at q and resums only matter bubbles. The growing massless correction precludes using the isolated-sheet velocity endpoint for the array. A static one-gluon kernel with singlet factor $-C_F$ gives no string tension, loop motion or nuclear spectrum. Earlier limitations on color reduction and long loops stand.

## Bulk interacting control

Change to a four-dimensional massless vectorlike theory. Start with SU(3) and 16 fundamental Dirac flavors. Also test two SU(3) factors with k shared $(3,\bar 3)$ Dirac fields and $n=16-3k$ separate fundamental Dirac flavors per endpoint. The theories cancel gauge anomalies pairwise. No Yukawa, scalar or electromagnetic coupling is included. For $a_i=g_i^2/(16\pi^2)$ the two-loop equation is

$$
\dot a_i=\frac{2a_i^2}3(1-302a_i-24k a_j).
$$

Each factor sees 16 flavors, giving coefficients $11-32/3=1/3$ and $102-38(16)/3=-302/3$. The mixed coefficient is $-4k(3T_F)C_F=-8k$. The unique positive joint zero is $a_*=1/(302+24k)$ with attraction rates $2a_*^2(302\pm24k)/3$. Thus unequal initial couplings near it converge. The scale estimates below use equal initial couplings.

Perturb the Lorentz-symmetric fixed point by independent infinitesimal rotationally invariant speeds, equivalently sources for traceless kinetic stress tensors after field rescaling. Take flavor-diagonal, parity-even perturbations. The leading spin-two mixing is dual to the unpolarized momentum fractions. For evolution in $\log\mu^2$ with prefactor $\alpha_s/(2\pi)$ the off-diagonal moments are

$$
A=C_F\int_0^1[1+(1-x)^2]dx=16/9,\qquad
B=2T_F\int_0^1 x[x^2+(1-x)^2]dx=1/3.
$$

Momentum conservation fixes diagonal entries by zero column sums. Source evolution transposes the matrix, and reversing the scale gives $\dot c=-4a_* L c$. For each matter–gluon edge L acts by differences with rates A from matter and dB from the gluon, d=1 or 3 for an ordinary or shared flavor. The weighted quadratic form has weights 16 per gluon sector and 3d per matter field, giving $16dB(c_g-c_f)^2$ per edge. Positive unequal couplings merely reweight edges. There is one protected common direction per connected component, including flavor differences in this test.

For exchange-odd modes with a common shift per set of n separate flavors, the rows of $9L$ are $(16,-16)$ and $(-3n,48)$. Its smaller root divided by 9 gives the gap $(64-\sqrt{4096-576k})/18$. Flavor differences cost at least A. In the even block removing the gluon leaves diagonal A or 2A, so symmetric interlacing bounds the first positive eigenvalue below by A. The code also diagonalizes the full weighted matrix.

| Theory | Slow speed exponent | Decades for 100× suppression at fixed point | From K₀ | Fraction left after one decade from K₀ |
|---|---:|---:|---:|---:|
| One factor | .02355 | 84.94 | 173.62 | .97654 |
| Two, disconnected | 0 | ∞ | ∞ | 1 |
| One bridge | .00318 | 628.21 | 853.19 | .99654 |
| Five bridges | .01534 | 130.39 | 196.39 | .97863 |

The exponent is four times the fixed coupling a times the gap. The code integrates the running coupling and compares against the exact integral of that truncated equation. A mass threshold after one decade leaves almost the whole perturbation. The bridge model demonstrates finite-strength attraction without matching the microscopic velocities **in this restricted linearized system**. Higher orders, finite splits and general violations of Lorentz symmetry remain open. The fixed point has no massive nuclei. Adding a decoupled Maxwell field leaves another free speed. Weakly gauging a vector current gives Abelian screening and no weak nonzero electromagnetic fixed point at this order.

**Time** enters via a supplied Euclidean kinetic coordinate. The logarithmic scale is no clock. **Distance** enters via supplied momenta, spacing H and spatial derivatives. No records reconstruct either here. A fundamental metric remains compatible. A common limiting speed alone cannot resolve either emergence question.

### Inputs and references

- [Giuliani, Mastropietro and Porta](https://arxiv.org/abs/1107.4741) on planar carriers and electromagnetic velocity flow, and [Dudal et al.](https://arxiv.org/abs/1808.04709) on reduced electrodynamics.
- [Stevenson](https://arxiv.org/abs/hep-ph/9402276) on the weak many-flavor fixed point and [Phys. Rev. D 97, 095010](https://doi.org/10.1103/PhysRevD.97.095010) on product-group running.
- [Altarelli and Parisi](https://doi.org/10.1016/0550-3213(77)90384-4) for the leading splitting functions. The velocity matrix, bridge scan and cutoffs above are this study's calculations.
