# A fourfold decay rate can leave almost the same radiation signal

**Nothing measured here requires p_L=1.** Holding the mass fixed, the radial decay rate changes by four between the unit-slope and quadratic profiles. The final radiation proxies differ by only .00019 in the parent closure and by .000003 in one electroweak opacity stress. A resolved single pulse still distinguishes the profiles.

[Challenge #566](https://github.com/prabhatg/no-time-physics/pull/566) · [Design](design.md) · [Fluid runs](compare.log) · [Weak interaction stress](electroweak.log) · [Pulse](power.log)

## Which coupling does each experiment see?

Define p_L=d ln |m_L|/d ln r at r=f. Winding n counts phase charge. A monomial gives p_L=n for n≥0, while an additional function of r² can change p_L at fixed n. The bare, S₂ and quadratic controls have (p_L,n)=(0,0),(1,1),(2,2). S₂ and linear are indistinguishable in this fluid kernel. Each control uses m_L=1100 GeV, m_D₁=m_Q=45000 GeV, m_D₂=10⁷ GeV and m_N=10000 GeV.

For mσ=9059.32 GeV and x=m_L/mσ the tree-level two-component Dirac width at rest in the cold limit in units Γ₀=mσ³/(32π f²) is

    Γ_L/Γ₀ = 8 p_L² x² (1−4x²)^(3/2) = .107668 p_L².

A measured partial decay width at fixed mσ and f could test |p_L|. Mass and winding alone do not measure this width. For r/f=1+ε cos ϕ the quadratic profile gives first harmonic 2ε and second harmonic +ε²/2 relative to m_L. Linear gives ε and zero, S₂ gives ε and −6ε² through second order. Such a test requires an independently calibrated drive and readout. No feasible source is established.

## Thermal comparison

[heat.py](heat.py) imports the [LAW-0263 solver](../../LAW-0263/heat.py) into this archive as a copy without its run list. [compare.py](compare.py) uses the [same thermal equations](../../LAW-0262/heat/README.md). The pressureless homogeneous reservoir initially contains G⁴. Radiation sectors start empty. A common-temperature phase and radial gas exchanges energy with visible radiation through finite-temperature radial decay and inverse exchange plus the grey phase current. Q, D₁, D₂, L and N contribute equilibrium fermion pressure. The doublet velocity factor uses thermal mass coefficient c_L=.25. The phase opacity multiplier scales the inherited gluon and real triplet term.

For endpoint expansion b, V=b⁴ρ_visible/G⁴ and trace t=b⁴(ρ_visible−3P_visible)/G⁴, define entropy S=(4V−t)G/(3T b). The equivalent radiation V₀=(3S/4)^(4/3)/(π²g/30)^(1/3) with g=106.75 gives shift s=−ln V₀/4. The dilution of a conserved comoving abundance relative to prompt conversion to this same reference gas is exp(3s). This is not a computed axion abundance. The radiation proxy is Δ=2.85792356 U/V₀, where U=b⁴ρ_scalars/G⁴. Retain the previous design tests |s+.08|<.05 and Δ<.1. They are sensitivity cuts, without measured likelihoods.

| p_L | Phase multiplier | Visible peak TeV | S | Dilution | Δ | Shift | Pass |
|---|---:|---:|---:|---:|---:|---:|---|
| 0 | 1 | 378.06 | 4.7293 | .6863 | .044252 | −.12547 | Yes |
| 1 | 1 | 377.78 | 4.7537 | .6828 | .025244 | −.12719 | Yes |
| 2 | 1 | 377.79 | 4.7538 | .6828 | .025053 | −.12719 | Yes |
| 2 | .1 | 278.90 | 4.3464 | .7468 | .025050 | −.09733 | Yes |
| 2 | 10 | 352.51 | 5.3914 | .6020 | .025084 | −.16914 | No |

Doubling the radial quadrature and tightening integration tolerances for p_L=2 at nominal opacity changes Δ and shift by less than 10⁻⁷. Doubling c_L gives .02505325 and −.12700. Relative work residuals stay below 2×10⁻⁹. This checks the fluid equations numerically. The assumed reservoir and equilibrium populations remain unverified.

## Phase opacity can erase the distinction

As an exploratory stress after scoring the table, include the real doublet analogue of [carrier scattering](../../LAW-0260/bridge/README.md). For one gauge generator on a Dirac line, the squared amplitude summed over internal labels carries Σₐ tr(TₐTₐ). With equal vacuum kinematics, the ratio of the summed gauge weights for weak and hypercharge exchange to color exchange is

    R = [(3/2)g₂²+(1/2)g_Y²]/(4g_s²) = .231620,
    g₂=.65, g_Y=.36, g_s²=4π×.06.

[electroweak.py](electroweak.py) adds n² R Q(m_L/T) to f²Γ/T³ where Q is the real-triplet function from [opacity.py](opacity.py). The angular vertex is n m_L/f. The extra term preserves the sign of heat transfer and vanishes in the bare control. It assumes identical statistical conventions for unbroken gauge species. It neglects plasma corrections, electroweak breaking, singlet collisions and virtual weak anomalies. It is a rate stress only. This gives Δ=.02521526 and .02521263 at n=1 and 2 respectively. Multiplying only the new n=2 term by .1 or 10 gives .02507121 or .02576587. The uncertainty of this closure exceeds the contrast.

## Pulse control

[power.py](power.py) replaces only the mass function, its secant and run list of the archived [finite-band solver](../pulse/README.md). Here label 2 always means F=x² on the real ray x=X/f, with secant x_old+x_new. There is no phase motion. Launch x=.025 at unit energy with vacuum modes .1–10 in units W=G²/f. In units G⁴ the winding-two shell 2.6–3 carries 8.45853×10⁻¹⁴ and the full band carries 8.56408×10⁻¹³. The shell is 4.446 times linear and 3.954 times S₂. At fixed turn energy erasing phase coherence gives 4.23624×10⁻¹⁴ in the shell. Energy residuals stay below 10⁻¹⁷ at physical coupling. The dephasing test is an imposed measurement channel. Neither prescription initializes the fluid.

Run `bash replay.sh` in the parent environment. Both tests are numerical. The expansion and frequency scales are supplied. Phase ratios and occupation records do not determine a dimensional clock or ruler. A metric with the same statistics remains possible.
