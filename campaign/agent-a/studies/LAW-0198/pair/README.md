# A lower-bounded action and a discriminating photon measurement

[Primary design](plan.md) · [B's addition](review-plan.md) · [Transfer test](holdout.md) · [Alternative](impedance.md) · [Stress test](stress.md) · [Lean](Compact.lean) · [SMT](algebra.py) · [Line and work](lines.log) · [Energies](cert.csv) · [Scores](scores.csv)

## Before any projection

**Proved square algebra, certified witnesses.** Put two tagged opposite complex charges on a periodic axial wire through a cubic field. Tags exclude annihilation of the entire observed pair. Take Hamiltonian time and Coulomb gauge, with global photon mode omitted. Use compact parallel transport T on the wire from the linear Maxwell potential. A gauge change on each link acts by conjugation, with the corresponding site phase on matter. Let a=2π/W, p the physical momentum, k=2 sin(ap/2)/a and

    w(p) = acosh[3(2+cosh a)/(2+cos ap)−2]/a,
    D_U = (1−T)/a,  f(p)²=(w(p)²−1)/k² .

At k=0 use the continuous extension. By unitary spectral calculus w≥1, and the matter part for each species is

    ||Π||² + (1+δm²)||φ||² + || f(T) D_U φ ||² .

This factors the exact axial dispersion through compact link differences. The filter mixes links. A sum of unfiltered nearest-neighbor squares gives a different dispersion. Include the positive longitudinal energy e²ρ†D⁻¹ρ/2 on nonzero modes and transverse oscillators (ζ Π_T²+Ω² A_T²/ζ)/2, ζ>0. D=Σ k², Ω² the sum of the three squared massless axial dispersions (replace cosh a by 1), V=(aL)³. Treat the Coulomb term as the Gauss solution. The density is the canonical charge of each complex oscillator. Use both signs of frequency, without restricting pair count in this definition. For thick wires smear the density and potential with the same transverse heat kernel before exponentiating. There the wire transforms with the smeared gauge parameter. No compact magnetic plaquette measure is assumed.

[Lean](Compact.lean) proves positivity of the real and imaginary link and the full finite sum of squares over any scalar satisfying the two positivity axioms. [Z3](algebra.py) checks the compact identity and filter factorization. The spectral reduction and positive quantum form interpretation are analytical assumptions detailed in [physical review](../transfer/README.md). All assigned mass terms satisfy 1+δm²>0. No perturbation polynomial replaces the full action in the lower bound.

**Proved unbounded witnesses.** Expand only the phase of the cross term of the unfiltered link at angle 4. With unit mass at each site and amplitudes (in,n), the linear truncation gives −4n². With (−n,n) the second-order truncation gives −10n². Vanishing canonical momentum gives zero charge. Any fixed field cost loses to either sequence. Keeping |x−(1+iθ)y|² instead breaks exact gauge invariance. [Arb](taylor.py) repeats the classical obstruction for the filtered symbol by shifting ap by −4 from π/2 (linear) and π (quadratic). A transverse nonzero mode constant along the wire produces that axial shift for finite field cost. This is a witness against a global lower bound on these polynomial actions, outside small-field validity. The previous quantum counterflow test stands separately.

## Which current and which energy?

**Analytical projection, certified finite output.** For i→l put j=i−l, x=w_i, y=w_l. Let s=P−i, t=P−l denote the complementary momenta, with P converted to mode indices. A link derivative at nonzero axial transfer is a commutator divided by the link gradient. A uniform shift differentiates w. Canonical normalization then gives

    R± = (x±y)/(2√xy),   J = (x−y) R+ / k_j,    J(j=0)=w′(p).

J is the same on the two sheets. Lean checks both cleared Ward identities. Reverse j on the second leg, averaging both orientations at Nyquist. [Independent review](../vertex/README.md) compares the older currents. For g=8e², r=k_y²+k_z² and squared profile h=1 or exp(−r), sum transverse modes at fixed j excluding total zero,

    A_j=Σ e² h/(VD),  b_q=e² h ζ r/(2VDΩ),  G_j=Σ b_q,  F_j(d)=Σ b_q/(Ω+d).

The static source work at separation n links is Σ A_j (1−cos(2πjn/L)). It and its finite differences are identical across the two point prescriptions. At L=384,W=8,g=1 it lies in [.0265258233,.0265258234] at n=1 and [.0386337123,.0386337124] at 8. Lines marked work give n then outward ticks of 10⁻¹⁰. Short-distance work changes with cutoff and profile. The Coulomb strength at low momentum stays fixed. Dynamical screening beyond the retained order remains open.

Take a single charged particle above vacuum. Acting once with charge gives a scattered state and a created pair. Subtract the vacuum contraction. Bose enhancement on the occupied mode leaves one extra crossed square. In second-order transverse energy the scattering denominator is Ω+y−x and the extra pair denominator Ω+y+x. The second variation of w² under a nonzero wire mode follows by conjugation with the gauge phase of amplitude 1/k_j. Its diagonal quadratic coefficient is (y²−x²)/k_j² after summing both signed transfers. At zero transfer use (w²)″/2. Divide by 2x for the added oscillator amplitude. Thus use

    δ_i=Σ_l [A_j ((R+)²+(R−)²)/2 + G_j C_il/(2x)
                   − J² (F_j(y−x)+F_j(y+x))],
    C_il=(y²−x²)/k_j² or (w²)″/2,
    δm²=−2δ_0,   d_i=x+δ_i−δ_0/x .

This is the vacuum-subtracted order-e² prescription. The tree control uses d=w. The log gives g, mode, then lower and upper ticks of 10⁻⁸ for the four separate contributions at unit g, actual δ and calibrated d. The charge threshold is min_i(d_i+d_s). The checker compares every charge difference to the corresponding minimum free photon energy, excluding strict lowering by any sequence of free photons. Charged rest mass is one. No claim of an exact nonperturbative threshold.

For complementary vertices use subscripts 1 and 2. Keep the [previous quadratic pair model](../../LAW-0197/pair/README.md) with this current and the two line choices,

    H_il = δ_il(d_i+d_s) − A_j R1+ R2+ + λ² J1 J2 X,
    V_il = − A_j R1− R2− + λ² J1 J2 [F_j(x+y)+F_j(w_s+w_t)],
    Xavg = [F_j(x−y)+F_j(y−x)+F_j(w_s−w_t)+F_j(w_t−w_s)]/2,
    Xret = F_j(x+w_t−E)+F_j(w_s+y−E).

E is the first positive loss of positivity of [[H−E,V],[V,H+E]]. The energy-dependent test changes only X and solves for that E. It retains vacuum denominators in V. This isolates B's proposal. It lacks the corresponding full set of self-energy, two-photon, normalization and vertex corrections. Neither closure has a controlled error versus the unprojected action. In the λ scan only exchanged vertices change, a deliberate diagnostic breaking common normalization.

## A parameter-free intervention after opening the first scores

**Certified algebra.** For equal velocities at j=0 each mode subtracts v² ζ/Ω² against 1/D in electric work, times the same weight. Demanding the same static kernel for a parallel current of unit speed mode by mode fixes ζ=Ω²/D. This is an extra physical condition. It keeps every free photon frequency, the work, limiting slope, charge and rest calibration while changing the equal-time photon variance from 1/(2Ω) to ζ/(2Ω). At transverse angle π in one direction and all other momenta zero the ratio is between 1.73 and 1.74, independently of pitch. This is a direct way to distinguish the proposals. In the continuum identity Ω²=D the exchange at Δ=v k reduces to (1−v²)/(r+(1−v²)k²). At finite lattice momentum the matched j=0 cancellation alone cannot impose this identity everywhere.

[Results and failures](../README.md) · [Numerical verification and file schema](verification.md)
