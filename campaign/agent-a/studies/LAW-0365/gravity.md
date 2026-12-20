# When can the records themselves be matter?

[Material challenge](mass.md) · [Stress variation](stress.md) · [Interval checks](gravity.py) · [Numerical certificate](gravity.log) · [Formal reductions](Selection.lean)

## Action and sign

Use signature −+++ and c=ℏ=1 in the equations. On the **original** four-dimensional causal order set

$$
 S_g=-\frac{\ell^4}{8\pi G}\sum_x[(B1)_x+\Lambda],\qquad
 (B1)_x=\frac4{\sqrt6\ell^2}[-1+N_0(x)-9N_1(x)+16N_2(x)-8N_3(x)] .
$$

$N_j(x)$ counts predecessors with j strictly intervening points. This is the Benincasa–Dowker action normalization with chosen positive G. Under the [smooth interior mean limit](https://arxiv.org/abs/1510.04656), $B1\to -R_g/2$ for suitable test functions. Boundary terms require care even on [small causal diamonds](https://arxiv.org/abs/2007.13192). Assume compactly supported bulk variations, a limit admitting variation, and independent matter dynamics. Vary the continuum action **after** this approximation. No exact discrete field equation for an arbitrary order follows from differentiating a list of integers. The mean limit does not guarantee typical samples or that variation commutes with averaging.

For a concrete completion add a conserved current $nu^\mu$, a material action $-\int\sqrt{-g}\,\epsilon(n)$ and any independently specified radiation, gauge, source and support actions. The resulting equations are

$$
 G_{\mu\nu}+\Lambda g_{\mu\nu}
 =8\pi G[(\epsilon+P)u_\mu u_\nu+Pg_{\mu\nu}+T^{\rm other}_{\mu\nu}],
 \quad P=n\epsilon_n-\epsilon,\quad \nabla_\mu(nu^\mu)=0 .
$$

Projection along u gives $\dot\epsilon+(\epsilon+P)\nabla_\mu u^\mu=0$ for isentropic isolated matter. Orthogonally $(\epsilon+P)\dot u_\nu=-(\delta_\nu^\mu+u_\nu u^\mu)\nabla_\mu P$ plus exchange forces if coupled. A prescribed mask transfers stress to its controller. [The separate variational audit](stress.md) includes the Poisson probability derivative, the current Ward identity and the compensator exchange. A static selection rule alone supplies neither a stress in joules nor a conserved action. The action on the selected flat metric h would instead encounter the null constraint in that audit. Negative induced stiffness from [0364](../LAW-0364/moment.md) remains a failure of that completion. This action supplies the Einstein sign independently. The census and gauge ambiguity stay in the ledger.

## A common, falsifiable equation for stress and coincidences

Make one **extra hypothesis**. Each conserved carrier contributes energy μ times its mean retention. For one pilot $K\sim{\rm Pois}(\lambda)$, set $p(K)=\min(1,m/(K+1))$, with integer $m\ge1$. Let $f=\lambda E p=E\min(K,m)$, $R=d\log f/d\log\lambda$, $D=\lambda\partial_\lambda$ and $\lambda=\lambda_0(n/n_0)^s$. Thus $\epsilon=\mu n f/\lambda$. Use one fixed s throughout a compression. The same R measured in a pulse experiment predicts

$$
 w=P/\epsilon=s(R-1),\quad
 c_s^2=w+\frac{s^2 DR}{1+w},\qquad
 w^2\le s^2\lambda\,\frac{\operatorname{Cov}(Y_1,Y_2)}{E Y_1\,E Y_2}.
$$

The inequality assumes [shared pilot and conditionally independent signals](selection.md). It compares three genuinely different measurements, compression work, pilot response, and paired counts. Violations reject their joint interpretation. A detector retaining only data about inert massive particles can keep every readout and evade this prediction. Read actual compression work or a longitudinal wave.

## Exact stability interval, exploratory extension

**Claim.** Within this single-component isentropic model with finite positive intensities, positive μ and fixed power s, the null and dominant energy conditions and $0\le c_s^2\le1$ hold at every density **if and only if**
$$
 -1/m\le s\le 0 .
$$
This concerns local adiabatic perturbations. It does not guarantee nonlinear stability, positive quantum energy or viable cosmology.

Write $U=1-R=m\Pr(K\ge m+1)/f$, obtained by shifting the Poisson probabilities in $f'=\Pr(K<m)$. Give each positive integer k probability $\pi_k\propto\min(k,m)\lambda^k/k!$. Then U is the upper tail starting at m+1 under π. Differentiating any bounded mean under π with D gives its covariance with k. Hence $DU>0$, by the strictly ordered tail. Shift k by m in the tail sum to obtain
$$
 U/\lambda^m=E_\pi\{m k!/[(k+m)!\min(k,m)]\}.
$$
The integrand decreases strictly with k. Its covariance with k is negative, so $0<D\log U<m$. The leading power at zero is $U\sim m\lambda^m/(m+1)!$, giving $D\log U\to m$. At infinity $U\to1$ and its derivative decays exponentially. This sharper covariance argument emerged in independent review.

Put $s=-t$ with t positive. Then
$$
 w=tU,\qquad c_s^2=tU[1-tD\log U/(1+tU)] .
$$
For $tm\le1$ this lies between $(tU)^2/(1+tU)$ and $tU<1$. Both energy conditions hold. For $tm>1$ the bracket turns negative near zero. For s positive, $w=-sU$ and both terms in the sound speed are negative near zero where $1+w>0$. At s=0 the result is dust. This proves both directions. [Lean](Selection.lean) checks the algebraic implications using the weaker sufficient bound $D\log U\le m+U$, the pressure bound and the small-argument gap. The Poisson identities and limiting argument are analytical. [Arb](gravity.log) checks 30 boundary cases.

**Physical cost.** At any t positive the dilute limit has $\epsilon/n\to0$, $w,c_s^2\to t$. Requiring a nonzero isolated particle rest energy or a pressureless dilute limit selects s=0 within this model. Adding a positive bare rest term $M n$ costs an extra mass. It dilutes the sound speed but cannot change the sign of the pressure derivative at positive enthalpy. A uniform coldness requirement $c_s^2\le\delta$ for $0<\delta\le1$ additionally requires $t\le\delta$.

## Attraction, clustering and a quantitative alternative

For a static weak source in a locally asymptotically flat region, set the zero-source potential to zero, remove the uniform cosmological background and use $g_{00}=-(1+2\Phi)$. The 00 trace-reversed equation gives $\nabla^2\Phi=4\pi G(\epsilon+\sum_iT_{ii})$. Positive dust gives $\Phi=-GM/r$ and radial acceleration $-GM/r^2$. The null condition $\epsilon+P\ge0$ alone is insufficient. A vacuum stress has $\epsilon+P=0$ and $\epsilon+3P=-2\epsilon$. Even strictly positive null energy can coexist with outward internal acceleration.

[Nominal solar GM](https://www.iau.org/static/resolutions/IAU2015_English.pdf) and [one au](https://www.iau.org/static/resolutions/IAU2012_English.pdf) give $\Phi/c^2=-9.870628714\times10^{-9}$ and $g_r=-.00593008352$ m/s². [Enclosures](gravity.log) also check zero and a reversed signed source. This Newton comparison uses supplied constants, with no fitted anomaly.

At λ=8, m=4 take a uniform sphere of radius one au with the same nominal **bulk** GM for illustration. At half-radius, ignore all exterior support in the internal monopole.

|Closure s|w|$c_s^2$|Internal acceleration m/s²|Energy ratio when n doubles|
|---|---:|---:|---:|---:|
|+1, pilot tracks matter|−.91396|−5.40369|+.005165|1.0151|
|−4/3, comoving optical volume|1.21861|.90907|−.013805|3.5687|
|−1/4, stable boundary|.22849|.20884|−.004997|2.3274|
|0, frozen mass|0|0|−.002965|2|

The s=1 row is unstable and cannot be sustained as a free static medium. For conserved comoving n and the optical rule $\lambda\propto a^4$, one has $s=-4/3$ along expansion. Extending that relation to perturbations is an additional choice. It violates dominance at the benchmark and exceeds the sound cone at λ=12. The boundary row is a constructive alternative with an independently measurable response exponent. It no longer implements the original comoving pilot law. [Support pressure](mass.md) can cancel the integrated internal pressure contribution outside a held sample. Use interior probes and measure the support energy. Only the dust row has ordinary pressureless clustering among these examples.

The background volume rank −68 from 0364 does not set Λ. The stable boundary predicts neither cosmic acceleration nor the measured dark abundance. Earlier [adiabatic instability work](https://arxiv.org/abs/0709.1128) motivates this test. The bounded Poisson law and exponent classification are a candidate mathematical result under explicit assumptions, with no claim of priority.
