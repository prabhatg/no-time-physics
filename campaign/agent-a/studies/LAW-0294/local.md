# A local alternative to the spatial resolvent

## Equal free poles with unequal fronts

**Proposed dynamics.** Work in a preferred flat 3+1 patch, ℏ and the infrared light speed set to one. For a pair of real scalars use canonical time derivatives, spatial gradient matrix $G=[[1,g],[g,1]]$ and mass squared $m^2 I+\mathrm{diag}(0,M^2)$ with $0<g<1,M>0$. For photons mix the magnetic fields of a Maxwell field A and a neutral Proca field X with this G. The electric terms are canonical and the Proca mass M is positive. The Gauss equations are unchanged by magnetic mixing. The longitudinal X mode is ordinary and massive. Keep a positive preferred time evolution. Momentum is conserved by translations, with the new modes able to carry it. No microscopic material producing this preferred frame is derived.

For two Dirac flavors of equal charge interacting only with A through the same covariant derivative, use

$$H=\boldsymbol\alpha\cdot\mathbf p\, V+\beta D+i\beta\gamma_5 m,\qquad
D=\mathrm{diag}(0,M),\qquad
V=\begin{pmatrix}1&h\\h&d\end{pmatrix}.$$

Write $p=\sqrt{1+g},q=\sqrt{1-g}$ for front speeds in this section and $s=|\mathbf p|^2$ for momentum squared. Choose $v_1=p,v_2=\pm q,d=p+v_2-1,h^2=(p-1)(1-v_2)$. A negative eigenvalue changes the spatial Hamiltonian and its current, preserving Hermiticity and the positive-energy particle and hole spectrum.

**Exact.** Squaring and resolving the spin part gives $sV^2+D^2\pm i\sqrt{s}[V,D]$ after subtracting $m^2$. Its trace is $2s+M^2$ and determinant $(1-g^2)s^2+M^2 s$ for either sign. [Lean](Doublet.lean) proves the determinant algebra. [SymPy](tree.py) checks both full 8 by 8 polynomials at $g=120/169$. Both scalar branches, both transverse vector branches (m=0) and both fermion branches have

$$E_\pm^2=m^2+s+M^2/2\pm\sqrt{M^4/4+g^2s^2}.$$

The lower massless function w has $w^2=s-g^2s^2/M^2+\cdots$. Its derivative with respect to s for w² exceeds 1−g, and $w^2/s$ strictly decreases by rationalizing the square root. Hence the [shared energy inequalities](lattice.md) apply. Massive or massless light parents cannot gain energy by the specified vacuum splitting channels. Heavier daughters only increase the cost. Heavy parents can decay. At zero momentum X has zero minimal coupling to the charged current. At small momentum its A amplitude starts at $gs/M^2$. Adding a direct X current changes the lifetime without changing free spectra. Neither a lifetime nor a relic abundance follows from the gap alone.

**Causality price.** Unlike the [parent resolvent](../LAW-0293/shared.md) this system has finite propagation speed. Diagonalize the highest derivative terms and iterate local lower-order sources inside the fastest cone. That cone has speed p>1. It exceeds the calibrated metric cone. For any positive unit-time gradient system bounded by the metric, $I-G$ is positive semidefinite. A light vector saturating the bound lies in its kernel, forcing vanishing gradient mixing. The [Lean test](Doublet.lean) evaluates the two-field cross term on arbitrary real vectors. Hiding the heavy branch in a light-only projector loses locality. With $z=E^2-m^2-s$ the polynomial $z^2-M^2 z-g^2s^2$ is irreducible over real rational functions of s since its discriminant has simple complex zeros. A polynomial scalar numerator even in E that cancels one pole on an open interval cancels both. Changing the heavy diagonal gradient from one to a keeps the quartic but changes the sixth coefficient to $(a-1)g^2/M^4$ and changes the fronts.

**Symmetry check.** If the ordinary unbroken supercharge anticommutator is proportional to $E I+\boldsymbol\sigma\cdot\mathbf p$, positivity requires $E\ge|\mathbf p|$. The massless light pole violates this at every nonzero momentum. This rules out that standard algebra with these translation generators. A different algebra, broken symmetry or additional background charges require their own test. Compare [supersymmetric aether](https://arxiv.org/abs/1109.4495).

## Linear gravity and a static falsifier

Take the Einstein action with reduced Planck mass $M_P$ and add a canonical spatial symmetric traceless tensor S with five components, unit gradient speed, mass M and coupling $-gM_P S^{ij}{}^{(3)}R_{ij}$ on the preferred slices. For canonically normalized transverse tensor $h=M_P h^{TT}/2$, the linear slice Ricci is $-\Delta h/M_P$. This gives the two displayed branches for each tensor polarization. In flat vacuum the mixing does not enter the linear lapse or shift constraints. At nonzero wave number the Hamiltonian constraint removes scalar curvature and spatial pure gauge gradients drop out. Three components of S remain massive. These are quadratic and linear sourced results only. Nonlinear constraint closure, backreaction of a field generating the foliation and stability on curved backgrounds are open.

Take a pressureless static density ρ with lapse $1+\Phi$ and spatial metric $(1-2\Psi)I$. Write k for squared wave number. The slice Ricci perturbation is $\partial_i\partial_j\Psi+\delta_{ij}\Delta\Psi$. Its traceless projector has squared norm $2k^2/3$. With z the corresponding normalized S amplitude, the static Lagrangian per mode is

$$M_P^2 k(\Psi^2-2\Phi\Psi)-\rho\Phi-\tfrac12(M^2+Ck)z^2+\sqrt{2/3}\,gM_P k z\Psi.$$

Minimal C=1. [Exact elimination](tree.log) gives
$\Psi=U=-\rho/(2M_P^2k)$ and $\Phi/U=1+g^2 k/[3(M^2+Ck)]$. The point potential therefore multiplies Newton's by $1+\epsilon e^{-r/\ell}$, with $\epsilon=g^2/(3C)$ and $\ell=\sqrt C/M$. For the benchmark the force at Mr=1 is 1.123653 times Newton's. Comparing soft deflection and orbital forces in the same Fourier mode cancels the density calibration. The ratio $2\Phi/(\Phi+\Psi)$ at k=M² is 1.040321.

* An extra $-a(\partial_i S_{ij})^2/2$ gives $C=1+2a/3$ while leaving the transverse poles intact. For $a=3g/2$ the force ratio becomes 1.080727. The product $\epsilon\ell^2=g^2/(3M^2)$ remains fixed by the free quartic.
* A stronger rival adds $\lambda S^{ij}(-\partial_i\partial_j)\rho/(M_P M^2)$ to both source and detector couplings. At C=1 the extra exchange is proportional to $(g-2\lambda k/M^2)^2/(k+M^2)$. The pole residue becomes $(g+2\lambda)^2$. Taking $\lambda=-g/2$ leaves only contact terms. [Lean](Doublet.lean) checks the decomposition. This is a nonminimal static effective vertex. The effective potential read by that probe differs from the geometric lapse. No claim of ultraviolet stability is made.

## Independent instruments

In a coherent two-mode preparation with calibrated equal field-basis preparation and projection, the high spectral weight is $Z=(1-1/\sqrt{1+4g^2s^2/M^4})/2$. The conversion probability per ideal preparation at a supplied phase cut T is $4Z(1-Z)\sin^2[(E_+-E_-)T/2]$. At massless momentum M this gives depth 0.668516 and period $MT=8.44215$. At 2M the values are 0.969941 and 4.34498. These are canonical two-state weights. An uncalibrated field source has additional residue and loss factors. Record all starts, failed preparations, missing photons and early decays.

For a light charged scalar atom coupled minimally in both components, take the matched light mass m, $m/M=0.01$, $\alpha=1/137$ and negligible heavy and gravity exchange. The [weak-binding reduction](../LAW-0293/shared.md) gives S drift coefficient $1/2-10g^2m^2/(3M^2)=0.499832$ and ideal ground versus excited differential acceleration $5\alpha^2g^2m^2/(8M^2)=1.68\times10^{-9}$ under normalized preferred orientation and no extra strain vertices. Static rest redshift responds to the local lapse with unit coefficient. The supplied source law changes the lapse itself. The gap $3m\alpha^2/16$ gives $9.990\times10^{-8}M$. Independently scan a tagged constituent form factor $[1+(Q a_0)^2/16]^{-2}$, $M a_0=27400$. The neutral net electric form factor cancels. This needs an independent momentum calibration or probe. Frequency times duration and wave number times length each retain a factor-two ambiguity. The Coulomb gap–radius product is a consistency check. No causal order, time arrow or absolute length follows.
