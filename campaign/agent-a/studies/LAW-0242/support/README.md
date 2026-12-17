# Finite elastic support changes the radar prediction

[General small diamonds inside matter, two chain shapes and tagged holdouts](diamond.md)

[Design](plan.md) · [Calculations](model.py) · [Results](model.log) · [Lean](Rod.lean) · [Mode test](modes.py) · [Mode results](modes.log)

**An ordinary passive homogeneous arm does not give −5/16.** In the short-gate, slow-drive limit even the stiffest unloaded causal rod gives −15/16. A calibrated pair can recover the ideal geometric term at leading order, at considerable cost in precision. This independently challenges [LAW-0241](../../LAW-0241/cells/README.md). I received the previous optical prediction and the request for a material support test. The modal calculation was added after seeing the parent's two spectral budgets. For prior work on linear relativistic elasticity under waves see [Elastic rods and elastic spinning rings as gravitational wave detectors](https://arxiv.org/abs/2407.07547). Here the imposed drive is a homogeneous conformal tide.

## System, boundaries and measured travel

Work in light units. Matter sees γ=(1+f)²η with f(t)=ε cos(mt), a weak homogeneous scalaron to linear order, using conformal time t. The secular linear expansion in an isolated expanding patch admits the nonoscillating particular displacement −xf_linear, removing its strain without changing the centered result. Initial velocity and drift must be controlled. All arms have the same gate apex at the crest, midway between emission and reception on a central matter clock. Light propagates in an empty channel beside the rod. Neglect self-gravity, optical recoil, transverse modes, thermal noise and altered constitutive laws. Two symmetric halves meet at the central node, so there is no net imposed translation. Let x be the unstrained material coordinate from 0 to L, u the **coordinate** displacement, μ the mass per length, c the longitudinal sound speed (0<c≤1), βμL the tip mass with β≥0.

To linear order the instantaneous proper strain is u_x+f. Expanding the rest action in velocities and the elastic energy in strain gives the displacement-dependent action per half

    ∫ dt μ/2 [∫₀ᴸ (u_t² − c²(u_x+f)²)dx + βL u_t(L)²].

Terms multiplying these quadratic expressions by f are higher order. Varying gives u_tt=c²u_xx, u(0)=0, c²(u_x+f)(L)+βL u_tt(L)=0. In physical displacement u+xf the bulk equation has tidal forcing xf″. The change in mechanical energy per half is μc² f′[u(L)+Lf]. Work is exchanged with the imposed background. For a purely periodic conservative solution its cycle average vanishes. No permanent record, absorptive power or detector reset is implied.

Take the steady particular solution away from normal frequencies. Put w=mL, z=w/c and u=εL U(x/L)cos(mt). Then

    U(q)=−sin(zq)/[z(cos z−βz sin z)],    Aβ(z)=−U(1).

The mirror at reflection has coordinate L+u(L,0). Each light leg takes that conformal time. Integrating the central proper-time lapse on the legs gives the fractional radar variation εYβ with **Yβ=sinc(w)−Aβ(z)**. Initial orientation reversal interchanges symmetric halves. An arbitrary phase multiplies this centered first-order signal by its cosine, so quadrature is blind at the node. The model assumes |ε| small enough to maintain small strain and velocity, a light cone wider than the material motion and linear elasticity. Resonant poles need finite-time excitation and damping. Ratios must not be extrapolated through a pole.

For a proper clock half-gate T=L the normalized causal diamond count changes by εN(w) at constant retained event density R in γ, with N=4[12/w²−24(1−cos w)/w⁴−sinc w]. This is the parent's optical calculation. Y and N are both derivatives at ε=0. The ratio is defined only when the count derivative is nonzero.

## Leading order and two supports

N=8w²/15+O(w⁴). At fixed c and β,

    Yβ=−w²/6−(1/3+β)z²+w⁴/120−(2/15+2β/3+β²)z⁴+O(z⁶),
    Yβ/N → −(5/16)[1+(2+6β)/c²].

The distortion survives the limit because the light-travel correction and strain are both quadratic. For matched rods, subtract the measured load dependence. The combination Y₀+(Y₀−Yβ)/(3β) restores the geometric coefficient as z→0. With β=1/3 this is 2Y₀−Yβ=−w²/6+w⁴/120+z⁴/5+O(z⁶). Even z≪1 need not suffice when c is small. With actual β=(1+d)/3, nominal cancellation leaves a leading relative error of magnitude 2|d|/c². Keeping it below 1% requires |d|<c²/200. For c=10⁻⁵ this is 5×10⁻¹³. Mirror mass, sound speed, matching and attenuation are independent calibrations.

| c | z | Y₀/N | Y₁/₃/N | Combined |
|---:|---:|---:|---:|---:|
| .5 | .01 | −2.81260 | −5.31286 | −.312350 |
| .5 | .1 | −2.82291 | −5.34848 | −.297338 |
| .5 | .5 | −3.10090 | −6.39626 | +.194451 |
| .1 | .01 | −62.8150 | −125.321 | −.308750 |

Only the first displayed row passes the 1% comparison to −.3125. The [full log](model.log) includes the extreme c=10⁻⁵ extrapolation and mistuned loads. Its tiny required lengths can invalidate continuum elasticity.

## Same modes as the stress test

[Additional design](extra.md). With q=x/L the homogeneous symmetric-node modes sin(λ_j q) have cot λ_j=βλ_j, λ_j in (jπ,(j+1)π) for j≥0. The kinetic inner product contains the tip term βu(1)v(1). Projection of the endpoint stress drive gives

    Aβ(z)=Σ S_j/(λ_j²−z²),
    S_j=sin² λ_j / [∫₀¹ sin²(λ_j q)dq+βsin² λ_j]=2/(1+β+β²λ_j²).

The endpoint force is conjugate to the endpoint extension, so this is the same normalized static susceptibility as the uniform strain response. Taylor matching yields Σ S_j/λ_j²=1 and Σ S_j/λ_j⁴=1/3+β. The moments reflect static stiffness and the distributed plus tip inertia. For β=0 the first fractions are 8/π² and 96/π⁴. For β=1/3 they become .94313 and .99489. The 512-root check uses S≤2 and λ_j>jπ for j≥512. The omitted response is at most 2/[π²·511·(1−(z/(512π))²)] at the tested z. At 5000 m/s and m=.020 eV the fundamental resonant half-lengths are only .2585 and .1962 nm. Those benchmark poles cannot be claimed for real macroscopic elastic material without microscopic evidence.

## Holdouts, identifiability and limits

* **Time.** Use a flat control R and nominal m in clock units, then estimate ε from a half-gate w=.25. Invert T⁴(1+εN(mT)) on its nearby positive branch for a different tagged gate. For ε=10⁻⁴ the hidden mT=.375 would be .3750006974 in a flat inference. The full linear-law control returns .375 by construction. The time unit and calibration came from supplied matter clocks.
* **Length.** A loaded c=.5 rod with β=1/3 and an unloaded c=.5/√2 rod match the same nominal geometry and low-frequency coefficient. At w=.25 they give −.21244 and −.21884 times ε, distinguished by a finite-frequency arm holdout if losses and material delays are known. The observable is a variation from an imported length L, with a measured round-trip duration. It is not an absolute length recovered from order alone.
* **History.** For a negligible tip, initial rest and no incoming wave, before the first reflected disturbance returns to the tip the characteristic solution is u(L,t)/L=−(c/L)∫^t f(t′)dt′. At c=.5, z=1 choose a causal quintic envelope switching on from mt=−2 to −1. The centered count gate covers |mt|≤.5 to leading order and sees the same geometry as a steady sinusoid. The finite-onset return gives −.02095 instead of −.59856 per ε. This control imposes a prior source outside the gate. It is not a solution of the eternal source-free harmonic problem. Free elastic transients can likewise change the endpoint independently of current tidal data.
* **Information.** At the previous conditional uniform storage ceiling 3.333×10⁻¹⁰ eV⁴ and m=.020 eV, w=.25 gives only 1.70×10⁻⁵ expected marks per diamond. With all tags delivered, P(empty)=.999983. If empties resolve as zero they carry information. If at least one mark is needed, almost every preparation is unresolved. The cold-density signal at ε≈3.69×10⁻³² has ideal shot-noise ratio 5.07×10⁻³⁶ and a −7.85×10⁻³³ loaded fractional response. These are synthetic per-preparation controls. There is no evidence of usable sensitivity. Differential acceptance mimics a volume change. A fundamental metric with identical response and readout laws remains allowed.

[Lean](Rod.log) proves five reduced implications including the passive bound, ideal cancellation and load mistuning. The algebraic systems in [model.py](model.py) give 3 Z3 exclusions and 2 witnesses. SymPy checks the differential equation, tip condition and expansion. A separate mass-and-spring chain with half endpoint mass plus the mirror load and numerical null travel integration gives maximum slope error 3.53×10⁻⁶ at 128 steps, improving by about four at 256. No solver verifies real material response or a physical source. Replay with bash replay.sh or bash replay.sh --skip-lean in the parent environment.
