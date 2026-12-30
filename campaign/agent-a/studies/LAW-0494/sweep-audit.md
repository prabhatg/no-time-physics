# Independent sweep check · Spatial independence must include histories

I received the proposed sweep inequality after the primary analysis. This is exploratory. Take disjoint directed rails, a predetermined itinerary of L consecutive opportunities at each fresh site, fixed opportunity duration δ relative to the laboratory calibration, equal static veto probability r and opposite phase signs with equal step magnitude θ. Tapes are independent **as whole histories** across all visited sites. Within a site one can even drop stationarity if the veto count K in the prescribed visit has mean $q=Lr$. The route cannot depend on realized vetoes.

## Sharp bound

For any independent copy K′,

$$
1-|E e^{i\theta K}|^2=E[1-\cos(\theta(K-K'))]
\ge \theta^2\operatorname{sinc}^2(L\theta/2)\operatorname{Var} K
$$

for $L|\theta|<\pi$, with $\operatorname{sinc}(x)=\sin(x)/x$. Integer support gives $\operatorname{Var}K\ge x(1-x)$ for $x=q-\lfloor q\rfloor$, by averaging $(K-\lfloor q\rfloor)(K-\lfloor q\rfloor-1)\ge0$.

A sharper bound for $L|\theta|\le\pi/2$ is

$$
|E e^{i\theta K}|^2\le1-4x(1-x)\sin^2(\theta/2).
$$

Indeed maximizing the convex squared modulus over the finite probability polytope with two equality constraints needs at most two support points a,b bracketing q. For noninteger q set $a=\lfloor q\rfloor-i$, $b=\lceil q\rceil+j$ and $h=b-a$. The exact deficit is
$\theta^2(q-a)(b-q)\operatorname{sinc}^2(h\theta/2)$. Here $(q-a)(b-q)\ge h x(1-x)$ by expansion. For $h\ge2$, $h\operatorname{sinc}^2(h\theta/2)\ge2\operatorname{sinc}^2(\pi/4)>1$. Thus adjacent support is optimal. Integer q permits a deterministic count. The local accumulator attains the bound at every L for a single visit. A full two-rail block multiplies the two independent amplitudes, so a conservative attenuation rate over complete blocks is

$$
D_{\min}=4x(1-x)\sin^2(\theta/2)/(L\delta).
$$

Unequal loads or unequal steps give a product of separate square roots. Distinct dwell lengths require the product over actual visits, leaving partial endpoints explicit. At $Lr<1$ the weak-angle floor is approximately $\theta^2 r(1-Lr)/\delta$. The scale $cr=.20823$ m/s at Earth load is where the floor starts to rise for speed $v=c/L$ above that value. It is **not an exclusion speed**. At .21 m/s the 20 s ceiling is .800, at .30 m/s it is .000302, and at 1 m/s it is $7.75\times10^{-10}$. No apparatus speed relative to a microscopic grid has been established. Spatially extended matter, stationary supports, unknown frame, variable dwell, recoil and revisits require a new mapping.

## A causal delayed-copy evasion

Let rail A have independent veto bits $A_i(n)$ on every site i and integer layer n. Make rail B use $B_i(n)=A_{i-k}(n-kL)$ for a positive integer k. All sites in **each** layer are mutually independent, and even each rail separately is independent across layers. At site $i=\lfloor n/L\rfloor$ the second arm reads exactly the first arm's sequence delayed by kL. In a hold of N layers all but $\min(N,kL)$ terms on each arm cancel. With static equal loads the exact magnitude is
$[1-4r(1-r)\sin^2(\theta/2)]^{\min(N,kL)}$.
For unequal r, copy underlying independent uniforms and threshold at each rail's own r. The interior discrepancy probability becomes just the absolute difference of the two loads' veto probabilities.

A flat reference light cone permits an independent causal link over transverse separation d if $kL c\delta\ge\sqrt{d^2+(kc\delta)^2}$, for L greater than one. Increase k for propagation margin or arrange both tapes from common earlier sources. This requires extra storage, alignment, directed correlations and a mediator or shared preparation. If delivery uses the same intermittently blocked links, its reliable arrival cannot be assumed. Preloading a finite experiment is always an extra resource. A copied veto must be defined upstream of any local readout choice, so erasing a tag cannot signal. This is a counterexample to inferring history independence from equal-layer tests, not a complete gravity model. Reverse one route, vary the velocity or delay and search for a shifted peak of cross covariance. The copy is tuned to the original motion.

[Replay](sweepcheck.py) includes 69,156 two-point checks, an Earth-load speed sweep and explicit finite index cancellations. The flat-cone minimal delay for d=3.9 μm and the illustrated subrelativistic speeds is about $1.30\times10^{-14}$ s, giving a copy boundary loss exponent around $1.72\times10^{-14}$.
