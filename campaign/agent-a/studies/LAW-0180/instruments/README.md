# A charged clock whose phase measures the work of a hop

**Conditional result.** A single defect can remain perfectly parked or become a moving clock using the same Hamiltonian. A charge-dependent phase shift already distinguishes these models at short times. The measured phase is sensitive to work deposited in the polarization cloud. It cannot serve as a universal time standard without further physics. A separate static-work ruler using the parked state tests distances without an elapsed-time reading.

This internal operational reviewer received the parent Hamiltonian and knew the [LAW-0179 clocks](../../LAW-0179/clocks/README.md) and [static constraints](../../LAW-0179/ward/README.md). No LAW-0180 scores or code were shared before the [local freeze](protocol.md). The same reviewer wrote the [evaluator](test.py) and the [decoder](blind.py) executed separately on shuffled anonymous inputs. No observed data. Set J=ℏ=1 throughout, use N=1, and subtract the uniform current.

## Two arms on the same defect

At a fixed vertex x the orbital $D=(0,1,0,-1)/\sqrt2$ has ring energy zero and vanishing amplitude on the intervertex port. Thus the state with this orbital, spin up and the static cloud vacuum for the charge at x is an **exact localized eigenstate** even at unit charge. The uniform orbital $g=(1,1,1,1)/2$ has idle energy −2, but hops. Write $E_g$ for its mean energy including the common static contribution. Launch the equal superposition of D and g at x. With $K=H-E_g$, define
$$
 F(t)=\langle g,x,\uparrow,0_x|e^{-iKt}|g,x,\uparrow,0_x\rangle .
$$
The local complex coherence is $e^{2it}F(t)$. No cloud projection is needed because the D arm retains the initial cloud. From the g input alone let P be the probability of returning to the g orbital at x with spin up summed over all clouds. For analyzer phase β, the output probabilities **per launched packet** are
$$
 p_\pm=(1+P)/4\ \pm\ \operatorname{Re}[e^{-i\beta}e^{2it}F]/2,
 \qquad p_0=(1-P)/2 .
$$
Assign scores ±1 and zero to the two outcomes and every other location, spin or orbital respectively. Thus no missing return is discarded. No irreversible event counter is assumed. The magnitude of the complex mean is not a contrast normalized to selected returns.

**Neutral reference.** The 2J cube oscillator of LAW-0179 uses a normalized mode m with $R^TBm=0$. Since the hopping connection annihilates m, that oscillator remains uncoupled even with the defect present. Its equilibrium shift vanishes because m is a neutral eigenvector of the local Laplacian. A coherent pair of arms $|D,0\rangle$ and $|g,1\rangle$, second label the cube mode, has equal idle energy and directly measures F by a joint quadrature. The cube label 1 contributes $e^{-2it}$ to cancel the idle phase. This requires preparing and accessing the reference, a reversible analysis pulse and a stopping event. There is no derived autonomous pointer. Ordinary independent erasure of a fixed fraction reduces both signed means by the same real factor and cannot generate the phase shift below.

## Short-time result without a quasiparticle approximation

Let $K=K_0+V$ split the idle terms and the six directed intervertex moves. The initial state is killed by $K_0$. Each outgoing amplitude has norm 1/2, since the corner overlap is 1/2 and both spin and Wilson operations are unitary. For side L≥8 even, one and two hops have disjoint parity. Hence
$$
 \mu_1=0,\quad \mu_2=\langle K^2\rangle=3/2,\quad
 \mu_3=\langle V K_0 V\rangle=(3/2)(2+W).
$$
The corner state left by a hop has mean internal excess 2. The radiation work W is measured above the new static ground. The uniform background makes the two static self energies identical. For charge e, write $E_1$ for the static cost of opposite unit charges one edge apart. Then
$$
 W=e^2(3/2-L^{-3}-E_1).
$$
Indeed the full one-edge shift is $B^TRj/4$, of squared local Laplacian norm $4\cdot6/16$. The uniform edge component has norm squared $1/L^3$ in this metric, by the eigenvalue-two pattern of opposite edges. Removing it preserves Gauss. The two static solutions differ by the minimal displacement for the same divergence, of squared norm $E_1$. It is orthogonal in this metric to every neutral excess. The code checks the full constrained calculation on side eight. This is a statement about unbounded harmonic occupations. Bounded microscopic charge shifts need additional dynamics.

**Fourth-moment control.** The two pieces of $K^2|g\rangle$ have opposite parities. The squared norm of $V^2|g\rangle$ is at most $9+6/4+12=22.5$, from six paths home, six double steps and twelve destinations with two paths each. For $K_0V|g\rangle$ the internal second moment per normalized outgoing branch is 6, since the corner has two ring neighbors. The Wilson displacement of the static ground is coherent in the new normal modes. Its excess-energy variance is $\sum\omega^2|\alpha|^2\le4W$. The frequency bound follows by dropping the positive orthogonal projection subtracted from the phase stiffness when eliminating A. In mass-normal coordinates the squared frequency matrix is bounded by the square of the ring Laplacian, whose norm is 16. Thus
$$
 \mu_4\le M(W)=22.5+1.5(6+8W+W^2),\qquad
 |\operatorname{Im}F(t)-\mu_3 t^3/6|\le M(W)t^4/24
$$
by the spectral theorem and the fourth-order Taylor remainder. This controls the actual coupled evolution, with no series assumption at large t.

**Exact separation.** Put $d_i=4\sin^2(k_i/2)$, $s=\sum d_i$ and $z=3\sum_{i<j}d_i d_j/(16s)$ for nonzero momentum. The electrostatic symbol from the eliminated corners is $s(1-z)$, with $z\le s/16\le3/4$. By cubic symmetry $E_1$ is one third of the Brillouin mean of $1/(1-z)$ with the zero mode omitted and the full-volume denominator. The chord bound $1/(1-z)\le1+4z$ and mean s=6 give $E_1\le5/6$. Hence $5/8<W<3/2$ at unit charge. At $t=1/40$ the lower bound on Im F at charge one exceeds the upper bound at zero by more than **0.000001** throughout these volumes. [Z3 checks](checks.py) verify the rational inequality. The corresponding [finite-volume sums](moments.tsv) give gaps above .00000257. On side 64 the predicted intervals are [7.300,8.325] and [10.909,12.364] in millionths, rounded. The half-charge interval overlaps the zero-charge bound and is not used as a separation claim.

A single threshold halfway between two bounds of gap d has worst error at most $2\exp(-n d^2/8)$ for n independent scores in [−1,1]. For 5% the numerical gaps require a sufficient budget near **4.44 trillion** shots in this conservative test, before systematic uncertainty. No shots were acquired. An endpoint-control rival that adiabatically supplies the new minimum cloud instead of the sudden Wilson kick preserves the idle and static data, spin transport and second moment. It gives W=0 and requires a spatially extended rearrangement. Thus a third moment tests the actual transport rule, independently of static calibration.

## Blind timing and a separate material ruler

At e=0 the [exact Bloch sum](phases.tsv) uses both spin branches and every internal mode. Inversion gives equal helicity weights for the local spin-preserving amplitude. A separately assembled side-eight real-space exponential agrees to 1e−10. The blind phase reader reports half the argument of the two local quadratures modulo π. At L=64, t=1 it reports 1.07030349 while the cube reference reports 1. The coherent magnitude is .634146. At t=π it is .444417. Nothing identifies the number of cycles or derives the choice of J. A fundamental time parameter remains consistent. At unit charge only the moment bounds are claimed.

For distance use the exactly parked D orbital and **replace** the uniform compensator by a prescribed point charge of opposite sign. No hopping veto is needed. This changes the preparation and requires a fixed support and separately equilibrated clouds. Let G be the periodic inverse of $s(1-z)$ with zero mode removed. The work above common offsets is $E_v=2[G(0)-G(v)]$. Send only $a=E_{16}-E_v$ and $b=E_{16}-E_8$ to the reader, with 8 and 16 marked on the same axial calibration specimen. The leading Coulomb inversion is $16b/(a+b)$. This is a material electrical work comparison, without a mechanical equilibrium rod or an observed physical length.

[Ten diagonal readings](spans.tsv) with lengths 11–15, including correlated reflections, give maximum errors .63284%, .03969%, .04556% on sides 64,128,256. The nearest edge still errs by +12.067% on 256. A positive Gram matrix with unit diagonal and xy entry 1/2 preserves the standards and all energies if it has no other coupling. It changes squared spans for (3,±4,12) from 169 to 181 and 157. Thus neither a physical metric nor its emergence follows. Test a genuinely independent elastic diagonal next.

**Replay.** Run bash replay.sh with the parent dependencies. [Nine exclusions and three witnesses](checks.log) check reduced real arithmetic, including the Taylor gap. No formalization of the full Hilbert-space argument. Deterministic scores use floating-point quadratures and external sampling instants. No battery or mechanical recoil has been derived for the preparation and readout.
