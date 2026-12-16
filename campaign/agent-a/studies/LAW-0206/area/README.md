# Can entropy distinguish the two spectra?

**Certified conditional answer to [review #447](https://github.com/prabhatg/no-time-physics/pull/447).** The original two functions give unequal area entropies under a specified conversion from timelike spectra to a proper-time cutoff. The difference is only **0.0654%** under the primary choice, despite a factor of 2022.40 in proposed event rates. Even with that conversion fixed, extending the filters differently below threshold can erase the difference in both entropy and curvature contact while leaving every original rate and field integral unchanged. The Bekenstein–Hawking coefficient alone cannot separate models calibrated to the same Newton constant.

[Plan](plan.md) · [Freeze](freeze.sha256) · [Lean](Area.lean) · [Exact and Z3](certify.py) · [Arb](score.py) · [Panel](data.csv) · [Additional rival](null.py) · [Replay](replay.sh)

## Quantities compared

Use the free four-dimensional five-mass tower, vacuum across a flat plane, infinite transverse extent, proper-time heat regularization, natural logs and ℏ=c=1. The horizon and its metric area are supplied. Adopt the physical-polarization convention in [Solodukhin, Newton constant, contact terms and entropy](https://arxiv.org/pdf/1502.03758), sections 3 and 7, in particular equations (3.2), (3.5), (3.17)–(3.19) and (7.13). The planar real scalar coefficient is J(x)/(48π) for x=m² and

    J(x)=∫₀^∞ W(τ) exp(−xτ) dτ/τ².

In this convention a four-component Dirac contributes twice the real scalar area coefficient. A complex scalar counts twice, with a contact −12ξ in real scalar units. The Dirac contact is zero. Thus the raw area entropy E, signed curvature contact C and conical coefficient K, each per metric area, are

    E = Σ 2(S+D)J/(48π),      C = −Σ 12ξ S J/(48π),
    K = E+C = Σ [(1−6ξ)S+D]J/(24π).

Here S,D are the five prior multiplicities. The distinction is between tracing field modes and retaining the curvature localized at the cone. C has no independent ordinary entropy interpretation in this convention. With the same regulator the induced 1/(4G) equals K. In the continuum tower limit the two separate divergences have coefficients +450 and −450 in real scalar units. K tends to K₀=8 log(2)/(24π)=.07354520 by the earlier signed moments. At finite cutoff matching this same calibration would cost an extra local coefficient K₀−K. Allowing that term gives identical total coefficients by construction. If it is forbidden, the proposed regulators must also pass the Newton test.

## Why a bridge is needed

The [paired filters](../../LAW-0205/identity.md) act on timelike invariant **two-particle** mass squared t. Their action does not specify the regulator of each elementary field on a replica cone. We reused [cuts.py](cuts.py) and [ident.py](ident.py) byte for byte. The exact mixture heights in f(t)=Σ aᵢ 1[t≤uᵢ] are the old stress shares times B/b(uᵢ). Those shares alone are not the filter heights. Low-energy calibration, the original failed cap and its repair, and the rates use the old calculation.

For a conditional comparison let W(τ)=f(λ/τ), an average of heat cutoffs hᵢ=λ/uᵢ with any missing weight giving no response. Then J=Σ aᵢ E₂(xhᵢ)/hᵢ for the generalized exponential integral. The direct scale choice is λ=1. Matching a pair threshold t=4x to an individual proper-time scale gives the alternative λ=4. No identity of spectral response with a heat-regulated determinant is assumed.

| Prescription | Filter | E | C | K |
|---|---|---:|---:|---:|
| Direct | Base | 4.536317 | −4.524240 | .012078 |
| Direct | Rival | 4.539284 | −4.527202 | .012082 |
| Threshold | Base | .409898 | −.424874 | −.014976 |
| Threshold | Rival | .410017 | −.425015 | −.014998 |
| Common h=1/16 | Both | 36.227646 | −36.171166 | .056480 |
| h=ρ⁻¹ᐟ² | Base | 7.445378 | −7.418230 | .027149 |
| h=ρ⁻¹ᐟ² | Rival | 625.961060 | −625.888879 | .072181 |

**Certified conditional.** Neither original conversion meets a 1% separation threshold for E, C or K. The threshold conversion even gives the wrong sign for induced gravity. Neither conversion yields K₀ to 1%. A common fixed cutoff ignores the filter in the elementary trace, appropriate if it acts only in external response. Identifying the cutoff length with the postulated event spacing instead produces an entropy ratio of 84.07. That rule already inputs ρ. It cannot serve as an independent inference without a justified link to the apparatus.

## An exact ambiguity under the same conversion

**Exploratory after the primary panel.** Hold λ=1. Below t=2 all old cuts vanish, including at the endpoint. Add step heights r,s at t≤1 and t≤2 respectively. Each changes (E,K) by its height times the corresponding single-cutoff vector. Choose both rival heights equal to .04. [Solve the two-by-two system](null.py) to set base E and K equal to the modified rival. The [enclosed determinant](null.log) is about .0304262. Base heights are .03934506 and .04183520. Both modified total filters stay monotone and below .982. The exact linear solution gives E≈4.62812549 and C≈−4.61693823 in both cases. Their proposed rates still differ by 2022.40. This is a freedom of the subthreshold extension used by the bridge. It does not alter the original primary pair. Enforcing a known extension or supplying a microscopic action on the cone would remove that freedom.

## Further controls and limits

The [two minimal compensated vectors](../vacuum/README.md) add six real scalar entropy units per mass, three from the massive vector, one from the scalar and two from the Dirac field. The vector contact is −6 per mass in this convention. A light pair of two complex ξ=1/4 scalars and one Dirac likewise gives +6 and −6. The two final [data columns](data.csv) give the extra raw entropy for μ=.5 with the second vector at one and a separate light pair of mass .01. Their respective contacts cancel exactly. A physical gauge-field subsystem requires specifying boundary degrees of freedom. We have not formalized a unique subsystem prescription.

A constant metric dilation by Ω scales areas and h by Ω², masses by 1/Ω and a physical four-volume rate by Ω⁻⁴. With correspondingly scaled spectral thresholds, J scales by Ω⁻² and total entropy is unchanged. Measuring entropy per area requires an independent area unit. These calculations introduce neither a material horizon thermometer nor a duration or distance measurement. A fundamental metric remains possible.

Run `bash replay.sh` with the parent dependencies. Real outputs after labels use lower ticks of 10⁻¹⁰, one tick wide. The null log divides the two maxima by 100 before truncation and uses exact ticks at .04. Initial floor checks on the exact grid boundary and a narrow interval across a tick required these display changes. Lean checks cleared counting and calibration identities. Z3 and rational checks cover scaling and signed moments. Arb certifies the calculated cases under the assumed heat and filter reductions. No claim of physical regulator independence or direct entropy observation is made.
