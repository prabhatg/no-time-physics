# Independent attack · putting actual gravity coefficients into the quark flow

**All four gravity fixed points fail the physical joint-branch test.** The algebraic identity survives on formal squared coordinates, including negative ones. No real interacting top–bottom pair exists in these cells. Refitting two universal constants to data would discard the gravity calculation that failed.

This review used the question and earlier work, independently of the matching code. No held-out mass enters. [Eichhorn and Held](https://arxiv.org/abs/1803.04027) parametrized the dressing in the matter calculation. To vary actual regulators we add the specific Einstein–Hilbert proper-time closure of [Giacometti, Kowalska, Rizzo, Sessolo and Zappalà, arXiv:2604.03033](https://arxiv.org/pdf/2604.03033), Eqs. 1–7, 12, 33–34 and 48–53. The failure concerns this combination. Their Sec. 4 already warns of excessively large hypercharge dressing and negative Yukawa dressing.

## Calculation

Use dimensionless G = Newton coupling times k² and L = cosmological constant divided by k². Work in their flat-background matter projection, de Donder trace weight ω=½ and gravitational gauge parameter α=0 (Landau limit) or 1 (Feynman). The Abelian gauge-fixing parameter cancels in their projection. The Schwinger proper-time cutoff is the difference at k and the UV endpoint of Γ(m,mZsk²)/Γ(m) with Z fixed when taking the regulator derivative. Compare smooth m=3 and sharp m→∞ (step at s=1/(Zk²)). No averaging over gauge choices.

Here are the complete factors used by [pt.py](pt.py). Define p=m/(m−1), q=m²/[(m−1)(m−2)], Rⱼ(x)=(1−x/m)^(j−m), hⱼ(z)=Rⱼ(4zL/(3−α)), uⱼ(z)=Rⱼ(2zL). In the sharp limit p=q=1 and Rⱼ(x)=exp(x). With real scalars S, Dirac fermions D and vectors V use (S,D,V)=(4,45/2,12), n=2D+S−4V and d=4D−S−2V. Write primes for derivatives in ln k.

~~~text
G′ = 2G + BG²                 L′ = −2L + BGL + CG
12π B = p [2 h₁(1) + 2(7α−9) h₁(α)/(α−3) − 6(3α−2) u₁(α)
            −50 u₁(1) + 4(27−7α)/(α−3)] + 2n
 4π C = q [2 h₂(1) + 6 u₂(α) + 10 u₂(1) + 2 h₂(α) − 16] − d
f_g = 3pG(1+α)/(2π)          f_y = −2pG[3 u₁(1)+2α u₁(α)]/π
~~~

Both f terms enter with **minus** signs in the matter beta functions. Taking the gauge correction as universal beyond the Abelian calculation and applying the real-scalar/Dirac tadpole to both Yukawas are assumptions. Gravity receives matter multiplicities but no running Yukawa or gauge feedback in this closure.

|Shape|α|G*|L*|f_g|f_y|Gravity θ pair|Formal gY*|Formal y_b²|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Smooth|0|2.52183|−4.15985|1.80613|−.50744|1.39255, 3.59978|6.46053|−13.9349|
|Smooth|1|1.03788|−1.96156|1.48665|−.93052|1.30237, 3.31012|5.86136|−24.9675|
|Sharp|0|4.71245|−6.56256|2.25003|−.00001795|2.00018, 3.99983|7.21087|−.72265|
|Sharp|1|1.97831|−3.06816|1.88915|−.013620|1.96354, 3.98662|6.60733|−.96481|

The [replay](pt.log) reproduces the trends of their Fig. 3. Max minus min gives 3.67457 in G*, 4.60100 in L*, .76338 in f_g and .93050 in f_y. At fixed off-shell G=1, L=−4 the f_g range is .47746–1.43239 and f_y ranges from −.35514 to −.000641. Thus both direct projection and motion of the gravity fixed point matter. Negative L* suppresses the sharp tadpole exponentially. This UV parameter has no direct interpretation as the observed cosmological constant. One extra neutral real scalar (S=5) shifts f_g to the range 1.54037–2.57144 without any direct change of the one-loop hypercharge coefficient. All four branch failures persist. This is a dark inventory check only.

## Physicality before invariance

Let X=gY² in the SM convention Q=T₃+Y, Y₀=16π² f_y. For the putative interacting Abelian solution X=16π² f_g/(41/6), setting weak and color couplings to their Gaussian UV values gives 6 y_b²=Y₀−X/12. The tadpole is negative for positive G in every cell. Z3 excludes nonnegative squared solutions of both divided Yukawa equations. Even reducing f_g to its phenomenological value while keeping that sign would fail. The formal ratio 3(y_t²−y_b²)/X has zero spread and equals one. Its physical spread and low-energy top interval are **undefined** in this panel. Even the formal gY* values make a one-loop truncation questionable.

For θ equal to minus the flow-Jacobian eigenvalues both gravitational directions are relevant. On the physical matter Gaussian branch the full seven-variable system adds three relevant gauge directions with θ=f_g and two irrelevant Yukawas with θ=f_y. Vanishing Yukawas remain zero in the multiplicative truncation. At the formal nonzero hypercharge root consider also the face with top alone interacting. The bottom slope there is (X/18−2Y₀/3)/(16π²)>0, so it pins bottom to zero. If only bottom interacts the top slope is negative and a top direction is free. These signs are checked in the solver. No critical exponents of an imaginary quark pair count as predictions.

The matter tadpole approximation has no demonstrated dominance for these large |L*|. The source's Sec. 4.3 explicitly warns about omitted diagrams and sign changes. Compare [Riabokon, Schiffer and Wagner](https://arxiv.org/abs/2508.03563) for a distinct gauge-sector calculation. This panel cannot exclude asymptotic safety in larger truncations.

## Numerical certificate

Eliminate G=−2/B. The remaining equation is F(L)=2BL+C=0. For L≤0 each threshold factor is in [0,1]. At α=0 or 1 the brackets give 12πB≤−16p+2n<0, 12πC≥−48q−3d. Z3 excludes roots below −32 with these envelopes. On [−32,0] adaptive Arb boxes prove either F excludes zero or its derivative is strictly negative by first-degree interval series. Hence every zero would cross downwards. Opposite endpoint signs imply exactly one. Bisect 130 times with certified signs. Evaluate the two-dimensional Jacobian including both L derivatives and bound its eigenvalues by the quadratic formula. Each reported quantity before decimal rendering has radius below 10⁻²⁷ at 196-bit precision. This certifies the stated negative-L branch of the printed equations. It supplies no truncation-error estimate.
