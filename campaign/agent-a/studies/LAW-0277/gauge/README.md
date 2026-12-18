# Can a gauge field prevent clumping?

**A mobile pressureless compensator leaves an unstable longitudinal mode for arbitrarily large Maxwell coupling** within the local fluid theory at sufficiently small nonzero wave number. The apparent cure with a rigid background loses momentum to a support. A stiff fluid can repair the longest waves at additional enthalpy cost, yet fail at a shorter wavelength.

[Protocol](design.md) · [Algebra](Gauss.lean) · [Axioms](Gauss.log) · [Root isolation](modes.py) · [Scores](modes.log)

## Assumptions and algebra

Independent gauge challenge to the [parent action](../plan.md). Use a local flat patch without gravity in natural units. Gauge the phase with ∂θ−eA, add −F²/4 and a barotropic perfect fluid carrying opposite charge −e per particle. Use the sign of E giving force +eE on the positive charge. A homogeneous isotropic state has E=0, so Gauss's law requires equal proper number densities n. This introduces an actual compensator. There is no direct compensator coupling to s. At rest let μ=n/X>0, X=R², and μ₋>0 denote the two enthalpies per particle. Work around a stationary circular solution with s²=v²−g²X/λ>0 and μ²=m²+g²s²+hX. Maxwell exchange forces cancel in the full matter plus field stress. A rigid support requires external stress.

Use K=k²>0, w=ω², b=dP₋/dρ₋∈[0,1]. For fractional density contrasts δ± the longitudinal equations from continuity, Euler and Gauss are

    w δ₊ = K δμ/μ + A(δ₊−δ₋),     A=e²n/μ,
    w δ₋ = K b δ₋ + Bp(δ₋−δ₊),    Bp=e²n/μ₋.

Here Bp is called B in the Lean file, distinct from the vacuum density. The field strength is eliminated by ∇·E=en(δ₊−δ₋). The matter acceleration is driven by −∇δμ/μ and the electric force divided by enthalpy. Since n=R²μ, δμ/μ=δ₊−2δR/R. The exact linear radial equations are

    [K−w+2hX+4μ²    2g²sR       ] [δR]   [2μ²R δ₊]
    [2g²sR           K−w+2λs²   ] [δs] = [   0    ].

Eliminating them gives δμ/μ=a(w,K)δ₊ with a=1−4μ²(K−w+2λs²)/D, D the radial determinant. Multiply the following by D before root finding to retain all modes.

    (A+Ka−w)(Bp+Kb−w)−A Bp=0.

A positive radial stiffness at K=w=0 implies D>0 for w≤0. Thus a negative determinant of the two density equations at w=0 gives a growing mode by continuity toward w→−∞. At w=0 the determinant is K(A b+Bp a+K a b). For b=0 and a<0 this is strictly negative. A nearly neutral compression hardly excites any electric field. For A=Bp r, r=μ₋/μ, nonnegative determinant requires r b≥−a and therefore r≥−a. This test uses the static response at each K. Its long-wave limit uses

    a(0,0) = (h−g⁴/λ)X / [2μ²+(h−g⁴/λ)X].

A stiff compensator may stabilize this limit. A finite frequency root check is still necessary. The free Maxwell parameter e also predicts a transverse plasma gap squared A+Bp for the oscillating current in this ideal fluid, from the transverse Maxwell equation and the two acceleration laws. The density/phase records alone do not fix e or the visible electric charge.

## Where the cost becomes large

Write y=g²v²/m², t=hXc/m² and x=X/Xc. Then μ²/m²=1+y−(y−t)x. If y>1+2t the broken branch includes x=(1+y)/[2(y−t)] with positive fixed-density radial stiffness and a(0,0)=−1. Long-wave stability there requires μ₋≥μ even with luminal sound. This is an enthalpy criterion, distinct from the energy density cut on cold matter. In the parent budget y=11.2(n₀/nc)√(1+t)≥1.4. The marker condition follows whenever t≤.1, a loose necessary requirement from the recombination pressure test on the symmetric branch where P/ρ=u/(4+3u) and u=hX/m²≥t. The marker may sit on a metastable continuation. No claim is made that a rolling solution reaches it or remains there long enough to clump. The compensator adds positive enthalpy and would require a new cosmic inventory.

## Held-out wave numbers

Local control with m=g=v=λ=1, h=0, X=.5, A=.0001, a(0,0)=−.2. Compare equal mean charge and the same positive-species coupling. The rigid control sets δ₋=0 by force. Rows show lowest w/m², rounded from exact rational root isolation.

| Compensation | r | b | k/m=.001 | .010 | .020 |
|---|---:|---:|---:|---:|---:|
| Rigid | — | — | +9.9800e−5 | +8.0001e−5 | +2.0073e−5 |
| Cold mobile | .1 | 0 | −1.8182e−7 | −1.8206e−5 | −7.3097e−5 |
| Causal limit | .1 | 1 | −9.1017e−8 | −1.0078e−5 | −4.8930e−5 |
| Stiff expensive | 1 | .25 | +2.4747e−8 | +2.9265e−9 | −2.4468e−5 |

At .010 the expensive fluid's low-frequency constant-sound-speed closure predicts exactly zero. Retaining radial gradients lifts the zero. The initial check assuming all roots were nonzero failed here and was corrected to allow exact zero. No wave number was removed. The reversal at .020 is a discriminator against rigid compensation. An experimental reading needs density contrast versus elapsed time and a calibrated wavelength, with a volume large enough for the mode. Expansion, finite size, free streaming, collisions, external supports and non-Maxwell interactions can change the conclusion. No laboratory or sky measurement is implied.

Lean proves the determinant identity, cold sign, necessary enthalpy bound and marker algebra. Z3 checks two parameter exclusions and a positive control. SymPy isolates all roots to interval width ≤10⁻²⁰ in m², with exact signs. The reduction from the field equations and the long-wave argument are analytical. Run `bash replay.sh` or add `--skip-lean`.
