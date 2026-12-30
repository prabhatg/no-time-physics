# A clock that runs to its own receiver

## The hardest version of the question

A pulse supplier can hide both a timing reference and work. Let one excitation start at the first of N sites. Its passage moves a control through an ordered set of contacts. It can reverse any number of times. A receiver on site N transfers the excitation into an outgoing field. Completion is the first emission. There is no stop gate or sampling at a selected endpoint time. Ask if every possible output time can carry the same path-independent state while the motion imparts a phase. An observer can collect the output without resolving its time. The field can retain temporal information anyway.

We start within ordinary quantum mechanics. The clock circuit is finite. The irreversibility of an ideal first emission requires a continuum or a further approximation. Use $N\ge2$, nearest-neighbor hopping $-J$, $j=J/\hbar>0$, receiver rate κ and $K=\kappa/j$. Measure time in units $1/j$ and site energies in J. Conditional on either control value b,

$$
A_b=-iH_b-KP_N/2,\quad U_b(s)=e^{A_b s},\quad
f_b(s)=\sqrt K\,\langle N|U_b(s)|1\rangle,\qquad
C=\int_0^\infty f_0(s)^* f_1(s)\,ds .
$$

$H_b$ is a dimensionless Hermitian tridiagonal matrix, with nonzero hoppings. $P_l$ projects onto l. A common carrier energy has been removed. The no-emission norm decreases at rate $|f_b|^2$. A dark eigenvector must vanish at N and then successively on every site. Thus emission has probability one. At finite cutoff S the unresolved probability is $\|U_b(S)|1\rangle\|^2$. Missing detections must remain in the denominator. The output port of the balanced control analyzer has $P(+|\alpha,\text{launch})=(1+\Re[e^{-i\alpha}C])/2$ for full collection. For pure launches the optimal path distinguishability in the outgoing field is $\sqrt{1-|C|^2}$. This includes phases between different arrival times. Equal intensity traces are insufficient.

A stationary microscopic completion couples the last site to a waveguide by a time-independent excitation-exchange Hamiltonian $\int d\omega\, [h(\omega)b^\dagger_\omega a_N+\text{h.c.}]$ with free Hamiltonian $\int d\omega\,\hbar\omega b^\dagger_\omega b_\omega$. The joint Hamiltonian conserves energy and excitation number. A broad flat spectral density around a supplied positive carrier, vacuum input and absorbed frequency shift give the Markov generator above. No exact flat bath from minus to plus infinity is proposed as a ground-state theory. In a finite closed device returns invalidate an irreversible count at arbitrarily late times.

## An exact separation between transfer phase and energy phase

**Link phases survive.** Put a conditional unitary on each forward hop, its adjoint on the reverse. The block-diagonal transformation at site l by the ordered product from the entrance to l removes every link unitary from the Hamiltonian if the on-site terms are scalar in the carried space. The receiver sees exactly the ordered product, independent of the walk and its reversals. A sign on one bond gives a relative π on emission. Every return across the bond cancels the last operation. A control basis and comparison at the receiver are necessary, since an open-line phase by itself can be gauged away. This is the unitary transport mechanism of a Hamiltonian history clock. The gate matrix is supplied.

**Conversely, on-site energies cannot hide a nonzero phase in this class.** Suppose $|C|=1$. Equality of normalized inner products requires $f_1=e^{i\phi}f_0$ almost everywhere. Up to common factors, the retarded end-to-end transfer at complex frequency z is

$$
F_b(z)=\frac{\prod_{\ell=1}^{N-1} h_{\ell,b}}
{P_{N,b}(z)+ i K P_{N-1,b}(z)/2}.
$$

Here h are signed forward hopping matrix elements, and $P_l$ are monic characteristic polynomials of the first l sites without the receiver. This follows by expanding the endpoint cofactor and the terminal diagonal. Identical transfer up to phase implies identical monic denominators. Real and imaginary coefficients separately give $P_N$ and $P_{N-1}$ for known common K. Polynomial division of $P_l=(z-e_l)P_{l-1}-|h_{l-1}|^2P_{l-2}$ recovers $e_l$, the positive squared hopping and the preceding polynomial. Iterate to the input. Only the product of link phases can differ. This uses all outgoing temporal modes, a common origin and carrier, the specified input and a single monitored terminal with no parasitic ports. It does not cover networks with loops, general mode mixing, selected click windows or a supplied control-dependent launch phase.

This answers the work objection of [LAW-0496](../LAW-0496/model.md) in a restricted autonomous geometry. Implement relative impulses by links $e^{iq(x-X)/\hbar}$, with compensating momentum on X. Undo the links in the site basis. At each partial sum Q the on-site energy changes by
$Q(p/m-P/M)+Q^2(1/m+1/M)/2$ plus any battery shift. The target and reference conserve their total momentum. The transient work comes from the stationary controller, altering its propagation. A compensating work register that tracks the negative of this entire shift, including free phases, restores equal propagation. The commuting kick product is identity when Q returns to zero. The relative dynamical phase is then also zero. If the register is imperfect, distinguishable motion, emission or battery states can remain. Prescribing equal elapsed intervals independently would change the experiment.

[Example](arrival.log) with six sites, K=2, $\hbar=j=m_r=1$, q=.25, four internal offsets +q,+q,−q,−q and initial relative p=0 gives phase −.11913 rad and visibility .98382. Compensating half gives −.06169 and .99553. Full compensation gives zero and one. At p=1 with no compensation visibility falls to .90175. The fixed-wait quadratic phase of the previous study had no such dependence. These are simulations.

## Clock and mass from the same hopping

In the unperturbed uniform chain put $X=\int U P_1 U^\dagger ds$. Substitution into $A X+X A^\dagger=-P_1$ gives
$X_{ll}=t=1/K+K/4$ for $l<N$, $X_{NN}=r=1/K$, $X_{l,l+1}=-i/2$, the conjugate below, and zero elsewhere. Thus

$$
\langle T_N\rangle=\frac{N}{\kappa}+\frac{(N-1)\kappa}{4j^2}.
$$

The optimum for fixed N is $\kappa=2j\sqrt{N/(N-1)}$. The **increment** in mean arrival when adding a site is minimized at $K=2$. With lattice pitch a, the corresponding infinite periodic bulk has $E(p)=-2J\cos(pa/\hbar)$ and positive low-momentum inertia $m_*=\hbar^2/(2Ja^2)$. At matched extraction,

$$
\langle T_{N+1}\rangle-\langle T_N\rangle=1/j=2m_*a^2/\hbar.
$$

A timing difference and a curvature measurement test the same coupling. At other K the ratio to this prediction is $1/K+K/4\ge1$. A curvature mass, a ballistic speed and a waiting time are different observables. The localized launch occupies the entire band. The earlier formula uses the band bottom for the independent mass experiment. A test measuring both probes the hypothesis of a common cosine dispersion. The chain supplies numbered positions, one-dimensional adjacency and a preparation. Actual metres need a, seconds need j or another clock, and a reference carrier sets energy. A stationary eigenstate has no localized start. Halving a and holding J fixed preserves every site-time distribution but changes the span and the inferred mass by factors 1/2 and 4. An extra storage site can mimic a route increment. Use an independently measured momentum fringe and a second mapped route to separate the two.

## A sharp price for an energy-generated phase

Exploratory result following the gate. Compare the uniform chain with one perturbed by the real diagonal $\epsilon\,{\rm diag}(u)$ in units J. Let $\tau={\rm diag}(X)$, $V=|C|$. At fixed finite N,K and fixed profile u,

$$
\arg C=-\epsilon\,\tau^T u+O(\epsilon^2),\qquad
1-V^2=\epsilon^2 u^T G u+o(\epsilon^2).
$$

For any such profile with nonzero phase slope,

$$
\boxed{\lim_{\epsilon\to0}\frac{1-V^2}{(\arg C)^2}\ \ge\ \frac{2}{K^2+2}.}
$$

At K=2 the coefficient is **1/3**, for every uniform length N. It is attained by placing equal shifts at the entrance and exit. An actual internal recoil sequence constrained to zero shifts at both ends usually pays more. This is a local statement. Replacing the limit by a finite-phase inequality is unwarranted.

**Proof.** Let $Y_i=\int U^\dagger P_i U\,ds$. Differentiate the normalized output waveform with respect to each site energy. A derivative inserts $-iP_i$ at an intermediate time. In its pairwise inner product integrate over the output time after the later insertion using $\int U^\dagger KP_N U\,ds=I$. The two time orderings then give

$$
G_{ij}=\Re[(XY_i)_{jj}+(XY_j)_{ii}]-\tau_i\tau_j .
$$

The subtraction projects out the common phase direction, so G is positive semidefinite. The first derivative of C is $-i\tau_j$ by the same integration. In this real symmetric chain $Y_1=\bar X$, $Y_N=I/K$. The equation $A^\dagger Y_j+Y_j A=-P_j$ gives $(Y_j)_{11}=\tau_j$ by the definition, $(Y_j)_{NN}=r$ by trace, and the two end current equations. In particular $\Re(XY_j)_{11}=t\tau_j-\delta_{1j}/4$ and $\Re(XY_j)_{NN}=r^2-(1-\delta_{Nj})/4$. Also $(X\bar X)_{jj}=\tau_j^2-\deg(j)/4$. Hence

| Gram entry | j before N | j=N |
|---|---:|---:|
| $G_{1j}$ | $t^2-1/2$ | $r^2-1/4$ |
| $G_{Nj}$ | $r^2-1/4$ | $r^2$ |

Set $w=(2K,0,\ldots,0,K^3/2)/(K^2+2)$. Then $\tau^Tw=1$ and $Gw=2\tau/(K^2+2)$. Expand $(u-w\tau^Tu)^TG(u-w\tau^Tu)\ge0$. This proves the bound and attainability without matrix inversion. [Lean](Work.lean) verifies the endpoint algebra and final quadratic implication. The Green function argument and the derivative identity above are analytic. [Independent numerical method](arrival.py) differentiates the cross evolution equation directly, solves for the minimizing vector and checks against finite shifts. The mathematical reviewer separately confirmed both endpoint columns.

**How to evade it.** Nonuniform hopping changes the best coefficient. For four sites with hoppings $(1,x,1)$, $K=2$, put $z=x^2$. The reviewer obtained $c=1/(1+z+1/z)$ and a minimizing profile $c(2,z-1,1-z,z+1/z)$ with mean $z/2+1/z+2$. Solving the response equations independently at seven x values confirms this formula there. At $x=\sqrt2$ the mean stays 3.5 while the coefficient falls from 1/3 to 2/7. This rival needs a stronger central bond and a negative local shift. As x approaches zero the cost can approach zero at diverging mean time. Large K in a uniform chain likewise slows extraction through strong monitoring. Finally a pure link twist has zero loss at any phase. Thus neither a fixed mean clock rate nor conservation alone supplies the bound.

**Repeated use.** With n independent fresh launches, no other correlations and the same accumulated control, $C_n=C^n$. At a fixed small total phase Φ, splitting it equally permits the leading cost to fall as $2\Phi^2/[n(K^2+2)]$ with the optimal profile. Cauchy shows equal splitting minimizes the sum for a fixed n. This consumes n prepared packets and n captures. Coherent reuse of a single spectral sample instead gives an average of the nth power. The [band calculation](band.log) shows the difference. The receiver has learned the completion time even if it learned nothing about the path. Erasing that record as well would remove the tick.
