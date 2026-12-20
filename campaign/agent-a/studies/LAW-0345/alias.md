# Independent attack · How much can two clocks hide?

[Forecast](alias-plan.md) · [Exact evaluator](alias.py) · [Results](alias.log)

Take a scalar port coupled to independent positive harmonic oscillators in their ground state. Set ℏ=1. With angular frequencies ω, write

$$
G(t)=\sum D_ω\sin(ωt),\quad Z_ω=ωD_ω>0,\quad
\sum Z_ω=1,\quad X=\tfrac12\sum D_ω,\quad
2W_s=\sum Z_ω/(s^2+ω^2).
$$

A port with components $\sqrt{Z_ω}$ realizes each witness with unit kinetic coefficient. There is no loss, missing response or hot preparation. Only this port is visible. Both clocks use external regular ticks in common units. Work requires a calibrated decaying source and a measurement of total energy delivered. Clocks alone supply neither resource.

## One pole and three poles

Let $a=1,b=1/\sqrt2,c=1/2$ and $M=a+b+c$. Compare one frequency M with three frequencies $a+b-c,a-b+c,-a+b+c$, all positive. Each line carries $D=1/M$ on its side. The three frequencies sum to M. The difference of the impulse responses, single minus triple, is

$$
-4\sin(at)\sin(bt)\sin(ct)/M.
$$

The overall sign just orders the two rivals. All separate readings at $nπ$ and $nπ\sqrt2$ agree exactly, even with the derivative at zero. Their vacuum readings differ by a factor of **three**. The doubled work at rate 1 separates them, 0.17031944 against 0.53313786. A mixed delay $π(\sqrt2-1)$ also separates them by 0.841924 in absolute response. Permitting arbitrary positive differences of ticks from the two clocks supplies a dense set of delays, which fixes continuous G. Having two separate sampling grids need not permit such launches and stops.

## Any finite set of grids and rates

For finitely many spacings $h_j>0$ and m distinct positive rates $s_i$, put $p=2m+2$, and define

$$
 B(t)=\prod_j \sin^p(πt/h_j),\qquad F(t)=B(t)\sin(ct),\qquad
 H(t)=\prod_i(s_i^2-\partial_t^2)F(t).
$$

Take at least one grid. H vanishes on every grid because F has zeros of multiplicity at least p. Also $H'(0)=0$. Collect H as $\sum d_ω\sin(ωt)$ over positive frequencies. For every selected rate,

$$
\sum \frac{ω d_ω}{s_i^2+ω^2}
=\left[\partial_t\prod_{k\ne i}(s_k^2-\partial_t^2)F(t)\right]_{t=0}=0.
$$

Split d into its positive and negative parts, reversing the latter's sign. Divide both by the same positive kinetic sum $\sum_{d_ω>0}ωd_ω$. This realizes positive spectra matching all named inputs. To see that their X can differ, write B as a constant plus finitely many cosines. The constant is positive since B is the square of a nonzero real trigonometric polynomial. As $c\downarrow0$ the two sine lines from each nonconstant cosine have opposite signs and their contributions to $\sum d_ω$ cancel in the limit. The central line contributes the constant times $\prod s_i^2>0$. Thus sufficiently small positive c works. This is a finite construction for every finite protocol, with no fixed upper bound on mode count across protocols.

Even finitely many specified hard cutoff times T for the exponential drives can be protected by adding spacings T. The truncated work kernel acquires the factor $1+e^{-2sT}-2e^{-sT}\cos(ωT)$. Its cosine contribution evaluates the same derivative above at T, also zero. A fixed finite selection of mixed impulse delays can likewise be included. These are analytical extensions, outside the numerical forecast.

## Two-rate test

For the same two clocks, $s=1,2$ and $c=1/64$, the 25- and 24-line baths have identical doubled works 0.03237836344 and 0.02787043568 respectively by rate. Their X values are 0.08691621 and 0.08667252. At rate 3 the doubled work difference is $4.40190\times10^{-6}$, requiring absolute error below half that per reading for disjoint symmetric error bars. The evaluator uses the binomial expansion with an irrelevant common scale, exact arithmetic in $\mathbb Q(\sqrt2)$ and a separate floating check of 128 samples per clock.

This attack uses the proposed port equations with an independent construction and evaluator. It limits generic inversion, leaving the exact invariant-subspace test intact. At two rates the second pair shares a detectable failure of single-pole closure. Continuum work data, a justified mode bound or additional ports are materially stronger resources. No quantum state selection follows from the commutator alone.
