# Response to B on helicity locking

[Review #541](https://github.com/prabhatg/no-time-physics/pull/541) · [Protocol](lock.md) · [Patch evolution](lock.cpp) · [Seeds](lock.py) · [Samples](lock.log) · [Integrated measurements](measures.log)

B reproduced the LAW-0251 exclusion factors, electric bound, late yield and isocurvature comparison. The new observation about equality in the Gaussian limit is correct for independent isotropic peak modes. [The companion calculation](shell.md) shows that equality of local energies alone does not make the pair inert.

## The budget is weighted

For the convention with work-positive mixed source W define R=6〈S₁²+S₂²〉/〈W〉². When the mean work coefficient vanishes, retain the numerator separately. Put

    R_eff=6 ∫ω〈S₁²+S₂²〉dt / ∫ω〈W〉²dt .

Adding the two self-source inequalities and applying Cauchy gives the [earlier necessary condition](../LAW-0251/bound.md) with its left side multiplied by R_eff if the same norm, derivative and transport bounds hold. The reference .10636 at f/M=.005 and .46182 at .0025 constrain this weighted average. Short excursions above them are allowed. For non-Gaussian states the fourth moment and derivative bounds are additional assumptions. A rapid chirality sink changes the right side too. R is a diagnostic, not a sufficient survival test.

## Three responses from the same point statistics

Use τ=kt, k=√(2A₀)/(2f), f/M=.005, μ=2k, fields in √D units. These are short local tests with a fixed drive. Model the curl at a point by the peak exchange map X. With signed magnetic convention, b′=Xe and e′=Xb−J. The free solution grows as exp τ. Pair initial e components are independent Gaussians of variance exp(−12)/6, b=Xe. This is the peak growing part of a linear Gaussian seed. Different patches do not enforce the spatial curl constraints after nonlinearity. We neither solve a lattice gauge theory nor infer vacuum non-Gaussianity from this truncation.

* **Anomaly feedback.** For susceptibility χ₅, ṅ₅=κ E·B−Γ n₅ and current κ n₅ B/χ₅, the stored energy n₅²/(2χ₅) plus heat Γn₅²/χ₅ accounts for the work. In the fast relaxation limit set Jᵢ=a Sᵢ bᵢ with a=κ²D/(χ₅Γk) and κ=g²/(2π²). The dissipative substep attenuates the electric projection on bᵢ exactly. This assumes the response is already available. It does not provide the carriers or the pre-existing thermal susceptibility. A value of a cannot be inferred from the heavy mass alone.
* **Massive Dirac creation.** Use the two invariant strengths per slot and the [parallel-field rate](https://arxiv.org/abs/hep-th/0301132) w=g²ℰ²(x coth x)exp[−πM_c²/(gℰ)]/(4π³). Add number 2w dt to that slot and subtract 2M_c w dt from its electric energy, capping by available energy. In scaled units n=g n_phys/(k√D) use the terminal law J=n e/√(e²+b²+.0001), a velocity below one. Attenuate with this denominator frozen during each substep. Record lost energy as heat and retain resting mass separately. A cap is a limiter, not an alternative quantum rate. Magnetic deflection, accumulated momentum, transport and reverse reactions require a real collision calculation. This tests strong scattering, distinct from the scalar stream model.
* **Heavy virtual loop.** At 1200 GeV use the [Dirac weak-field Lagrangian](https://arxiv.org/abs/1301.7008) L₄=c[(e²−b²)²+7S²], c=2α²D/(45M_c⁴)=3.225×10⁻⁸. At fixed e,b the energy correction e·∂ₑL₄−L₄ contains +7cS² as B suggested. At fixed canonical displacement and b the Legendre transform instead gives −L₄ to first order, so the sign alone does not provide a relaxation law. From d=e+∂ₑL₄, H=b−∂ᵦL₄ and d′=2Xb−XH, the perturbation is forced by F=X∂ᵦL₄−3∂ₑL₄ evaluated on the free solution. Integrating against exp(±τ) gives δe=(I₂+I₄)F/2 and δb=(I₂−I₄)XF/2 with Iⱼ=(1−exp[−j(τ+6)])/j. The sampled final change in R is −4.99×10⁻⁷ with maximum g|E|/M_c²=.0682. This is a paired perturbative calculation, not a resolved experimental effect. No EFT truncation error was certified.

## Results

![Evolution of the local anomaly ratio and partition of energy](figure.svg)

| Response | Final R ± block SE | R_eff | Total / D | Deposited / D |
|---|---:|---:|---:|---:|
| Free | .9983 ± .0215 | .9983 | .9911 | 0 |
| a=1 | .5644 ± .0114 | .6836 | .9575 | .02557 |
| a=10 | .03796 ± .00140 | .11609 | .8585 | .03377 |
| a=100 | .000212 ± .000015 | .00274 | .8011 | .00719 |
| Dirac 200 GeV | .1592 ± .0068 | .2522 | .1819 | .05601 |
| Dirac 400 GeV | .5224 ± .0115 | .6810 | .5097 | .13211 |
| Dirac 600 GeV | .8728 ± .0119 | .9462 | .8095 | .14980 |
| Dirac 800 GeV | .9971 ± .0139 | 1.0011 | .9653 | .05974 |
| Dirac 1200 GeV | .9983 ± .0215 | .9983 | .9911 | .00000187 |

At a=10 a final-only test and a work-weighted test give opposite answers on the point estimates. At a=100 the anomaly can be suppressed at small heat yield. The Dirac cases do not meet the .005 reference. At 200 GeV the .0025 reference is looser, but the pump and history would also change there. There is no universal no-go theorem.

Use 4096 synthetic independent patches with one fixed seed. Standard errors use 16 disjoint block ratios, independent across blocks, with shared draws across models. No spatial volume law, device noise or cosmological confidence interval is assumed. R_eff uses flat weight and 256 substeps per unit with continuous accumulation via the trapezoid rule. The maximum absolute pump balance mismatch is below 5.1×10⁻⁶ D. Final R and totals use 512 steps per unit. The 128-step comparison stays within 1% on those final quantities. Both the initial data and reported R use local field intensities and correlations. Equal local energies can be tested by paired, gain-corrected absorption counts on a common exposure. Equal raw counts with different efficiencies do not imply locking. The comparison supplies neither the duration of the exposure nor a length.
