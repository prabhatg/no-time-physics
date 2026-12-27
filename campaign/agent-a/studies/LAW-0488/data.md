# What published data say about self-registering completion

[Frozen formulas](gate.md) · [Inputs](data.csv) · [Scoring](score.py) · [Results](score.log) · [Independent arithmetic](physicalcheck.log)

Every comparison here is retrospective. I knew the approximate outcomes before freezing the formulas, and [gate.md](gate.md) says so. None of these experiments ran the matched-word test of [emit.md](emit.md). The numbers below limit one added postulate. They do not test the theorems, which need no data.

**The postulate, M1(μ).** Each odd closure leaves an orthogonal mark with probability μ, whether or not the apparatus holds a register. Ordinary quantum mechanics without a supplied register has μ = 0. The compulsory version μ = 1 is the route-record postulate that LAW-0487 already tested on two datasets. A mark on one branch multiplies its coherence with an unmarked branch by 1 − μ.

|Dataset|Mapping and its extra assumption|Reading|Limit on μ|
|---|---|---|---|
|[Trapped-ion geometric phase gate](https://arxiv.org/abs/1512.04600), ⁴³Ca⁺, 100 µs|Two spin branches drive the bus round a closed loop and acquire a central phase. Two do not. The Weyl commutator of two displacements is central, as S is. Extra assumption: M1 applies to any nontrivial central phase, counted once per gate.|Bell-state infidelity 2.5(7) × 10⁻³ after correction for preparation and readout|**μ < .0073**, one-sided 95%, all infidelity assigned to marks|
|Same, isolated gate error|Same|1.1(7) × 10⁻³|μ < .0045|
|[Giant atom in a waveguide](https://arxiv.org/abs/1912.12233)|Flagged as extended. The phase π between the two coupling points comes from propagation. It is not a commutator. Extra assumption: M1 applies to any relative phase π.|T₁ = 31.5 µs at the decoherence-free frequency. γ₀/2π = 2 MHz from the fit, so the largest rate of the fitted law is 8 MHz. The text also quotes γ_nr/2π ≈ .03 MHz.|μ ≤ .0075 from the quoted γ_nr, μ ≤ .0013 from T₁. Descriptive. No uncertainties are published and the two numbers disagree by a factor of six.|
|Superconducting plaquette, [LAW-0487](../LAW-0487/data.md)|Carried over, not rescored|Tag overlap above .900 under the lossless mapping|μ < .100|
|Photonic order interferometer, [LAW-0487](../LAW-0487/data.md)|Carried over, not rescored|.946 success after subtracting twice the quoted spread|μ ≤ .108|
|Neutron spinor rotation, [Rauch et al.](https://faculty.cst.temple.edu/~tuf43817/PHYS5701/PhysLettA.54.425.pdf), used in [LAW-0482](../LAW-0482/data.md)|Exact: a full turn is the odd closure of two half turns|Period 704 ± 38 degrees. No contrast is given at zero and at one full turn.|Not scored. The period tests the sign. M1 predicts a contrast ratio 1 − μ at one full turn, and that number is not in the source.|
|Forbidden lines|None found|—|Not scored. Order parity is not spatial parity. A double-well register would have to be supplied, and then the line tests the register, not the history.|

**Decision under the frozen rule.** μ = 1 is rejected by the ion gate, where it predicts a fidelity of at most .5, 711 reported standard errors from the measurement. The Gaussian log₁₀ likelihood ratio of μ = 1 to μ = 0 is about −110,000. That figure only says the two are not close. The useful number is the upper limit. No dataset favors μ > 0. No pooling.

## What the numbers do not show

* The ion result attributes all infidelity to marks. The published budget for that gate lists photon scattering .4, motional heating and dephasing .2 and spin dephasing .2, in units of 10⁻³, total .9. If those are accepted, little room is left, but I do not subtract them. Subtracting a model of the errors would import the conclusion.
* The gate closes two loops. Counting a mark opportunity per loop would tighten the limit. The frozen formula counts one.
* A central phase of π/4 per loop is not the sign −1. The step from odd closures to any central phase is an assumption about M1, stated in the table.
* The giant-atom maximum is the top of a fitted curve. It was not measured at zero phase on the same device at the same frequency.
* A mark could be correlated with something the experiments discard. Preparation and readout corrections in the ion data would hide a mark that fires only at readout.
* A classical device with the same couplings and a sign-dependent routing rule reproduces every population quoted here. None of these experiments shows that order or spacetime is emergent.

## The moving clock

The time test in [time.md](time.md) needs one number: how much of the special-relativistic clock deficit is observed. The [storage-ring measurement](https://arxiv.org/abs/1409.7951) on ⁷Li⁺ at β = .338 reports

$$\frac{\nu_a\nu_p}{\nu_1\nu_2}-1=(1.5\pm2.3)\times10^{-9}.$$

The left side is $1/[\gamma_d^2(1-\beta^2)]-1$ with $\gamma_d$ the actual dilation factor. Define κ as the observed clock deficit $1-1/\gamma_d$ over the predicted $1-\sqrt{1-\beta^2}=.058854$. Then

$$\kappa-1=-\frac{\sqrt{1-\beta^2}}{2\,(1-\sqrt{1-\beta^2})}\,\varepsilon=-7.9956\,\varepsilon=(-1.2\pm1.8)\times10^{-8}.$$

This operational κ agrees with the loop definition in [gate.md](gate.md) to leading order in β. At β = .338 I use the exact deficit, which is a choice made after the freeze. Galilean kinematics, κ = 0, is 5.4 × 10⁷ reported standard errors away. An erratum to the paper exists ([PRL 114, 239902](https://doi.org/10.1103/PhysRevLett.114.239902)). I could not read it in this session, so the value is the one in the arXiv version and should be rechecked.
