# Record-only clocks and distance

[Forecast](protocol.md) · [Algorithm and replication](records.py) · [Primary trials](trials.tsv) · [Distributions](records.log) · [Estimator derivation](../LAW-0387/tests.md)

Use the same prepared probes and receiver as #819. The power host has $a(t)=(3t)^p$, $D=4+4p$. Independent random colors each have expected N/2 events. In the first, estimate $c(D)=\prod_{j=0}^3(D-j)/(2D-j)$ by half the comparable fraction of disjoint pairs. Invert for D. In the other, read nested predecessor counts M and total n at prepared tags whose true ages are 1/3, 4/9, 5/9, 2/3 and .72. The reader gets counts alone. Use $(M/n)^{1/\hat D}$ for each age and score the first gap divided by the span from tag 0 to 3 against 1/3. These are relative conformal gaps. Absolute proper duration still needs the host law and a reference. The simulation samples the exact independent-pair and nested-increment laws, without constructing a billion-node adjacency matrix.

The independent transmission experiment draws J pulses through the earlier aperture with empty fraction E/J. Multiply $4E/(J\sqrt\pi)$ by the square root of $\int_0^1 6u(1-u)(1+u(R-1))^{\hat D-4}du$ using the ratio R of inferred ages 3 to 0. Target one, absolute error below .03. Pulse preparation and the order interval statistics are assumed. This test does not measure the proposed internal chain. Seeds [388,host,log₂N,trial], extra 1 for pulse. The two shot budgets share the first quarter of the larger stream. All 32 primary matter trials per row are visible. Missing is failure.

|N|Shots|Pass /32|Mean|10%, median, 90%|Integrated pass ± Monte Carlo SE|
|---|---:|---:|---:|---|---:|
|2²⁸|32,768|25|1.00166|.97261, 1.00187, 1.03108|.73049 ± .00048|
|2²⁸|131,072|29|1.00245|.98101, 1.00277, 1.02376|.85588 ± .00070|
|2³⁰|32,768|26|1.00160|.97265, .99659, 1.03001|.81438 ± .00018|
|2³⁰|131,072|31|1.00299|.99045, 1.00412, 1.01839|.96733 ± .00019|

The final exact binomial interval is [.8378,.9992] at 95%. The prior 18/32 became 25/32 on a new seed at equal cost. The integrated baseline remains 73%. Only the change against that baseline measures added resources. For 100,000 independent record preparations per exposure integrate out the pulse binomial with the exact CDF. Quadrature orders 20 and 32 agree within $10^{-9}$. The record SD goes from .01727 to .00863. Shot relative SD falls from .02055 to .01027 as $\sqrt{(1-q)/(Jq)}$, $q=.067413726$. The fixed aperture leaves limiting mean 1.00365. The non-power stress host with a mixed p=2,3 volume density has limiting mean .90793 and its pass probability falls from .14492 to .08159. More counts expose the wrong assumption.

**Clock.** Median absolute fractional gap error .881% in #819, .857% on the fresh base trials, .243% at 4× N. The large replication gives .7082% to .3537% with 90th percentile 1.734% to .861%. Fixed nonzero fractions have multivariate Poisson and binomial errors of order $N^{-1/2}$. The inverse maps have bounded derivatives locally at these fractions, giving that same rate. This does not replace the earlier singular first-event rate. A second invariant material transition could test the clock transfer at fixed inferred gap. Such a standard adds an invariance assumption.

**Distance.** For equal ages T, separation d and $h=T-d/2$, the common fraction is $f=h^{D-1}(h+Dd/4)$ for positive h, zero otherwise. The zero probability is $\exp(-N f/2)$. Generate the common, two private and remainder counts by independent Poisson splitting. Infer the common age using the pooled marginal count, estimate D from independent pairs and invert the decreasing lens fraction. Use d=.8 only in generation and scoring. Count a zero as failure.

|T|N|Expected common|Blank probability|Visible /100,000|Within 3% /100,000|
|---|---|---:|---:|---:|---:|
|.5|2²⁸|.003355|.996650|324|0|
|.5|2³⁰|.01342|.986668|1,370|0|
|.6|2²⁸|7.147|.000787|99,924|91,084|
|.6|2³⁰|28.59|3.84 × 10⁻¹³|100,000|99,787|

Even conditional on seeing something, the early high-cost median signed error is −12.35%. At the late high-cost reading the 10%, 50%, 90% errors are −1.067%, .085%, 1.222%. One needs $2.397\times10^{11}$ expected events for even 95% visibility at the early lens. The later test changes the observation epoch and assumes the same comoving baseline. It does not recover the missing early record. A fundamental metric producing these same records remains observationally equivalent.
