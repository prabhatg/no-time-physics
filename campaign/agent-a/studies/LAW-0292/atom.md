# What holds the clock together?

## Calibration and boost test

**Assumptions.** Use natural units and the [parent action and B pencil](../LAW-0291/model.md), including its positive target metric and minimal Einstein and Maxwell terms. Three scalar rods X=x and the shift Y=t supply boundary data in a small stationary patch. In the target norm the charged scalar derivative is $D\Psi+\sum A_i\Psi\,dX^i+i\mu\Psi\,dY$. In a rephased basis $T_i=-2i A_i$ is symmetric with edges central–Bᵢ–Dᵢ of strength $\sqrt G$, $G=4/27$. The mass matrix before strain is $\operatorname{diag}(1,169/81,2)-\sum T_i^2/4$ with repeated satellites. The temporal charges are $(1/3,1/9,1/3)$, distinct from electric charge $qe$ with $q=\pm1$.

Use the lowest zero of $D_q=\operatorname{diag}(1,169/81,2)+p^2+\sum p_i T_i-(E-q\mu)^2$. At rest $E=1+q/3$. Subtract the constant common shift per charge when testing boosts, fixing the mass unit by half the neutral threshold. For $x=1+p^2-(E-q/3)^2$, $b=169/81+p^2-(E-q/9)^2$, $z=x+1$, the Schur equation is

$$x-G\sum_i \frac{p_i^2 z}{bz-Gp_i^2}=0.$$

**Exact** [expansion](levels.log). Write centered energy as $1+a_q p^2/2+B_q(p^2)^2+C_q\sum p_i^4+\cdots$. With $\delta=\mu_0-\mu_B$, $\Delta_q=169/81-(1+q\delta)^2$ the slopes are $a_q=1-G/\Delta_q$. At $\delta=2/9$ they are 3/4 and 9/10. Here $B_q=-a_q^3/8$ and $C_q$ are −1/32 and −1/200. Removing the relative temporal coupling makes both slopes **19/22**. Spatial mixing already lowers them. Reversing the sign of qδ interchanges the slopes. Equal electric charge magnitudes give a cyclotron frequency ratio 5/6. This is a charge-odd inertial response in an oriented medium. A CPT comparison must specify the transformed background. A fixed state that distinguishes orientations does not establish fundamental CPT violation.

**Analytical with Lean implications.** In a closed branch with the energy origin fixed, $E\nabla E=p$ integrates to $E^2=m^2+p^2$. For a differentiable expansion with controlled derivative remainder the leading residual is $(a-1)p$. [boostRay](Atom.lean) proves unit slope from the ray bound. Unit slope removes that term, leaving cubic errors possible. The harmonic mean $H=2a_+a_-/(a_++a_-)$ then equals one if both pass. A deficit forces a defect. The converse from H alone requires e.g. both slopes ≤1, as (2,2/3) shows. A boost constraint alone supplies no strain coupling or gravitational field equations. The [earlier joint inequality](../LAW-0291/review.md) belongs to the energy-conservation reasoning of [Haugan](https://www.sciencedirect.com/science/article/pii/0003491679902380). In B, H=9/11, free-pair acceleration 10/11, redshift R=10/9. Thus $R=A/H$, with $1/H=11/9$.

## Neutral levels and static source

**Analytical matching assumption throughout.** Subtract the measured co-moving free threshold. Use weak $\alpha=e^2/(4\pi)$, matched single-particle coefficients at tree values and no additional long-range force of comparable strength. Take $m^4/F^2,m^4/K^2,G_Nm^2\ll\alpha$ for the X and Y normalizations and gravity, finite weak contact coupling, background variations much slower than the atom, then take small drift. Renormalizations of free masses, slopes and static vertices require their own calibration. The Coulombic levels are resonances. A bounded contact potential coefficient gives a shift of order $\alpha^3$ through the wave function at zero separation. Soft derivative vertices, transverse exchange at rest, retardation and higher dispersion do not supply another leading rest Coulomb term. The results below are leading coefficients, with no finite-coupling error certificate.

In units m=1, $\mu_r=1/\sum a_q=20/33$, $M=\sum 1/a_q=22/9$, $a_0=1/(\alpha\mu_r)$, positive binding $B_n=\mu_r\alpha^2/(2n^2)$ and gap $f=B_1-B_2$. In the static metric of [the parent](../LAW-0291/records.md) proper gradient magnitudes are $\xi=1+\Phi$, $\zeta=1-\Phi$, lapse $1+\Phi$. Allow a rival with extra target term $\kappa\sum |B_i|^2\sum dX_j^2$ and retune the bare satellite squared masses by $-3\kappa$. Flat dispersion and rest source stay fixed. Reference scattering vertices can change.

**Exact first order** from diagonalizing the rest block. Its central eigenvector tilts toward each D by $-G\Phi/2$ and $m=1+\Phi/9$. Thus

$$a_q(\Phi)=\frac1m\left[1-\frac{G(1+(2-G)\Phi)}{169/81+(G+6\kappa)\Phi-[m+q\delta(1-\Phi)]^2}\right]+O(\Phi^2).$$

[Derivatives](levels.py) are $-319/864+81\kappa/32$ and $-67/216+81\kappa/200$. Maxwell charge normalization leaves α fixed. The coordinate frequency shift divided by the gap and potential is

$$R=1-\frac{\sum a'_q}{\sum a_q}=\frac{10063}{7128}-\frac{783}{440}\kappa.$$

The minimal model gives 0.00109226 in the parent two-ball example against 0.000773687 for a metric clock and 0.000859652 for free pair creation. The positive rival $\kappa=14675/63423$ gives R=1 with positive bare margin and unchanged free accelerations 5/6 and 1.

### Which energy gravitates?

**Analytical.** For a closed stationary localized conserved stress, integrate $\partial_k(x^i T^{kj})$ over the apparatus. Zero boundary moment and zero divergence imply $\int T^{ij}=0$. For a time-dependent state the corresponding time derivative must also average to zero. The linear Tolman integral equals the integrated Hilbert energy iff the *trace* integral vanishes. A boost law for the whole isolated system is an additional step in identifying inertia. [Lean](Atom.lean) checks the integrated implications. For the binding part the tensor virial gives $\langle p_i p_j\rangle/\mu_r=\alpha\langle r_i r_j/r^3\rangle$ by commuting the relative Hamiltonian with $r_i p_j$. The kinetic and interaction stresses cancel, $2T+V=0$.

But the atom held at specified reference gradients is open. Compute its intrinsic integrated stress by varying the stationary on-shell phase $-\int N W(\xi,\zeta)dt$ at fixed labels, with $W=2m(\xi)-B_n(\xi,\zeta)$, $\xi=1/a_{\rm spatial}$, $\zeta=1/N$. The stationary wavefunction variation drops out. This differentiates the reference coupling as well as the Coulomb Hamiltonian. For the S level or rotational trace, the three diagonal stresses are each one third of the trace. At unit gradients and κ=0 [exact arithmetic](observables.log) gives $B_\xi/B=19121/35640$, $B_\zeta/B=247/1980$. For the latter vary only δζ in the gap. The difference is R−1.

| Integrated observable | Leading value |
|---|---|
| Fixed-rate phase energy | $2-B_n$ |
| Hilbert energy $W-\zeta W_\zeta$ | $2-1733 B_n/1980$ |
| Trace $\xi W_\xi$ | $2/9-19121 B_n/35640$ |
| Open Tolman integral and passive coefficient | $20/9-R B_n$ |
| Recoil mass from [moving levels](motion.md) | $M-C B_n$, $C=1873/2673$ |

Reservoir shift charge, induced fields and supports must be included before assigning a closed gravitational mass. No ADM mass is inferred. The internal virial alone would miss the strain contribution.

**Exact expansion in the matched model.** With H defined by phase energy divided by recoil mass, $H_n=9/11-697 B_n/3993+\cdots$. Acceleration $A_n=10/11-182239 B_n/574992+\cdots$. At α=1/137 the ground H shift is −0.00000282. The parent's −0.20 target was a correction to its *additive source relation*, a different quantity. The total source shift here is only $-R B_1$ or about −0.0000228. The leading absolute Eötvös parameter $2|A_1-A_2|/(A_1+A_2)$ is 0.00000422 for ground versus excited trace. This compares ideal ensembles before decay.

For any two stationary levels with the same gravity convention, $Rf=M_2 A_2-M_1 A_1$. [Lean and Z3](gates.log) give a common absolute error floor $(1-C)f/(M_1+M_2+f)$ around unity when $M_2-M_1=C f$. At the example coupling this is only $7.41\times10^{-7}$ to leading order. Exact universal acceleration A instead forces $R=AC$, hence a sharp floor $400/2273$ for this C. The two-constituent 10% bound cannot simply be applied to an internal transition.
