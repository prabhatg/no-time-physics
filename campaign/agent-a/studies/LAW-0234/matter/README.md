# Can two radiation currents share one material law?

[Design](plan.md) · [Symbolic tests](counterflow.py) · [Results](counterflow.log) · [Earlier adversary](../../LAW-0233/matter/README.md) · [Agent B #502](https://github.com/prabhatg/no-time-physics/pull/502)

**Conditional result.** Within the symmetric, analytic first-derivative class below, demanding a healthy matter principal symbol for **every** pair of timelike currents forces the two phases on each leaf to propagate independently. Both their mixed couplings vanish. A radiation background with aligned velocities cannot make that selection. This is a local mathematical restriction on a proposed matter law. A physical fluid may instead have a restricted domain of admissible velocities.

## Common principle and assumptions

Give each outer metric the same matter rule, acting only on that metric. Interchanging the leaves is a symmetry of the action, while the state and conserved charges may differ. Use two neutral real phases per leaf, with constant shift symmetries, independent sign reversals, constituent interchange and no other matter variables. Require exact vanishing of the stress trace as an identity, Lorentz scalar dependence on first derivatives, and analyticity in their contractions at zero. Allow all pairs of future timelike gradient states. Require positive kinetic form and real characteristics for the bare matter disturbances in any local inertial frame. At coincident timelike gradients require strictly positive squared speeds in their rest frame. Degeneracy at zero gradient is excluded from the state domain.

Use signature −+++, X=−(∂ψ₁)²/2, Y=−(∂ψ₂)²/2 and Z=−∂ψ₁·∂ψ₂/2. Tracelessness gives 2P=XP_X+YP_Y+ZP_Z. Analytic expansion therefore leaves only degree two. Parity and interchange reduce this to

    P = C [ X² + Y² + B XY + D Z² ].

Assume C>0, the same on both leaves, with the same field normalization. B and D here are material coefficients. Divide out C below. Neither the common C nor the number of phases is selected by the symbol test. The class includes the earlier λ deformation via ψ₁=φ+χ, ψ₂=φ−χ, B=λ/2, D=−λ/2 and a factor of 1/2 in C. That deformation preserves the entire aligned loading history with the same coefficients as independent fields. Leaf exchange alone allows λ=−4 on both sides.

## Test by changing the state, keeping the action fixed

Take the proper magnitude of each background gradient to be one by homogeneity. Use covector components (g,±h,0,0) with g²=1+h² and t=h². The overall sign of the two gradients is immaterial. A unit spatial wave covector has direction cosine n along the streams and frequency variable ω. Put u=−gω+hn, v=−gω−hn, L=1−ω². Differentiating the action twice along the wave covector gives the symmetric two-field principal symbol

    S₁₁ = 2u² + Dv²/2 − (2+B)L/2
    S₂₂ = 2v² + Du²/2 − (2+B)L/2
    S₁₂ = (B+D/2)uv − D(1+2t)L/2.

The coefficient matrix of ω² is the kinetic form. This test is in a freely falling patch of one leaf, before gravitational constraints. It examines the principal derivatives of matter at fixed metric. It supplies no assertion of nonlinear gravitational stability.

**Transverse wave, n=0.** The exchange eigenmodes have equations K± ω²−G±=0, where

    G± = [2+B ± D(1+2t)]/2
    K± = G± + [2+D/2 ± (B+D/2)](1+t).

At t=0 the hypotheses give 2+B>|D|. For any nonzero D choose t=(2+B)/(2|D|). The smaller G equals −|D|/2. If K is positive this gives a negative squared speed. Otherwise kinetic positivity already failed. Hence D=0.

**Parallel wave, n=1.** With D=0 the determinant is even in ω, with constant term

    det S(0) = [2t−(2+B)/2]² − B²t².

Set t=(2+B)/4>0. For every remaining B≠0 the constant term is strictly negative. If the kinetic form remains positive, its determinant is the positive leading coefficient of this quadratic in ω². One root is negative. Thus B=0 as well. Even very small B can fail near the critical flow velocity. At B→0 this test approaches t=1/2, a stream speed of 1/√3.

**Sufficiency for the stated matter test.** For each decoupled phase normalize its timelike covector to unit proper magnitude. Write its temporal component as U>0 and spatial projection on the wave direction as V, so U²≥1+V². The dispersion equation is 2(Uω−V)²=1−ω². The leading coefficient is positive, the discriminant is 4+8(U²−V²)>0 and both roots satisfy |ω|<1. Rest-frame speed squared is 1/3. The two modes can coincide with independent eigenvectors. A zero frequency seen from a moving frame is allowed.

## Falsification and scope

| B, D | Rest squared speeds at equal gradients | Another state |
|---|---|---|
| 0, 0 | 1/3, 1/3 | All timelike pairs pass the bare test |
| 1, 0 | 1/3, 3/5 | Parallel t=3/4 has ω²≈−.02956845 |
| 0, 1 | 1/3, 1/5 | Transverse t=1 has ω²=−1/7 |
| −2, 2 | 1/3, −1/3 | The preceding unstable λ=−4 rival already fails at rest |

The middle two models agree with each other on all homogeneous aligned velocities because Z²=XY there. Both admit a stable aligned rest spectrum at equal strengths. A probe of the relative field is extra information. At equal strengths the interchange-odd fluctuation has zero linear total stress, so a gravitational detector alone misses its direct excitation. Prepare opposite phase-velocity perturbations of known wavelength and read the difference of the two conserved shift currents. In the independent theory its linear rest-frame frequency is 1/√3 times the physical wave number on **either** leaf. The middle rivals predict √(3/5) and √(1/5) instead. This comparison requires local constituent access, known velocity frame and calibration. It is a proposed experiment with no observed data.

At B=D=0 and χ=0 the old single-field solution and its linear metric transfer survive. The extra independent relative mode is now stable at principal order. Arbitrarily many independent copies also pass, so this law does not count particles. Nonanalytic dependence, higher derivatives, nonzero microscopic trace, or a medium leaving its allowed state space before reaching counterflow can all evade the selection. The D test requires arbitrarily large relative boosts as D approaches zero. A physical finite-cutoff fluid need not realize those states. The proof does not derive the state-domain axiom from gravity.

**Quantum and gauge limits.** For one phase with C absorbed by a constant rescaling, local background proper rate V>0 and canonical fluctuation z=√3 V δψ, the frozen interaction terms are

    L₂ = ż²/2 − |∇z|²/6
    L₃ = ż (ż²−|∇z|²)/(3√3 V²)
    L₄ = (ż²−|∇z|²)²/(36 V⁴).

These coefficients are checked by polynomial expansion. The local scale inferred by power counting is of order V, proportional to the fourth root of the local constituent energy density 3V⁴/4 in natural units. As the actual density falls, the vacuum limit loses its quadratic matter action. A small *fraction* alone need not imply that absolute density has fallen. No scattering-unitarity bound or quantum completion follows from classical hyperbolicity. Exchange permits the mixed operators, so radiative protection is unresolved. Independent global shifts conserve currents. They do not select a gauge group, the anomaly cubic, three generations, colour or a measurement rule. Frequencies and wavelengths in this module use the leaf metric. A fundamental metric generating identical records remains allowed.

**Reproduction.** Run `bash replay.sh` with the checkpoint packages. SymPy verifies the trace, basis change, principal symbol reduction, dispersion identities and canonical coefficients. Z3 checks eight exclusions and three satisfiable controls on real arithmetic. The physical hypotheses, classification by analyticity and generalization from the tests are analytical arguments.
