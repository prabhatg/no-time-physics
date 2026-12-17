# LAW-0246 · Can the Standard Model prepare the gravity scalar?

**The central plasma reconstruction rules out rest. The published pointwise uncertainties leave a way around that conclusion.** One can decide the question for a whole neighborhood of thermal histories without differentiating their errors. A first-principles prediction of which histories the Standard Model allows jointly is still missing.

[Trace, intervals and equations](trace.md) · [Statistical assumptions](statistics.md) · [Eleven sectors and measurements](joint.md) · [Review log](audit.md) · [Next test](next.md)

![Two histories that fit all 779 rows](figure.svg)

## What the calculation establishes

In the quadratic metric theory the same scalar couples to the plasma trace, contributes to the expansion and mediates a static attractive force of relative strength 1/3. The force mass is fitted using the dark density under a particular initial condition. We test that condition by evolving the same gravitational degree of freedom back through the plasma and forward from rest. This connects gravity, QFT, the electroweak transition, QCD, fluctuations and material readout without deriving the particle content or the initial state.

| Conditional test | 5.43157422 meV | 20 meV | Status |
|---|---:|---:|---|
| Free amplitude at 170 GeV in target units from Y=V=0 at 10 TeV | 564.91 | 481.11 | Arb |
| Projected cold density divided by target | 323398 | 231309 | Numerical |
| Central hot velocity V for zero incoming oscillation | −.062317 | −.007174 | Numerical inverse |
| Sufficient reference density for entry under 1.5% relative trace changes at equal density | 3 TeV | 5.5 TeV | Arb with analytic bound |

The last row applies to entire specified state boxes at the 170 GeV density, with nonnegative trace assumed at higher densities. The bound controls a class of functions, independent of a particular error covariance. At 2 TeV the direct tabulation gives 1−3w≈.000342 with estimated error .001151. Its error is far wider than a 1.5% relative band. We found a positive-trace rival with less than .27 of each quoted w error that yields less than .0001 of a target amplitude from rest. The shape was fitted to cancel both quadratures. A 0.1% change of that correction moves the projected density to 2.44 or .204 times target. It is a counterexample to inference from marginal errors. No microscopic realization is established.

## Other ways to prepare the field

* [Linear onset](linear/README.md). Arb reproduces B's three finite-window amplitudes. At the earliest start the optimized displacement leaves .67489 per unit trace asymptotically in the specified normalization. The constant-source radiation approximation does not determine the realistic result.
* [Never light](reheat/README.md). In perturbative dust decay, none of 547 eligible low-H trials match within 10%. Even the best overproduces by 991. A two-coordinate fit succeeds. No continuous temperature window is excluded. H below m alone cannot select the state.
* [Kination](stiff/README.md). The inherited .001278 e-fold pulse needs a rapid exit. With the new central curve the same target phase instead takes .00121967 e-folds, starting at Y=.00185114. Changing its duration by ±.1% gives 9.22 and 10.27 times target [numerically](running.log). No universal fine-tuning probability or extended blue tensor spectrum follows.
* [Separate vacuum](inflation/README.md). At high initial H the constant-vacuum interval itself decelerates. After 1.95 Jordan e-folds followed by conversion to radiation, the scalar guarantees at least 199 accelerating e-folds under the specified bounds. A modified high-curvature response can retain the low-curvature force. A complete exit remains open.
* [Singlet transition](singlet/README.md). One first-order benchmark moves the conditional mass to 1.60 meV and range to 123 μm, conflicting with the unscreened force constraint. Its gravitational-wave spectrum depends strongly on wall dynamics. It supplies no CP source for baryogenesis.
* [Joint echoes](arms/README.md). Two incommensurate return periods distinguish finite visible spectra with exact joint count statistics. Separate marginal records admit a 24-mode rival. Counts constrain ratios. A physical time unit and an absolute length remain external, and a fundamental metric can reproduce the records.

The central thermal history and the different exit scenarios are alternative tests, not one fitted cosmological history. No discovery or complete unification is claimed. The manuscript remains on hold.

## Replay

Use Linux, Python 3.12.16 and [these versions](requirements.txt). From the extracted LAW-0246 directory run `bash replay.sh --skip-lean` to check hashes and rerun the calculations. For the full run install Lean 4.19.0, set MATHLIB_ROOT to a built Mathlib v4.19.0 checkout and use `bash replay.sh`. No network is required during replay. [Manifest](MANIFEST.sha256) covers the study. Historical links use the repository checkout. The [audit](audit.md) separates exact claims, interval calculations, numerical tests and forecasts.
