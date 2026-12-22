# Error budget and the masked test

[Protocol](protocol.md) · [Review extension](extension.md) · [Sweep calculations](study.py) · [Numbers](study.log) · [Alternative solver](nodal.log)

## One paired sweep

Each trial returns a complex vector y, switched minus reference forward transmission on N=201 frequencies. Denote the two fixed templates by a and b, straight and crossed. Use real inner product $\langle x,y\rangle=\Re(x^\dagger y)$, $D=\|b-a\|$, $u=(b-a)/D$, and score $T=\langle u,y-(a+b)/2\rangle$. Call crossed for T positive, straight for negative, unresolved at zero. With independent centered Gaussian errors of standard deviation $\sigma=.01$ per quadrature on the **difference**, T has mean ±D/2 and SD .01. If the two settings contribute equally and independently their individual SD is $.01/\sqrt2$. This is a declared instrument scenario.

The log likelihood ratio crossed/straight is $DT/\sigma^2$. With point hypotheses it is also the log Bayes factor. Each wiring costs the same one discrete choice. Prior odds of 1 give the stated decision. Expected log evidence in favor of the true wiring is $D^2/(2\sigma^2)$. Under a hypothetical continuous interpolation $a+x(b-a)$ the Fisher information is $D^2/\sigma^2$, rank one. For the two actual discrete choices use the likelihood ratio or the KL divergence. For an ensemble with crossed fraction w the Fisher information per specimen is the integral of $(p_1-p_0)^2/[(1-w)p_0+w p_1]$. It vanishes at passive equality and approaches $1/[w(1-w)]$ for perfectly separated labels. An unbounded free complex response per frequency can absorb the difference completely. The primary test fits no such nuisance. Both origins share the wiring prior and likelihood, so integrating that choice leaves origin Bayes factor one and zero Fisher information.

An RMS bias bound r per difference template gives an exact projected margin $m=D/2-r\sqrt N$. Opposite shifts along u attain it. Equal-radius uncertainty balls touch when $r=D/(2\sqrt N)$. For positive margin the midpoint rule has worst directional error $\Phi(-m\sqrt n/\sigma)$ for n independent pairs. For size .05 and power .90 a directional rule uses threshold $-m+z_{.95}\sigma/\sqrt n$, giving $n=\lceil[(z_{.95}+z_{.90})\sigma/(2m)]^2\rceil$. The locked midpoint requires $n=\lceil(z_{.95}\sigma/m)^2\rceil$ to control both errors at .05. If m is nonpositive no sample size suffices uniformly. Bias does not average away.

|Model, both lengths in mm|D|RMS separation|Information of interpolation|Largest r before overlap|Pairs at r=.005, directional / midpoint|
|---|---:|---:|---:|---:|---:|
|Ideal nodes 100|1.05064|.07411|11038|.03705|1 / 1|
|Ideal nodes 200|.86599|.06108|7499|.03054|1 / 1|
|Junctions 100|1.05537|.07444|11138|.03722|1 / 1|
|Junctions 200|.84501|.05960|7140|.02980|1 / 1|
|Junctions 200, only 1.50 GHz|.02850|.02850|8.12|.01425|3 / 4|

One full pair means two complex sweeps or 402 forward frequency readings. The last row has single-pair worst midpoint size .17750, versus .07709 without bias. Eleven adjacent tones centered at 1.5 GHz reduce it to .00001374 in that model. Numerical zeros and ones in the log include underflow or rounding. Under the full-band independent Gaussian model both error tails at r=.005 are below $10^{-200}$ for either junction case. These extreme values reflect assumptions and are inappropriate as equipment performance claims.

**Correlations.** Single-sweep variance along u is $u^T\Sigma u$ in real stacked coordinates. Common additive I/Q offsets partially cancel. For any joint Gaussian covariance with each quadrature SD bounded by .01, the sharp upper SD is $.01\sum_i(|\Re u_i|+|\Im u_i|)$ by perfect sign alignment. [Computed worst errors](nodal.log) at r=.005 are .0004834 and .006292 for the two junction lengths. This bound allows arbitrary within-pair correlation. Coherent drift across repeated pairs, non-Gaussian tails or state leakage require a new validation. There is no Gaussian tail guarantee from variance alone.

## Translating a component specification

For fixed passive J let P and Q be nominal and true bond matrices, each of norm at most q<1. The feedback difference factors into

$$
S(P)-S(Q)=J_{ei}(I-PJ_{ii})^{-1}(P-Q)(I-J_{ii}Q)^{-1}J_{ie}.
$$

For unit drive the right factor produces the internal outgoing field f. Passivity gives $\|f\|^2+\|y\|^2\le1+q^2\|f\|^2$. Apply the same reasoning to the adjoint network on the left. If each edge block error is at most δ in spectral norm then block diagonality gives $\|P-Q\|\le\delta$. Per transmission the bound is $\delta/(1-q^2)$. Differencing two settings doubles it. Thus q=.9 and δ=.000475 suffice for r=.005 if the junctions are exact. The sufficient δ thresholds for midpoint size .05 are .003426 and .002721 for the two junction models, taking the rounded equality from [the log](study.log) as an approximate boundary. This estimate is conservative. A pure matched path of amplitude .9 at 2.5 GHz would require delay error at most about .034 ps to meet the first bound by phase alone. Real junction and calibration errors must be propagated separately or bounded end to end. No such certification exists here.

## What can defeat the test?

The following rows give projected means for the 200 mm junction design. Size is $\Phi(T_0/.01)$ and power is $\Phi(T_1/.01)$ with the entries understood as mean scores. The first six systematic rows each have size below $10^{-100}$ and power above .999999. A low false positive rate alone can mask a failed classifier.

|Change in isolation|Straight mean|Crossed mean|Effect|
|---|---:|---:|---|
|Inverter +5 degrees|−.4171|.4172|Pass|
|All bonds +10 ps|−.4133|.2360|Pass|
|All bonds 5% extra amplitude loss|−.4399|.0793|Pass with reduced margin|
|Switched trace gain ×1.1|−.4499|.4796|Pass|
|Switched trace delayed 50 ps|−.4054|.3817|Pass|
|Constant-amplitude delay fit, junctions retained|−.3798|.4089|Pass|
|Inverter +90 degrees|−.5337|−.5745|Power below $10^{-100}$|
|Use 15 ps true access with 5 ps calibration|−.4662|−.3093|Power below $10^{-100}$|
|Fit ideal nodes to true loaded junctions|−.4406|−.0630|Power $1.53\times10^{-10}$|

The last mismatch has power $1.30\times10^{-166}$ for 100 mm. A delay of the switched trace alone reaches a score zero at +142.68 ps for straight and +202.18 ps for crossed on 100 mm with junctions. For 200 mm the crossed root is +179.57 ps. These are nearest sign changes found by a 1 ps grid over ±500 ps with root refinement. A projected ambiguity need not be equality of the entire trace. Check residuals.

## Masked software test

[Generator](mask.py) · [Classifier](classify.py) · [Committed choices and key digest](https://github.com/prabhatg/no-time-physics/commit/8a2dfe84038549c6ce4332cf1f8376e9fb70b69a) · [Revealed seed](reveal.txt) · [Every label and decision](mask.log)

The generator used a private draw of 32 bytes for 128 fair bits and a separate fixed pseudorandom stream 424 for perturbations and noise. For each specimen draw 14 independent uniform offsets within ±2 ps, 14 independent extra amplitude losses in [0,.01], and one uniform inverter error within ±5 degrees. Same components in both states. The classifier read masked y and knew line type. The original ideal-node experiment got 34/34 straight and 30/30 crossed for 100 mm, 29/29 and 35/35 for 200 mm. No omissions. Under independent draws with a common rate within line, zero errors in 64 gives a one-sided 95% binomial upper limit .04573 per length on mixture error. For the smallest class 0/29 gives .09814. These runs alone do not certify 5% size in every class. The generator and classifier shared a workspace and circuit code. This tests the pipeline with labels withheld by procedure. No independent custodian, physical switch or instrument noise record was involved.
