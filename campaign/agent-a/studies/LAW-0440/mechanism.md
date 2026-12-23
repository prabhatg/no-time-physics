# One response measured three ways

[Protocol](gate.md) · [Growth rule](growth.md) · [Numerical checks](waves.log) · [Physical test](tests.md)

**Conjecture.** In a settled region, the low-frequency delay of an exchange and the reciprocal static attraction measure the same separation. The return fraction that triggered growth is another reading of the same operator. This makes an independent prediction after one calibration. It does not force attraction to come from irreversibility.

## Local records and energy

At vertex $i$ a completion at depth $n+1$ needs the previous two local states and neighbors at depth $n$. Keep the ordered parent IDs and an append-only completion counter. At fixed links let $A=L+g e_0e_0^T$ for reciprocal positive conductances, $M$ positive diagonal, $D=\eta e_0e_0^T$, $g,\eta>0$. Set $g=D=0$ in the infinite bulk, with outgoing waves. An initially quiet node obeys

$$
M\frac{\phi_{n+1}-2\phi_n+\phi_{n-1}}{h^2}
+Dv_n+A\phi_n=j_n,\qquad v_n=\frac{\phi_{n+1}-\phi_{n-1}}{2h}.
$$

The center damping is locally solvable. No numerical ordering of ready nodes enters. Multiplying by $hv_n$ gives

$$
E_{n+1/2}=\frac{\|\phi_{n+1}-\phi_n\|_M^2}{2h^2}
+\tfrac12\phi_{n+1}^TA\phi_n,\quad
E_{n+1/2}-E_{n-1/2}=h(j_n^Tv_n-v_n^TDv_n).
$$

Completing the square around the midpoint leaves a difference term with matrix $M/h^2-A/4$, positive for $h^2\lambda_{\max}(A,M)<4$. Adding the exported energy to a store conserves total energy for zero drive. The two finite runs close at 1.5 and 3 energy units. Off-diagonal couplings exchange work in pairs. Supports take recoil. Moving links require work including the change in spring energy. This calculation does not pay for seed growth, storage, resets or a relativistic material support. With a quiet source the retarded solution is zero. Eliminating the static field at a fixed source minimizes $\phi^TA\phi/2-j^T\phi$ to $-j^TKj/2$, $K=A^{-1}$. Like signed sources attract in the homogeneous far field. Neither the minimizer nor the force requires a log of prior updates.

## Static random walk and phase clock

With $W_{ii}=1/A_{ii}$, $P=I-WA$ is the transition matrix killed at the anchor. The transient exterior needs no local killing. A launch at $i$ gives $K_{ij}=\sum_{n\ge0}(P^n)_{ij}W_{jj}$. The probability of ever reaching $j$ is $H_{ij}=K_{ij}/K_{jj}$ by conditioning on the first visit. Thus a probability by itself loses the local return factor. In three dimensions the mean first arrival conditioned on hitting a remote site diverges. For example the first-hit generating function is the ratio of the two visit series, with a nonzero square-root cusp at one from the common $n^{-3/2}$ tail and unequal static entries. A timed wave is a different measurement.

Use $e^{-i\omega t}$ and unwrap phase continuously from DC. For the finite network,

$$
G(\omega)=\left[A-\frac{4\sin^2(\omega h/2)}{h^2}M-i\frac{\sin(\omega h)}{h}D\right]^{-1}
=K+i\omega KDK+O(\omega^2).
$$

Define $\tau_{ij}=\partial_\omega\arg G_{ij}(0)$. Because $A\mathbf1=ge_0$, every entry of $K e_0$ is $1/g$. Hence for **every** source and receiver

$$
\boxed{K_{ij}\tau_{ij}=(KDK)_{ij}=\eta/g^2.}
$$

Changing inertia or internal links preserves the product. Changing static response changes delay reciprocally. A larger link need not increase a particular cross-response. This delay is a phase slope. Earliest possible dependence advances at most one edge per record. Exchanging finite inertias preserves the slope while changing the waveform. Changing the entire bulk inertia changes the wave speed.

## Why a three-dimensional exterior is special

In settled lattice units $a=c=1$ the outgoing resolvent has denominator $L(k)-(\omega+i0)^2+O(\omega^4)$ with $L=2\sum(1-\cos k_i)$. Take the infinite-volume limit **before** the zero-frequency limit, holding the pair fixed. At small positive frequency,

$$
\operatorname{Im}G_x=\pi\int\frac{d^d k}{(2\pi)^d}e^{ik\cdot x}\delta(L(k)-\omega^2+O(\omega^4))
\sim\frac{\pi |\mathbb S^{d-1}|}{2(2\pi)^d}\omega^{d-2}.
$$

The low-frequency shell tends to a sphere since $L=|k|^2+O(|k|^4)$. The zero-frequency Green function is finite for $d>2$ and scales at large radius as $r^{2-d}$ from the radial Laplace equation and unit flux. Only $d=3$ gives both an inverse range and a finite nonzero phase slope. In three dimensions the slope of the imaginary part is $1/(4\pi)$, independent of the pair. Restoring units and keeping dimensionless $K$,

$$
\boxed{c\tau_{ij}=\frac{a}{4\pi K_{ij}}\ \longrightarrow\ r_{ij}\quad(r/a\gg1).}
$$

A finite spring change $V$ obeys $V\mathbf1=0$. Restrict the resolvent identity to the changed sites and both probes. The slope transforms as $(I+KV)^{-1}B(I+VK)^{-1}$ with $B$ proportional to $\mathbf1\mathbf1^T$, so it stays fixed. This assumes no detached component, zero resonance or new loss. Finite inertia changes enter at second order. A finite closed box with reflecting boundary instead has a zero mode and no such outgoing slope.

**Time test.** A counter gives causal depth after a prepared launch. A phase reference and a uniform conversion $h$ turn it into duration. Varying actual launch spacing while keeping the same causal graph preserves depth and changes elapsed lab time. Overlapping packets superpose, and arrival order alone does not identify their phase. Reversing the outgoing condition changes the slope sign. A long lossless line can hide all returning energy for a finite observation. Deleting the copy operation preserves every computed transfer. There is no tested necessity for irreversible records. A count clock, an arrow of entropy production and an independently calibrated periodic clock are three distinct resources.

## Distance test and a general obstruction

Define zero self-distance separately. On four sites attach a unit anchor at 0 and resistances $r$ on 01,02 and $R$ on 13,23. Splitting symmetric and antisymmetric currents gives

$$
K_{12}=1+\frac{r^2}{2(r+R)},\qquad K_{13}=K_{23}=1+r/2 .
$$

At $r=10,R=90$, [Z3](solver.log) solves Kirchhoff's equations and gives $1/K_{12}=2/3>1/6+1/6$. With $R=r^2$ the distortion is unbounded. An infinite transient end joined only at 0 can supply the same static ground conductance. A uniform far-field ruler cannot be extended to all defects by this prescription.

A valid metric is $-\log h_{ij}$ where $h_{ij}=\sqrt{H_{ij}H_{ji}}$. The strong Markov property gives $H_{ik}\ge H_{ij}H_{jk}$ and likewise in reverse. Positive definiteness gives strict separation. This is the known [logarithmic construction](https://arxiv.org/abs/1003.3904). It grows logarithmically with physical radius.

**Stronger restriction.** No universal finite function $f(h)$ gives both a metric on every grounded passive graph and $f(h)\sim C/h$ at zero with $C>0$. Choose a line grounded at the first vertex with unit resistance to ground. For fixed $0<z<1$ choose cumulative resistances $s_i=z^{-2i}$ and hence positive edge resistances $s_{i+1}-s_i$. A unit current to ground gives $K_{ij}=\min(s_i,s_j)$, so $h_{ij}=z^{|i-j|}$. The triangle inequality forces $f(z^n)\le n f(z)$, contradicting exponential growth. Extra data, such as angular wave fronts or several frequencies, or restrictions on admissible geometries are needed. No claim rules out reconstruction from the full response matrix.
