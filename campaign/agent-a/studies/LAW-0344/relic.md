# One conditional gravitational production test

[Added forecast](relic-plan.md) · [Mode calculation](relic.py) · [Results](relic.log) · [Hidden mode assumptions](../LAW-0343/bridge.md)

**A ratio near 5.4 is attainable but remains unpredicted.** Use only the stable neutral real Y-line spectator with mass $m=\sqrt6\,\hbar c/k$ and $\xi=1/6$, the conformal value of the direct null mean. Its zero X residue suppresses linear X drive, but does not suppress universal gravitational production of one canonically normalized mode. This test assumes a local field completion and a specified vacuum. The sampled order has not supplied either. This is one fixed expansion history shape with a numerical control in the mass-to-expansion ratio. No other hidden continuum or interaction is included.

## Inputs and matching

Use the published [BICEP/Keck through 2018](https://arxiv.org/abs/2110.00483) 95% benchmark $r_{0.05}<.036$ with $A_s=2.10\,10^{-9}$ from [Planck 2018, Table 2](https://arxiv.org/pdf/1807.06209#page=15). For standard Einstein tensors, $P_t=2H_*^2/(\pi^2\bar M^2)$, $\bar M=2.435\,10^{18}$ GeV. Assuming $H\le H_*$ from pivot exit to the transition gives $H<4.703214\,10^{13}$ GeV, checked with Arb for the stated constants. This supplied inequality is conditional on the primordial model. The de Sitter history used below approximates the final inflationary stage and does not generate the observed scalar spectrum.

Let $u=H\eta$, $p=k_{\rm com}/H$, $\mu=m/H$, with transition at u=0 and $a(0)=1$. Prescribe
$$
a=\begin{cases}(1-u)^{-1}&u<0,\\1+u&u\ge0.\end{cases}
\qquad
\chi''+\omega^2\chi=0,\qquad \omega^2=p^2+\mu^2a^2 .
$$
The scale and first derivative match. Primes are u derivatives. The conformal scalar modes are scaled to unit Wronskian $f\bar f'-f'\bar f=i$. For incoming positive frequency and outgoing adiabatic positive frequency, up to constant phases, use
$$
f=\tfrac12\sqrt{\pi(1-u)} H^{(1)}_{\sqrt{1/4-\mu^2}}(p(1-u)),\quad
g=(2\mu)^{-1/4}e^{-\pi\lambda/4}D_{-1/2-i\lambda}
(e^{i\pi/4}\sqrt{2\mu}(1+u)),\qquad \lambda=p^2/(2\mu).
$$
These follow by substituting the Hankel and parabolic cylinder equations. The first approaches an incoming plane wave and the second has phase $-\mu(1+u)^2/2-\lambda\log(1+u)$ asymptotically. Continuity of the mode and derivative gives $n_p=|gf'-g'f|^2$ at u=0. The code evaluates the cylinder function with Tricomi U using 192-bit balls, converts to complex doubles, and combines it with SciPy Hankel values. Both Wronskians are checked at each node. The final integrals are **numerical**. Two Gauss–Legendre resolutions per piece agree within 1%. At p near zero the integrand $p^2n_p$ is $O(p^{2-2\sqrt{1/4-\mu^2}})$.

## Ultraviolet control for the stated C¹ history

Here is an independent bound on the omitted integral for $p\ge6$, $0<\mu\le.3$. Write the exact instantaneous-mode coefficients as $\alpha' = b e^{2i\theta}\beta$, $\beta'=b e^{-2i\theta}\alpha$ with $\theta'=\omega$, $b=\omega'/(2\omega)$. Initially $\beta=0$ and $|\alpha|^2=1+|\beta|^2$. Put $q=b/(2\omega)=\mu^2aa'/(4\omega^3)$. Since $0<a'\le1$, $\max q\le\mu/(6\sqrt3 p^2)$ and $\int qb\,du\le\mu/(24p^2)$ by integrating in a. The q profile increases then decreases. One integration by parts up to an arbitrary finite endpoint bounds the running supremum B of $|\beta|$ by $3\max q\sqrt{1+B^2}+B\int qb\,du$, hence $B\le\mu/p^2$.

At the final endpoint q vanishes. Integrate its derivative term by parts once more. The function $w=q'/(2\omega)$ is $3\mu^2p^2a^4/(8\omega^6)$ during inflation and $\mu^2(p^2-2\mu^2a^2)/(8\omega^6)$ during radiation. The first piece is increasing. The second has one minimum and absolute value bounded by $\mu^2/(8p^4)$. Including the jump at zero gives total variation at most $2\mu^2/p^4$. Also $|w|\le3\mu^2/(8\omega^4)$ implies $\int |w|b\,du\le3\mu^2/(64p^4)$. Thus
$$
|\beta_{\rm out}|\le\sqrt{1+B^2}\operatorname{TV}(w)+B\int(q+|w|)b\,du \le 3\mu^2/p^4.
$$
The tail of $\int p^2 n_p dp$ above P=6 is at most $9\mu^4/(5P^5)$. Relative to the computed cores it is below .0027% and .055% respectively. A smoother end of inflation changes the spectrum. The bound only controls this specified matching model.

## Abundance

Write $C(\mu)=\int p^2n_p\,dp/(2\pi^2)$. The asymptotic comoving number density is $H^3 C(\mu)$. Assume instantaneous radiation thermalization at $T=(90/(\pi^2g_*))^{1/4}\sqrt{\bar M H}$, $g_*=106.75$, and no entropy injection after the transition. The yield and late cold mass ratio are
$$
Y=\frac{H^3 C(\mu)}{(2\pi^2/45)g_*T^3},\qquad
\frac{\rho_{\rm dark}}{\rho_b}=\frac{mY}{8.17\,10^{-11}\ {\rm GeV}},
$$
using the [prior baryon calibration](../LAW-0341/dark.md). The result scales as $m^{5/2} C(\mu)\mu^{-3/2}$ on each fixed μ slice. The code's projected fraction weights the out occupations by the energy they would have at a=1, divided by the imposed radiation density. It stays below $1.3\,10^{-21}$ on the tested endpoints, an indicator only. This is not a renormalized stress tensor during creation.

|μ|Core integral before $1/(2\pi^2)$|Ratio at 966.7 GeV|Ratio at $4.834\,10^9$ GeV|Required m for 5.4|Required H|
|---:|---:|---:|---:|---:|---:|
|.1|.000866494|1.76e−14|982|6.03e8 GeV|6.03e9 GeV|
|.3|.00344087|1.34e−14|750|6.72e8 GeV|2.24e9 GeV|

These are inverse requirements, not forecasts. Both inferred k values, about $8.01\,10^{-25}$ and $7.20\,10^{-25}$ m, lie in the earlier range. The tensor upper limit accepts the entire two slices. The model costs one extra continuous parameter H beyond k, plus an incoming vacuum, expansion shape, entropy history, universal coupling and stability. The absolute expansion time, physical lengths and mass units are supplied. A fundamental metric with the same records remains viable. Changing ξ to the BD value would require new mode equations.

Run **python -B relic.py > relic.log** with the study dependencies.
