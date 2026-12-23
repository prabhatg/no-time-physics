# Conditional comparison with gravitational-wave propagation

The [opening decision](gate.md) specified a comparison with the published GW170817 dimension estimates if the stronger hypotheses selected 3+1. This is a retrospective consistency check. The measurements were public and the four-dimensional result already familiar. No raw strain likelihood was opened or recomputed.

## What the additional model says

Assume that the dimension of the translation labels governs physical spatial spreading, that a massless gravitational wave propagates without loss in the far zone and that energy flux is proportional to squared strain at fixed frequency. In D spacetime dimensions a transverse sphere in the far zone has area proportional to $r^{D-2}$. Conservation gives $h\propto r^{-(D-2)/2}$. Thus the complex rank-two model plus these propagation assumptions predicts exponent 1. The rank theorem by itself contains no equation for gravitational radiation.

[Pardo et al., Table 1 and discussion of the reference scale](https://arxiv.org/pdf/1801.08160) report posterior modes and shortest 68% credible intervals under two Hubble-constant priors. The two rows concern the **same event**. They use a specific leakage model, electromagnetic distance information and amplitude normalization. The paper takes a 1 Mpc reference for the power law. Changing that scale can alter inferences away from the four-dimensional hypothesis.

|Hubble prior|Published D|Width used|Standardized offset from 4|Nominal two-sided p|Power at 4.2|Power at 5|
|---|---:|---:|---:|---:|---:|---:|
|SHoES|$4.02^{+0.07}_{-0.10}$|.10|+.200|.8415|.5160|> .9999|
|Planck|$3.98^{+0.07}_{-0.09}$|.09|−.222|.8241|.6035|> .9999|

For transparency the last four columns use an **illustrative Gaussian sampling model** centered on the putative D with standard deviation the larger reported width. At two-sided nominal size .05 reject for an absolute standardized offset above 1.95996. At D = 4.2 the approximate log likelihood ratios in favor of 4 over 4.2 are 1.600 and 2.963. These are not the original posterior odds or validated frequentist properties of the actual measurement. A 68% posterior interval does not imply a Gaussian repeated-sample law. [Code](siren.py) · [Output](siren.log).

**Identifiability.** For a single distance let $\log h=\alpha-\gamma\log(r/r_0)$. The local Fisher matrix at fixed Gaussian variance in log amplitude is proportional to the outer product of $(1,-\log(r/r_0))$ with itself. It has rank one for two unknowns. The code rescales four exponents to give exactly the same amplitude at 40 reference units. A calibrated source and a specified propagation convention matter as much as the reported width.

For context only, a [GWTC-3 black-hole population analysis](https://arxiv.org/abs/2112.07650) reports $3.95^{+0.09}_{-0.07}$ without a screening scale, while a fit including screening gives $4.23^{+1.50}_{-0.57}$. The different uncertainties illustrate model dependence. Neither was combined with the first event.

The conditional exponent survives this check. A fundamental four-dimensional spacetime with the same radiation law gives precisely the same predictions. No evidence for emergence, a massless graviton mechanism or a new distance unit follows.
