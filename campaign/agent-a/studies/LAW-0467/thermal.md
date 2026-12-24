# Two distinct ways a reaction can slow down

## Action and thermal curvature

Use natural units. $X=F e^{i\varphi}/\sqrt2$ has two canonical real components and a unit compact charge. S is a canonical real singlet. Retain the global, locked opposite rotations of LAW-0456 with $x=F^2/v^2$, $g=\mu^2/v^2$, $r_\lambda=\lambda/g$. Take

$$
V=\tfrac12\mu^2 F^2[1+\tfrac12(1-x)^2]
+\tfrac12(\mu^2-g F^2)S^2+\tfrac14\lambda S^4 .
$$

The sign of the mixed term is essential. S and the very light sterile fermion $\chi$ are odd under an internal $Z_2$. All other fields are even. The dimension-nine term is

$$
{\cal L}_{\rm ex}=\Lambda^{-5}\, S(X^\dagger)^2
\epsilon^{abc}(u^c_a d^c_b)(d^c_c\chi)+{\rm h.c.}
$$

The coefficient includes the magnitude of the Wilson coefficient by definition. No extra factorial multiplies the monomial. The two contractions are antisymmetric Weyl contractions. Three charge-conjugate quark fields make a color singlet with zero hypercharge. A single event gives $\Delta(D,A,B)=\pm(2,1,1)$ with $A=B-L$, so $D-2A$ survives either way and survives the ordinary sphaleron. The original X-number alone is approximate in the weak interaction limit. A single constant phase can still be removed by rephasing X. The signed starting excess remains a resource as in LAW-0466.

In an equilibrium massless bath each real boson contributes thermal variance $T^2/12$. Thus at the symmetric origin the leading tadpole curvature is

$$
m_{S,T}^2=\mu^2+\lambda T_S^2/4-g T_X^2/6 .
$$

For equal temperatures and $r_\lambda=1/3$ it changes sign at $T_c=\sqrt{12}v$, with mean-field $\bar S^2=(T^2-T_c^2)_+/4$. A rival with the same cold spectrum and $T_X/T_S\le1/\sqrt2$ removes the sign change. The population of the bath is an independent assumption. Even in equilibrium the transition is a leading estimate. With $y=T^2/(12v^2)$ the Gaussian average of the X Hessian including the sextic double contraction gives $m_{X,T}^2/\mu^2=3/2-9y+36y^2$. At onset $m_{X,T}^2/T^2=2.375g$, small only for suitably weak g. Resummation, running couplings, other operators, a possible earlier first-order change and nonequilibrium domains are unresolved.

A stronger constraint follows for the entire family. The [cold vacuum test](interior.md) requires $r_\lambda>2/9$ for a unique origin. Hot ordering requires $r_\lambda<2/3$. It follows that

$$
T_c^2/v^2=12/(2-3r_\lambda)>9 .
$$

**First failure.** If the only portal cutoff is $\Lambda=v$, the effective portal cannot be used at that temperature. Equality of scales does not predict its UV continuation. The scalar sextic can have a separate cutoff. With $\Lambda$ independent, the transition remains dimensionful through v and no specific reaction strength follows. We stop before scoring. The comparisons below are tests of how much is free.

## Inclusive rather than purely mean-field transfer

Setting the mean field to zero removes the six-leg amplitude proportional to $\bar S$. It leaves a seven-leg process producing or absorbing a real S. A strict symmetry forbids an odd number of odd particles in an even-to-even amplitude. It permits $\chi+S$. At leading order in the portal the following is a calculable collision benchmark.

Use massless free phase space, classical incoming distributions, no final stimulation or blocking, a common temperature, and sum crossings for one sign of charge change. This is a hybrid sensitivity calculation with quantum susceptibilities retained from 0466. It is not a full plasma rate. With $\gamma$ the equilibrium density of reactions in one direction per volume and time,

$$
\gamma=\frac{1}{\Lambda^{10}}\left[C_6 \bar S^2 T^{12}+C_7 T^{14}\right],
\quad C_6=\frac{189}{\pi^9},\qquad C_7=\frac{4851}{16\pi^{11}} .
$$

Derivation and normalization for reproducibility:

1. Sum colors and helicities without averaging the populated species. Interchanging the two down quarks gives a plus between the two spinor products after the color sign. By the two-component spinor identity their squared sum integrates to three times one squared product under the complete symmetric crossing sum. Each squared product is $4(p_1\cdot p_2)(p_3\cdot p_4)$. The color sum gives six. Differentiating $X^2$ gives a factor four in probability. Divide by $2!2!$ for the two repeated pairs when enumerating labeled crossings. This leaves 72 multiplying a representative product. A different Wilson normalization must be propagated to cold matching.
2. At total four-momentum P, $s=P^2>0$ in particle-physics signature, the massless n-body volume is $\Phi_n=s^{n-2}/[2(4\pi)^{2n-3}(n-1)!(n-2)!]$. Partition the N legs into n incoming and m outgoing with each side at least two. The Boltzmann factor is $\exp(-P^0/T)$. Divide the averaged dot product pair by $s^2$. On one side the moment for a single internal pair divided by s is $1/[n(n-1)]$. For two disjoint internal pairs together it is $1/[n^2(n^2-1)]$ after dividing by $s^2$. These follow by Laplace transforming each on-shell measure to $1/(4\pi^2 z^2)$ and taking momentum derivatives on the specified legs. Contracting one internal pair replaces two differentiated factors by the original pair times $4/z^2$, equivalent to one additional phase-space leg times $16\pi^2$.
3. With three marked legs on one side, the replacement leaves the third with mean $P/(n+1)$, to be dotted into $P/m$. With two crossing pairs use $\langle p_1^\alpha p_2^\beta\rangle=s\,g^{\alpha\beta}/[2n(n^2-1)]+P^\alpha P^\beta/[n(n+1)]$ on each side. Finally $\int d^4P\,e^{-P^0/T}\Phi_N/(2\pi)^4=[T^2/(4\pi^2)]^N$ over the future cone. [hot.py](hot.py) enumerates every labeled cut and prints the exact rational sums before powers of pi.

## From a rate to a fraction

Use the supplied [sphaleron freeze-out reference](https://arxiv.org/abs/1404.3565) $T_s=131.7$ GeV as a sharp crossing and keep $c=28/79$ as the symmetric-phase response. The [previous susceptibility calculation](../LAW-0466/history.md) gives affinity $(148 A+17B)/72$ in units $6/T^2$ for physical densities. Below the switch $A-B=1-c$ in units of initial A. Linear detailed balance gives a relaxation rate $(165/12)\gamma/T^3$. Allowing an extra conserved sterile Weyl asymmetry replaces 165 by 237. Use $H=T^2/M$ with $M=M_{\rm Pl}/(1.66\sqrt{106.75})$. These simplifications omit changes in bath species, susceptibilities and collision kernels through the crossover.

Set $t=\min(T_c/T_s,1)$. The integrated late relaxation depth and reversal fraction are

$$
\tau=\frac{165}{12}\frac{M T_s^9}{\Lambda^{10}}
\left[C_6\frac{7-9t^2+2t^9}{252}+\frac{C_7}{9}\right],\qquad
r=\left[1-\frac{17(1-c)}{165}\right](1-e^{-\tau}) .
$$

The real-S term supplies at least 39.4% of the total in this particular relativistic approximation. It need not survive to arbitrarily low temperature. Its contribution is concentrated near the upper end of the integral. A zero of $m_{S,T}^2$ differs from where the reaction rate equals H. For $T_c/T_s=0.5$ and supplied $\Lambda=4$ TeV the latter temperature is 153.1 GeV, $T_c=65.85$ GeV and $r=0.0240$. Doubling the cutoff divides the depth by 1,024. At 2 TeV the massless seven-leg integral already puts about 21% of its weight above the cutoff at $T_s$. Its numerical extrapolation is unreliable. The thermal tail test integrates $y^{2N-2}K_1(y)$ for $y=\sqrt s/T$.

For diagnosis only, invert $R=u(1-r)/(c-r)$ with $u=2f\bar e/m_p$. At the old marginal bulk energy and unit capture, the target 5.36 requests $\tau=0.24949$. At the same microscopic mass with reordered bulk it requests 0.28430. At the [finite benchmark](contact.md) it requests 0.27249. None is selected. For $T_c/T_s=0.5$, the old marginal inversion implies pre-switch washout depths 0.34, 9.92 and 141 for injection at 1.1, 1.5 and 2 times $T_s$. The earliest case probes the cutoff and is only a warning. There is no guaranteed surviving bias. Common entropy dilution cancels in a ratio after both freeze, as in 0466. Differential heating changes the transition itself. [All results](hot.log).
