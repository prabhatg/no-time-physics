# A signed mean can look local while individual orders fail

[Initial design](remote-plan.md) · [Extension before numerical scoring](remote-extension-plan.md) · [Tests](remote.py) · [Independent sampler](remote.cpp) · [Output](remote.log) · [Raw trials](remote.dat)

I took the event rule in [the design](plan.md) and the smooth probes of [LAW-0338](../LAW-0338/null.md) as shared inputs. I derived the fluctuation test and implemented the point sampler separately from the quantum calculations.

At density 4096, the signed remote field had calibrated **mean** below $3.56\times10^{-49}$ in absolute value. The same field has calibrated **root mean square** about **1370**. An exact rank identity explains the gap. A different limit recovers a local massive differential operator in mean square at one probe, but requires changing the smearing and mass as density grows.

## Setup

Place a probe at the origin of a unit past null square. Sprinkle a Poisson process of density ρ. Let k count the points strictly between an event and the probe. Put $q=1-ε$, $r=ερ$, and

$$
w_k=εq^k\left[1-2k ε/q+\binom k2 (ε/q)^2\right],\qquad
F(f)=\sum_i w_{k_i} f(u_i,v_i).
$$

The tested event row is $D f=f(0,0)-F(f)/(1/2+μ)$. When f vanishes at the probe the common factor drops out after local calibration. The cover comparison uses $w_k=1_{k=0}$. The fields are $uvχ(u)χ(v)$ and $b(u)χ(v)$, with smooth cutoffs defined in the initial design. We divide each response by the **ensemble mean** of the local response, keeping this factor fixed across all orders. Coordinates, density, probe and cutoffs are supplied.

## Rank covariance identity

Change variable to $y=ρv$. In the unit intensity infinite strip $0<u<1$, $y>0$ define $S_b=\sum b(u_i) w_{k_i}$, $k_i=\#\{j:u_j<u_i,y_j<y_i\}$. Take bounded b,c supported away from u=0, and finitely supported or exponentially decaying real weights w. Then

$$
\mathbb E S_b=\left(\sum_k w_k\right)\int b(u)\,du/u,\qquad
\operatorname{Cov}(S_b,S_c)=\left(\sum_k w_k^2\right)\int b(u)c(u)\,du/u .
$$

**Proof.** In a Poisson expectation of a point sum, integrate its position against the intensity and evaluate with that point inserted into an independent process. For ordered pairs insert both. These rules follow by conditioning on the Poisson count in a finite box and canceling one or two factorial factors. The one-point term follows by integrating the probability of k predecessors over y, which gives 1/u for each k. The diagonal of the product works identically with the squared weights.

For the off-diagonal term fix two horizontal positions $a<d$, write $t=a/d$ and use measure $da\,dd/(ad)$. Define $T_m=\sum_{k\ge m}w_k$, $K_m\sim\mathrm{Binomial}(m,t)$, $B_m=\mathbb E T_{K_m}$. Integrate the earlier y over each possible number m of preceding points left of d. The integral is 1/d, and the number of these points left of a has law $K_m$.

* If a comes first it contributes $w_{K_m}$. At d there are already m+1 predecessors, including a. Integrating the later gap gives $T_{m+1}/d$. The coefficient for this ordering is $t\,\mathbb E w_{K_m} T_{m+1}$.
* If d comes first it contributes $w_m$. At a the inserted d is outside the interval, and integrating the gap gives $T_{K_m}/a$. The coefficient is $w_m B_m$.

Since $B_m-B_{m+1}=t\,\mathbb E w_{K_m}$ by one more Bernoulli trial, the sum of both coefficients equals $T_m B_m-T_{m+1} B_{m+1}$. Summing over m leaves $T_0^2$. This gives exactly the product of the means. Applying the argument first to absolute weights justifies the strip limit and the rearrangements. Polarization also gives the covariance for two weight sequences on the same b. This is a second-moment statement, with no independence or Gaussian assumption about the scores.

For the signed rule $\sum w_k=0$ and $\sum w_k^2=6ε/(2-ε)^5$, from applying $(x\partial_x)^j$ to $1/(1-x)$ at $x=q^2$, for j up to four. At ε=1/2 the second coefficient is 32/81. Thus cancellation in the mean leaves a strictly positive variance. An elementary lower bound on the integral is $\log(11/9)$ from the plateau alone.

### Finite strip and failure in probability

For $0<ε\le1/2$ the envelope $|w_k|\le10 ε e^{-εk/2}$ follows by bounding $(1+4x+2x^2)e^{-x/2}$ for $x=εk$. Truncating at $Y=ρ/8$ gives an absolute tail whose squared expectation in the sense of the second moment is bounded by

$$
100 ε^2\left(\frac1{2γ}+\frac1{2γ^2}\right)e^{-γY/2},\qquad γ=1-e^{-ε/2}\ge .4ε.
$$

Indeed, at one inserted point use the Poisson generating function and $u\ge1/2$. For a pair retain only the exponential decay from the larger y and use the same bound. Integrating the single and double exponentials over width 1/4 gives the displayed coefficients. The same tail controls the difference between $S_b$ and the smooth finite-square remote field because χ equals one through 1/8 and taking a larger y cannot change an earlier rank. At ε=1/2 and ρ≥4096 the root mean square error is below $9\times10^{-12}$ before calibration.

Couple all finite squares to this one strip. The uncalibrated remote scores converge in mean square to the nondegenerate $S_b$. By [the local rectangle integral](../LAW-0338/null.md), the signed local calibration is asymptotic to $-1/(2r)$. Therefore at fixed ε the calibrated remote reading cannot converge to zero in probability. Otherwise the uncalibrated scores would converge to zero in probability too. This argument rules out a rare-outliers-only explanation.

## Numerical checks

For the chosen bump, $\int b^2 du/u\simeq.28306844$ by split Gauss–Legendre quadrature. Doubling the per-piece node count from 96 to 192 changes both integrals by less than $10^{-15}$. In 32,768 independent strip histories the signed second moment was .110899 ± .000945 versus .111830 predicted. Both signs occur, with positive fraction .49786 ± .00281. The median absolute score was .19253. Fraction with absolute score above .1 was .63858 ± .00261. All 14 checks in the log passed. Uncertainties here are one standard error over 32 independent batches.

|ρ|Signed remote RMS after calibration|Cover remote mean after calibration|Signed local mean ± SE|Signed local SD|Local sign wrong|
|---:|---:|---:|---:|---:|---:|
|4096|1369.74|273.10|.946 ± .114|3.17|38.2%|
|16384|5478.96|836.65|1.068 ± .100|3.68|41.6%|
|65536|21915.84|2711.71|1.050 ± .130|4.35|44.1%|

Remote columns use the analytic strip moments with negligible cutoff correction. The local columns use 1024 independent orders per size. Local calibration averages rectangles with side cutoffs distributed by the smooth survival function χ. For the cover the rectangle coefficient times ρ is $\log Z+γ_E-1+E_1(Z)+e^{-Z}$ for $Z=ρad$ and side lengths a,d. This follows by differentiating in Z and taking the zero limit. The signed rectangle formula uses r in place of ρ. A local reading can fluctuate in sign even when the distant-influence mean is tiny.

## A constructive limit for a different parameter sequence

**Single-probe theorem.** On this same fixed unit square take $f\in C^4$, $r=ερ\to\infty$, $r\sqrt{ε}\log r\to0$, $μ=m^2/(2r)$. Then

$$
2r(1/2+μ) D f \longrightarrow (\partial_u\partial_v+m^2) f(0,0)
\quad\text{in mean square}.
$$

For instance $ε=ρ^{-3/4}$ works. In this convention a positive μ supplies the plus sign in the displayed operator. The normalization of null coordinates matters. This theorem changes the fixed rule in the main study.

**Mean.** The Poisson mean kernel is $rP(ruv)e^{-ruv}$, $P(x)=1-2x+x^2/2$. It integrates on 1 to $[1+(r-1)e^{-r}]/2$, and on uv to $[(1+r+r^2)e^{-r}-1]/(2r)$. These follow from $\int_0^x P(t)e^{-t}dt=(x-x^2/2)e^{-x}$ and one more integration. To extend to smooth fields, decompose

$$
f=f(0,0)+A(u)+B(v)+uv[c+H(u)+J(v)]+u^2v^2 K(u,v).
$$

Here $A,B,H,J$ vanish at zero, $c=f_{uv}(0,0)$ and K is bounded. This follows by applying the fundamental theorem of calculus on both axes to f and then to its averaged mixed derivative. For A, integrate v first. The linear part of A contributes its slope times $r e^{-r}/2$. The $O(u^2)$ remainder contributes $O(r^{-2})$ by the exponential tail. The same applies to B. For $uv H(u)$ the inner integral gives $(ru)^2(1-ru)e^{-ru}/(2ru)$ as a function of u, using $\int_0^x tP(t)e^{-t}dt=x^2(1-x)e^{-x}/2$. Multiply by $H(u)=O(u)$ and integrate to obtain $O(r^{-2})$, likewise for J. The final absolute term is $O((1+\log r)/r^2)$ by integrating with $x=ruv$ and the factor $\log(r/x)$. This proves the claimed mean. For a fixed positive μ the calibrated constant response grows as $2rμ$, making a mass prescription essential.

**Variance.** For a Poisson functional F write $D_z^+F$ for the change upon adding z. The variance is bounded by $ρ\int \mathbb E |D_z^+F|^2 dz$. For a short proof, couple two copies by sharing intensity $sρ$, each having its own residual $(1-s)ρ$. Differentiate the expectation of their product in s by differentiating the finite Poisson count sums. The joint insertion minus the two separate insertions leaves the product of add-one differences integrated against $ρdz$. Cauchy–Schwarz and integration from s=0 to 1 give the bound. Polynomial growth in the point count suffices for differentiation here.

An inserted point contributes its own weighted field and increments every rank above it in both coordinates. Alongside the earlier envelope use $|w_{k+1}-w_k|\le12 ε^2 e^{-εk/2}$, by direct subtraction. For any one or two inserted sites the exponential expectation is bounded by $e^{-.4r uv}$ at one site or $e^{-.2r(uv+u'v')}$ for a pair. For two, one can keep the larger rectangle area only, at least half the sum. Additional inserted predecessors can only lower that envelope.

Let $I_j=\int_{[0,1]^2}(uv)^j e^{-.2r uv}\,du\,dv=O((1+\log r)r^{-1-j})$ by the same change of variables. Up to constants depending only on the field bound, the add-one inequality gives

$$
\operatorname{Var}(F)\lesssim ρ ε^2 I_0+ρ^2 ε^4 I_1+ρ^3 ε^4 I_{1/2}^2
=O(ε(1+\log r)^2).
$$

The terms are the new point, the diagonal of the affected sum, and its distinct pairs. Integrating z over a single affected rectangle supplies uv. For pairs its integration area is $\min(u,u')\min(v,v')\le\sqrt{uv u'v'}$. Multiplying the variance by $4r^2$ proves the result. For the remote bump alone, the exact strip variance and the tail estimate give the sharper RMS scale $2r\sqrt{6ε\int b^2du/u\,/ (2-ε)^5}$ up to an exponentially small absolute error in r.

At $ρ=2^{80}$ the signed calibrated remote RMS is approximately .000450, and the normalized mean on $u^2v^2$ has magnitude .0000437. These are analytic controls at extremely large densities. The tail bound at the first extension density $2^{28}$ is too loose to give a useful finite remote guarantee. No large-density simulation is implied.

**Limits of the inference.** The statement is for deterministic smooth test functions and a single Poisson probe. It does not supply concentration uniform in position, control of $G=D^{-1}$, convergence of quantum two-point functions, or concentration under a gravity-weighted permutation law. The source, density and two null coordinates come from a background. Neither physical duration nor length is derived. A fundamental metric with matching records remains allowed.

Run `python -B remote.py > remote.log`. The script compiles the C++17 sampler in temporary storage and regenerates remote.dat. Each row gives density (0 for strip), batch, signed score and cover score. Fenwick counts are checked against direct rectangle counts on the first four trials of each size. Exact proofs are analytical. The quadratures and empirical checks use floating point.
