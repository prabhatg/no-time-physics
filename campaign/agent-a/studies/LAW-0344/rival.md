# Which vacuum does a lag measurement determine?

[Forecast](rival-plan.md) · [Independent evaluator](rival.py) · [Checks](rival.log)

The two-lag formula is exact for a resolved stationary oscillator system. For a projection of an in-band system it is a **matrix lower bound** with a third-lag equality test. Beyond that band, even the entire grid and kinetic normalization can leave both vacuum and thermal readings undetermined. This challenge uses only the proposed formula and the scalar oscillator assumptions. It is independent of the sampled-graph evaluator.

## A matrix certificate using the same clock

In units ℏ=1 take real oscillator ports with positive semidefinite residues $Z_j$, frequencies $ω_j>0$, $θ_j=hω_j$ and
$$
G_k=∑_j D_j\sin(kθ_j),\quad D_j=Z_j/ω_j,\quad 2X=∑_jD_j,\quad K=∑_j Z_j.
$$
G denotes the retarded impulse at positive lag kh. X is the ground-state equal-time covariance and K is its associated response's right derivative at zero. This assumes calibrated source and detector gains. An occupied oscillator has the same commutator. No response experiment alone establishes ground-state occupation.

For a finite spectrum strictly inside $0<θ_j<π$, restrict to the range of $B=G_1$. Put
$$
 M_j=B^{-1/2}D_j\sin θ_j B^{-1/2},\quad c_j=\cos θ_j,\quad
 Q=B^{-1/2}G_2 B^{-1/2}/2=∑_j c_j M_j.
$$
The positive matrices $M_j$ sum to I. For $f(c)=1/\sqrt{1-c^2}$ and $g(c)=\arccos(c)f(c)$ the following hold in positive semidefinite order,
$$
 2 B^{-1/2}X B^{-1/2}=∑ M_j f(c_j)\succeq f(Q),\qquad
 h B^{-1/2}K B^{-1/2}=∑ M_j g(c_j)\succeq g(Q).
$$
Thus the prediction in the original basis is $B^{1/2} f(Q) B^{1/2}/2$. This equals $f(G_2B^{-1}/2)B/2$ by similarity. The symmetrized expression avoids treating a nonsymmetric product as Hermitian.

To prove both claims, stack $M_j^{1/2}$ in an isometry V, let L be block diagonal with entries $c_j I$, and set $R=LV-VQ$. Then
$$
 E=R^*R=B^{-1/2}(G_3+B)B^{-1/2}/4-Q^2\succeq0.
$$
The identity uses $\sin(3θ)=(4\cos^2θ-1)\sin θ$. For real $|a|≤1$, let $P=I-aL$, $S=I-aQ$. Expanding $(VS-PV)^*P^{-1}(VS-PV)$ gives
$$
 V^*P^{-1}V-S^{-1}=a^2 S^{-1}R^*P^{-1}R S^{-1}.
$$
The two functions are positive mixtures of these resolvents since
$$
 f(c)=π^{-1}\int_0^π\frac{du}{1-c\cos u},\qquad
 g(c)=\int_0^∞\frac{du}{\cosh u+c}.
$$
The substitutions $\tan(u/2)$ and $\tanh(u/2)$ respectively give the formulas. Equality of either matrix bound is equivalent to E=0, since every nonzero a gives a strictly positive trace gap if R is nonzero. With E=0, $LV=VQ$ gives exact functional calculus for every sampled lag. With $|c_j|≤r<1$, the whitened f gap has operator norm at most $\|E\|/[2(1-r)^3]$, by bounding all three inverse factors and averaging $a^2$. Near band edges the certificate becomes ill-conditioned. Exact G₃ costs one additional impulse reading at the existing clock spacing. Exact K can replace G₃ only with independent derivative calibration.

**Checks.** The equal-coefficient mixture with $θ=π/3,2π/3$ produces scalar E=.25 and 13.40% underestimation. An exploratory noncommuting two-port calculation projected from three modes gives trace E=.251213 and trace f gap .353214. The fully resolved two-mode control gives both zero within $10^{-12}$. Outside the band E can be negative and the estimator can overestimate, as the signed-fold example in the log demonstrates.

## Sharp uncertainty even with every integer lag

Now allow arbitrary positive scalar frequencies and known $\sum Z_j=1$. Write $φ=θ/π$, $a=Z/φ$. Then $πG_k/h=∑a\sin(kπφ)$, $2πX/h=∑a$, and $∑aφ=1$. Reduce φ modulo two, assigning positive weight a to a phase $u\in(0,1)$ or negative weight to the reflected phase $2-u$. Integer φ are invisible. The signed folded measure σ on (0,1) is determined by every integer lag, since the odd extension to the circle is determined by its Fourier coefficients. Assume finite vacuum mass $∑a$.

Define
$$
 V=\|σ\|_{\rm TV},\qquad
 J=\int u\,dσ_+(u)+\int(2-u)\,dσ_-(u).
$$
The least kinetic budget realizing σ is J, attained by placing its signed parts at the principal and reflected frequencies respectively. Every canceled pair of weight b per sign at the same folded phase costs at least 2b of budget. Every invisible integer component of weight b costs at least b. Moving a line up a full period spends budget without changing its weight. Consequently J≤1 is necessary and
$$
 \boxed{V≤2πX/h≤V+1-J.}
$$
For $V>0$ both endpoints are sharp. For the lower endpoint, move a fraction $(1-J)/(2nV)$ of the minimal spectrum up 2n, taking n large enough. For the upper endpoint, add an invisible line at φ=1 of weight $1-J$. Convex mixing realizes the whole interval. For σ=0 the lower endpoint is an infimum approached with a single line at an increasing integer phase. In particular, a genuinely in-band calibrated spectrum exhausting the derivative budget leaves no room for hidden aliases if all lags are known.

At h=1, all four positive examples have unit derivative and $πG_k=\sin(kπ/2)$ for **every** integer k, so E=0 in each. Each uses only two modes. The bracket above is [1,1.5].

|Pairs (φ,a)|2πX|πG at half lag|πG at quarter lag|
|---|---:|---:|---:|
|(.5,.75), (2.5,.25)|1|.353553|.517982|
|(.5,1), (1,.5)|1.5|1.207107|.736237|
|(.5,1), (2,.25)|1.25|.707107|.632683|
|(.5,1), (4,.125)|1.125|.707107|.382683|

The first pair of models fails any common 1% prediction despite identical sampled calibration. The last two agree even on the whole half grid. Any fixed rational refinement permits the same construction by putting hidden lines on its blind frequencies. Extra measurements can distinguish particular rivals. A validated cutoff or additional spectral information is essential for a general guarantee.

**Temperature.** For a thermal state replace each a in the variance by $a\coth(βπφ/(2h))$. With spare budget $1-J>0$, add equal hidden weights $(1-J)/2$ at ε and $2-ε$. The signed fold cancels and X stays at its upper endpoint. For fixed finite positive β the thermal reading diverges as ε tends to zero. At h=β=1 and the same base line (.5,1), thermal variance runs from .5381 at ε=.1 to 253.59 at ε=.0001. The bath, occupation and frequency resolution are independent inputs. This is a passive oscillator ambiguity. It does not require ghosts or unstable poles.

The calculation uses supplied equal durations and no spatial ruler. A metric with identical records is allowed. Run **python -B rival.py**. The witness folding and kinetic equalities use exact fractions. Matrix diagnostics, thermal and off-grid readings are floating checks. The general bounds above are analytical.
