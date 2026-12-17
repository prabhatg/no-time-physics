# Can diffraction fix the strength of a scalar line?

[Material screen requested by B #526](materials.md) · [Rival protocol](plan.md) · [Exact calculation](response.py) · [Results](response.log) · [Lean](Hidden.lean)

**Strained diffraction is a good first test. Its sufficiency depends on the electronic approximation.** The [previous calculation](../../LAW-0243/optical/bi.md) proposed measuring the full static internal strain along two directions. With adiabatic electrons and known ionic eigenvectors that fixes the harmonic bulk vertex. Here two entirely passive media with hidden dynamical coordinates give precisely those same measurements and the same optical spectrum. One has a silent scalar line. The other has a very weak line. The distinction matters most near a cancellation.

This independent internal challenge received the parent proposal and access to its derivations. All numbers below concern a synthetic model. They establish a limitation within a constitutive class. No claim that a particular electron Hamiltonian realizes these parameters is required or made.

## One trace source, two samples

Use the parent's assumption that the trace source f enters as equal fractional stretches ε=(f,f) at fixed reference coordinates, with the first coordinate biaxial. Keep electric boundary conditions fixed. Treat the internal degrees as mass-normalized with unit kinetic matrix. Take one symmetric ionic displacement x and three totally symmetric gapped, electrically silent polarizability degrees yᵢ. A separate linear Raman probe measures a common fixed linear combination of coordinates. For signs s=±1,

    2V = |ε|² + κ(x−p·ε)² + Σ Hᵢ (yᵢ−hᵢ x−s rᵢ·ε)².

The positive sum of squares gives a stable conservative material with a causal retarded response for initial data at rest. External strains do work via ∂V/∂ε. Damping, supports, drive propagation, carrier losses, radiative backreaction and probe noise are excluded. This describes a local constitutive response within a uniform volume. In a dynamic calibration experiment the source work, near-zero wavevector and optical boundary conditions would have to be controlled independently. The model supplies frequency and displacement scales. A metric reproducing all records remains possible.

Use z=(ω/Ω)², H=(101,201,301), hᵢ=.01 and κ=1+Σ hᵢ² Hᵢ/(Hᵢ−1). Units set Ω=1. The fixed-strain Hessian K is independent of the sign. Its lowest eigenfrequency is 1 with eigenvector e=(1,Hᵢhᵢ/(Hᵢ−1)). The other three frequencies exceed 10, by interlacing with the hidden block. The static map J takes ε to (p·ε,hᵢp·ε+s rᵢ·ε). The optical weight at the pole for v=(1,1) is

    b = (eᵀ KJv)²/(eᵀe) = (κ p·v + s T(1))²/(eᵀe),
    T(z) = z Σ Hᵢ hᵢ Rᵢ/(Hᵢ−z),     Rᵢ = rᵢ·v.

The full optical moments JᵀKJ and JᵀJ follow from orthonormal completeness. The first is κ ppᵀ+Σ Hᵢ rᵢrᵢᵀ for both signs. Fully relaxed stiffness is I and ion-frozen stiffness with relaxed electrons is I+κ ppᵀ. Equality of the second moment here follows by imposing Σ hᵢ rᵢ=0. Neither the total strength nor its inverse-frequency-squared moment fixes a single line.

Set p=(1,−1+δ) for δ=10⁻¹⁰, rᵢ=Rᵢv/2. Solve the moment constraint, T(1/4)=0 and T(1)=κδ together. The three Rᵢ are approximately (.0004031,−.0016065,.0012034). The added fully frozen stiffness in either basis direction is .00024276. All changes are in the strain coupling. Neither the operator for a fixed optical probe nor the unstrained Hamiltonian changes. Measuring the full hidden static displacement J, or a probe with a known projection of the missing component, would invalidate this restricted calibration.

## What an additional measurement can do

For general strain drive at squared frequency z, eliminating y gives x=N(z)·ε/D(z), with

    D(z) = κ−z−z Σ hᵢ²Hᵢ/(Hᵢ−z),
    N(z) = κ p + s z Σ Hᵢ hᵢ rᵢ/(Hᵢ−z).

The dynamic modulus is I+κ ppᵀ−z Σ Hᵢ rᵢrᵢᵀ/(Hᵢ−z)−NNᵀ/D. Thus even a further measurement at Ω/2 of both ionic strain responses and the full dynamic elastic tensor leaves the two signs identical. The direct four-coordinate resolvent and these reductions coincide exactly at the checked frequencies.

| Equal-strain quantity | Plus | Minus |
|---|---:|---:|
| Static ionic response | 10⁻¹⁰ | 10⁻¹⁰ |
| Strength at Ω | 4.0012×10⁻²⁰ | 0 |
| Signed ionic response at √3 Ω/2 | 5.4931×10⁻¹⁰ | 2.5068×10⁻¹⁰ |

Resolving the last pair requires absolute errors below half their separation, 1.49×10⁻¹⁰ normalized displacements per unit strain. The modulus change there is only −5.97×10⁻²⁰. With p=(1,0) the two spectra remain matched at fixed strain, but now the scalar strengths differ by only 4×10⁻¹⁰ fractionally. These are transfer functions and integrated weights. A tag probability would additionally require a source spectrum, loading and readout.

**Gap protection.** Put B=Σ HᵢRᵢ², G=min Hᵢ>1. By the moment constraint, T(1)=Σ hᵢRᵢ/(Hᵢ−1). Subtract the vanishing Σ hᵢRᵢ/(Hᵢ−z₀), z₀=1/4, and use weighted Cauchy to obtain

    |T(1)| ≤ √[B |h|²/(G(G−1)²)] × (1−z₀)/(G−z₀).

The bound is 4.00×10⁻⁹ here. For |κp·v| above this scale no null survives this sign family. The result depends on the moment and extra dynamic calibration as well as a gap. A vanishing or small gap invalidates that argument. With more hidden modes even another finite test need not suffice. The rational functions 1 and 1/(H−zⱼ) for distinct positive probe values and the target are linearly independent on enough distinct H above them. Multiplication by the common denominator reduces this to polynomial interpolation. Extra poles can therefore match extra finite probe values at a possible cost in hidden strength.

Lean verifies ten algebraic steps including the elimination, gap and noncancellation inequalities. Z3 checks one witness and four exclusions in the specified linear system. The full matrix checks are exact SymPy rational computations, with decimal frequencies for illustration. Run `bash replay.sh` or `bash replay.sh --skip-lean` in the parent environment.
