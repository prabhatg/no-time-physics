# How a shared recoil can leave a phase

## A local exchange, with its costs

Assume one flat axis, free canonical momenta p and P of probe and reference, and a path bit. At a contact, a conditional exchange $K_q=\exp[iq(x-X)/\hbar]$ sends $(p,P)$ to $(p+q,P-q)$. This uses canonical commutation and translation covariance, a supplied direction and an actuator. Separation during flight requires later contact via a field or another coupling. The operator alone specifies neither its range nor its propagation. The phase of a common translation cancels. Let $D$ multiply each momentum component by $\exp[-it(E_m(p)+E_M(P))/\hbar]$. The idle branch has $D^2$. The active branch relative to it is

$$
L=D^{-2}K_qD K_{-2q}D K_q.
$$

Read from the right. With $S_qE(p)=E(p+q)+E(p-q)-2E(p)$ the residual phase on each component is
$\phi=-t[S_qE_m(p)+S_qE_M(P)]/\hbar$. A balanced analyzer with phase α reads $P(+|\alpha)=(1+\Re[e^{-i\alpha}C])/2$, $C=\langle L\rangle$, before loss. For quadratic energies and $1/m_r=1/m+1/M$,

$$
\phi=-q^2t/(\hbar m_r),\qquad d=qt/m_r,\qquad \hbar\phi=-qd .
$$

d is the signed peak separation of the two relative histories, inferred at the first reversal. Each particle returns to its coasting position and momentum at the end. The active state equals the coasting state times the same scalar for **every** motional input, even an entangled one. Hence this part of the apparatus carries no final path information. At intermediate stages it can carry almost perfect information. A stray photon, support displacement, battery, timing register, or a detector reading a path at the peak can keep it forever. Path-independent final motion does not establish erasure of those records. A late final pulse by ε leaves residual relative displacement $-q\epsilon/m_r$ and a momentum-dependent phase.

**Converse.** Suppose the two input momenta can vary independently on connected open domains. Require unit contrast for arbitrary mixtures there, for all sufficiently small q. Equal phases modulo $2\pi$ force each second difference to be constant in its base momentum by continuity. Divide by $q^2$ and take the limit for twice differentiable bands. Each Hessian is constant (use all directions and polarization in higher dimensions). Thus the dispersion must be quadratic up to linear and constant terms. Positive curvature requires a stable branch. Neither its value nor isotropy is derived. On a continuous momentum circle a periodic quadratic must be constant. At one impulse or for correlated initial momenta the conclusion fails. A periodic addition of period q is invisible to that one kick. Special relativity itself violates exact all-momentum closure for these pulses.

**Work and order.** The first kick costs $q(p/m-P/M)+q^2/(2m_r)$. A work register can shift from w to $w+E_i-E_f$ on each exchange, telescoping to w. This ideal dilation needs available levels, coherent control and no uncanceled phases. A freely evolving compensating register at exactly fixed total energy cancels the kinetic dynamical phase during the waits. A model retaining that phase needs a relative action, controlled interaction phases or an independent phase reference. Closed momentum and zero net work alone cannot supply it.

A clock-free description of the *circuit* uses edges labeled by the five conditional gates, then their inverses in reverse order. For nodes j modulo ten form the unitary $V=\sum_j|j+1\rangle\langle j|\otimes U_j$. On an input state ψ, the equal-amplitude sum of $|j\rangle U_{j-1}\cdots U_0|\psi\rangle$ divided by $\sqrt{10}$ satisfies $V|\Psi\rangle=|\Psi\rangle$. Condition on node 5 for the analyzer. An unconditional uniform node sample reaches that node with probability 1/10, with the other nine unresolved for this reading. Nothing here generates an irreversible arrival or a free reset. Recording the output before inverse computation changes the cycle and requires inclusion of that memory. Disjoint gates commute, simultaneous kicks commute in this idealization, drift and kick generally do not. The prescribed graph, gate order, equal drift phases, and endpoint are resources. [Simulation](loops.log) checks the cyclic history in a finite implementation. Ordinary timed pulses implement the same conditional statistics.

## Two probes reveal which inertia is shared

A and B have different internal controls $a,b\in\{0,1\}$. Each closed sequence puts a signed momentum $a q_A f(s)$ or $b q_B f(s-\tau)$ on its probe, and the negative sum on **one** free reference of mass M. Here f is +1 for one interval of length t, then −1 for t, zero elsewhere. During a segment propagate all momenta. Subtract the two single-control phases from the double-control phase, restoring the idle phase. All individual probe terms and the unknown initial reference momentum cancel for quadratic free motion. Writing $u=|\tau|/t$,

$$
\chi=\phi_{11}-\phi_{10}-\phi_{01}+\phi_{00}
=-\frac{q_Aq_Bt}{M\hbar}R(u),\qquad
R(u)=
\begin{cases}
2-3u&0\le u\le1,\\
u-2&1\le u\le2,\\
0&u\ge2 .
\end{cases}
$$

This is the signed overlap integral divided by t. In the first range the three contributions are $1-u,-u,1-u$. Separate free references yield zero for every delay, even with initially correlated motional states if each loop is scalar. A shared free reference returns on all four paths. After local rotations the controls starting in $|++\rangle$ have amplitudes $(1,1,1,e^{i\chi})/2$ and concurrence $|\sin(\chi/2)|$. Entanglement remains in the two controls. Tracing one out reduces the other's visibility to $|\cos(\chi/2)|$. “Without revealing the path” concerns the discarded environment. At a maximally entangling setting the partner can reveal the control in a suitable basis. Perfect independent single-probe fringes and maximal entanglement would be inconsistent.

At equal impulses, $-\hbar\chi(0)/(2q^2)=t/M$. The single-loop value $-\hbar\phi_A/q^2$ then gives $t/m_A+t/M$. The ratio $\chi(0)/(2\phi_A)=m_A/(M+m_A)$ gives a **mass ratio without seconds, metres or a numerical ℏ** under the common-action hypothesis. The signed slope of the delayed phase reads an interval fraction. For an echo delayed by $\tau=2L/c$ in the first segment, $L/(ct)=[1-\chi(\tau)/\chi(0)]/3$. A direct reference contact calibrates zero delay and a tagged return resolves the multiple branches. This echo rule assumes reciprocal signaling, conversion latency known, static endpoints and synchronization by the launch. Extra internal storage exactly mimics a longer route. A path of half the length plus storage for half the original round-trip time passes. The D-series distance ambiguity survives. d from recoil and L from an echo require an independent comparison.

For several simultaneous exchanges with incidence vectors $b_i$, inverse-mass matrix H and impulse vector q, the phase is $-t q^T B^THB q/\hbar$. The matrix is a Gram matrix when H is positive. Nonzero off-diagonals reveal shared dynamical response. Rotating the hidden factors of the Gram matrix preserves the data. Its rank lower-bounds the number of independent modes under this model, not spatial dimension. Rescaling all masses and times together leaves these recoil phases invariant. A simultaneous change of calibrated momentum and length units at fixed action gives another ambiguity. A field mode or direct two-body phase can reproduce the matrix.

## A way to cancel the ordinary signal

Exploratory extension after the gate. At $\tau=2t/3$, use equal signed kicks q. In the overlap the signs agree twice for t/3 and disagree for 2t/3. For each initial reference momentum P, **at the level of phase before averaging**, subtraction leaves exactly

$$
\chi_*=-\frac{t}{3\hbar}\,[S_{2q}E(P)-4S_qE(P)].
$$

Indeed the two same-sign increments give $E(P\pm2q)-2E(P\pm q)+E(P)$, the opposite increment gives $-S_qE(P)$. Every cubic or lower polynomial cancels. For $E=P^2/(2M)+B_4P^4$ this leaves $-8 B_4t q^4/\hbar$, independent of P. This identifies a residual sensitive to higher dispersion **without requiring an initial mean-momentum calibration** in that truncation. Individual branches may still leak a record. Products of independently averaged amplitudes generally differ from the average of the phase difference. Verify coherent closure or measure the momentum distribution and compute the actual complex amplitudes. [1,224 exact histories](dispersion.log) check the identity, including powers beyond four.

The normalized residual $J=(S_{2q}-4S_q)/(3S_q)$ uses the single-reference phase $-t S_q/\hbar$ as denominator. At rest a relativistic particle predicts $J=-(q/Mc)^2+O(q^4)$, a purely quadratic particle gives zero. A timing bias gives a response linear in delay error and odd in the product of kicks for the quadratic part. One cannot apply the equal-sign fourth-difference formula blindly to opposite signs. Reconstruct the three sign intervals separately. Compare equal-sign sequences with both kicks reversed and calibrate the signed quadratic background on either side of the zero.

## What a finite memory can hide

For finite dimension D, if $K_{-2q}=K_q^{-2}$, the loop has determinant one. A scalar loop on the entire space has phase in $2\pi\mathbb Z/D$. More strongly, consider continuous tuning from identity while the desired unwrapped phase moves from zero to $\Phi$, $|\Phi|\le\pi$. Somewhere along the scan the worst-input norm error from the target is at least $2\sin(|\Phi|/2)$. If the target-relative unitary ever has eigenvalue −1 the error is 2. Otherwise its principal eigenangles have continuous sum equal to minus D times the target phase, by the determinant and the starting value. At the endpoint one angle has absolute value at least $|\Phi|$. This is a uniform-state obstruction, including scalar phase errors. It gives no minimum observed contrast loss.

For example, shift a cyclic momentum label j by one and choose drift phases $\exp[i\phi j(j-D)/2]$. The relative loop equals $e^{i\phi}$ except at j=0 where it equals $e^{-i(D-1)\phi}$. A population w on this one state gives $|C|^2=1-4w(1-w)\sin^2(D\phi/2)$. Unoccupied exceptional states conceal the defect for the entire scan. [9,945 checks](loops.log). This obstruction assumes a continuous family, fixed dimension and balanced determinants. A single finite control phase outside the loop escapes it.
