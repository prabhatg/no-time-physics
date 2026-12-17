# How much initial information does the fit require?

[Calculation](stats.py) · [Output](stats.log) · [Earlier action measure](../LAW-0244/area/README.md) · [Decay calculation](reheat/README.md)

## Boundary measure

For a fixed conserved barotropic history the divergence of the homogeneous flow in (Y,h) per forward e-fold is −3, so dY dh/s is invariant. Use the central hot curve. Denote an exact zero at the 170 GeV section by A=0 and a tolerance by A≤.1. For a regular flow the preimage of A=0 is a single point. The target at 20 meV concerns incoming purity alone. A=0 there misses the final abundance.

**Numerical.** Invert the boundary of the tolerance disk using the nonlinear constraint. The first row per mass in the log uses 128 angular points, the second 512. The centers and maximal coordinate offsets at 10 TeV are

| meV | Y | V | h | max abs ΔY | max abs ΔV | max abs Δh |
|---:|---:|---:|---:|---:|---:|---:|
| 5.43157 | .00184039 | −.0623170 | 25.6615 | 7.27e−7 | 2.05e−5 | 1.37e−6 |
| 20 | .00065516 | −.00717440 | 6.96838 | 2.50e−7 | 2.09e−6 | 2.71e−7 |

The offsets are correlated, so a product of widths is inappropriate. For Φ=1+Y and fixed r, |∂h/∂V|=[1−V/√(V²+Φ(4r+Y²))]/(2Φ). The local area approximation is π(.1k)²Φ|∂h/∂V| times s_hot/s_cold. It agrees with the finer polygon within .003%. No primordial measure has been established.

| Conditional 10 TeV prior | Probability A=0 | Probability A≤.1, lighter / heavier |
|---|---:|---:|
| Atom at Y=V=0, or any prior supported on rest V=0 | 0 | 0 / 0 by the central box exclusion |
| Uniform in Y,h on abs(Y)≤.01 and abs(h−√r)≤.2 | 0 | 3.015e−10 / 2.223e−11, numerical areas divided by .008 |
| Atom at exact inverse of the particular solution | 1 | 1 / 1 by selection |

These describe preparation conditional on a curve. Fitting the rival curve changes the first row for the tolerance event. The approximate atom obtained by decimal rounding need not hit exact zero. None of these assignments is an empirical chance of dark matter.

## Trace covariance and abundance

**Synthetic.** Work in units of the tabulated error on 1−3w. Before pressure reconstruction, perturb the fraction by 3δw[(1−b)c₁+bc₂] with b=smoothstep((x−2.1)/.7). The common join tapers the perturbation. If both coefficients have variance σ² and correlation ρ, the input covariance is K(x,x′)=L(x)ΣL(x′)ᵀ with L=3δw(1−b,b), Σ=σ²[[1,ρ],[ρ,1]]. Propagating each direction through pressure, friction and phase accounts for their correlations. There is no independently measured covariance matrix. This omits uncertainties in pressure normalization, particle parameters, low-temperature transfer and the initial state.

For Y=V=0 at 10 TeV, differentiate (ln A, ln C), with C the projected cold ratio, by centered steps .001 and .0005. The smaller step gives

    J₅ = [[ .37364, 2.53553], [ .76740, 5.04600]]
    J₂₀= [[−.32926, 3.05789], [−.65917, 6.11629]].
    Cov ≈ J Σ Jᵀ.

For the lighter mass at ρ=0 the diagonal is (6.569,26.051)σ² and cross term 13.081σ². At ρ=−.9 and +.9 the log-density variance coefficient moves to 19.081 and 33.021. [Lean](Source.lean) bounds arbitrary correlation and [Z3](check.log) excludes a coefficient below 18 for the indicated rounded derivative intervals. These checks do not certify the derivatives. At ρ=0, keeping local rms projection error under 1% requires σ≈.00196 or less, about 510 times smaller than unit errors on this basis. This refers to precision around the failed rest prediction.

**Numerical nonlinear check.** For two independent, equally likely coefficient signs ±.01 the lighter C has mean 323641 and standard deviation 16506. At ±1 the corresponding values are 2.75 million and 1.66 million. Some trials permit negative trace. This four-point prior is on nuisance coefficients only. It illustrates breakdown of local propagation. The tuned adversarial curve is a separate deterministic test.

**Synthetic reheating information.** For the fixed start, width temperature 350 GeV, ξ=3 and log-density noise .01, the local Fisher curvature is 6.243 GeV⁻². Letting just one independent initial velocity float gives a rank-one two-parameter Fisher matrix and zero profiled information on temperature. This is local at an overproducing solution. No estimate of the actual reheating temperature follows.

**Empirical boundary.** The [Planck cold-density reference](https://arxiv.org/abs/1807.06209) fixes the normalization under its cosmological assumptions. The pressure errors are theoretical. Experimental exclusion curves, CMB and BBN summaries and design forecasts are kept separate in the [ledger](joint.md). We fit no joint empirical likelihood.
