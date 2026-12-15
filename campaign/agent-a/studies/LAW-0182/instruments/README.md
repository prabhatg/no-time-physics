# Which latch fires first, and how far away is the receiver?

Run `bash replay.sh` with Python, NumPy, SciPy and z3-solver. The local protocol and digest precede scoring. The script reproduces both TSVs and logs in a temporary directory with single-threaded BLAS. Exact byte comparison assumes the same numerical stack. These are deterministic predictions from the **free transfer approximation** to the proposed m=.1 grounded slab. The detector, real evolution, transverse translation labels and baths are supplied. No interacting state, monopole, dynamical string or observed data enter this test.

## Shared inputs

Let T shift one layer forward on W−1 interior sites, with missing hops zero, and d=4Σ sin²(kᵢ/2) over y,z. Set

    B=(2.1+d/2)I−(T+T†)/2
    C=(T−T†)σx/2+i(sin ky σy+sin kz σz)
    Q=[[B⁻¹,−B⁻¹C],[CB⁻¹,B−CB⁻¹C]]

Spin and position products are implicit. The Wilson probe uses the lowest positive log eigenvalue of Q, with reciprocal pairing checked and direct W=2 dispersion checked. The harmonic through-film mode uses 2 asinh(√d/2). This is the linearized through-holonomy difference channel. Projection on normalized bands discards overlaps and the k-independent width normalization. The plane supplies the charge reference. These are ideal band packets, with no claim of a microscopic local spinor receiver.

## Time from joint records

At momenta k and 2k on y, k=2π/L, denote the carrier and film energy differences by g,w. Initialize both probes bright, with D the dark projector and A=D⊗I, B′=I⊗D. The competing terminal effects are .4A, .4B′ and .08I. Before the first jump use

    H=(g X⊗I + w I⊗X)/2 + U AB′
    K=−iH−Σeffects/2
    KR+RK†=−ρ₀

Uniform loss ensures decay. R integrates the surviving density, including detector backreaction. Each probability is the trace of its effect times R. Each attempt gives one label with no external readout deadline. The rival interaction U=1 shifts only simultaneous dark occupation, preserving isolated measurements with the other probe absent.

| W=3 L=6 | Carrier | Film | Loss |
|---|---:|---:|---:|
| Baseline | .140129 | .542922 | .316949 |
| Rival | .112822 | .550646 | .336532 |
| Dispersions ×.9 with fixed meters | .127463 | .537483 | .335054 |
| Zero splittings | 0 | 0 | 1 |

The .027307 carrier shift passes the frozen .001 test. Z3 independently solves the two real-expanded matrix systems for nine-decimal input gaps and excludes a shift outside (.02730,.02731). This excludes neither free-band error nor other rivals. See race.tsv for all four sizes. A constant scalar potential cancels within fixed charge. A common slowdown scales K and effects together, rescaling R inversely and preserving every label. Records discriminate relative rates under controlled interactions. An absolute duration remains unidentified. The continuous generator time and loss rates are inputs.

## Independent spatial challenge

Translate a normalized packet with y,z gradient tags, with total momentum probability d/Σd. Drain the translated packet r at rate .4 and add loss λ. For source s the eventual hit probability is

    Pλ=.4 ∫₀∞ exp(−λt) |r† exp[(−iE−.2rr†)t] s|² dt.

All attempts count. Loss is 1−Pλ. Group equal-energy symmetry orbits, keeping the receiver component in each. Orthogonal components can only be lost. Real reduced coordinates and symmetric evolution permit exchanging source and receiver in the amplitude. Direct quadrature checks the reduced solver at L=8. The delay log(P.08/P.16)/.08 averages the conditional mean hit time over the loss interval. This reading needs calibrated hazards.

Independently use the static Dirichlet inverse of (2+d)I−T−T† at layer one, Fourier transformed to G. The work proxy −log(G(v)/G(0)) reads screened attenuation with no timing input. Multiply each reading by 5 divided by its own (5,0) reading on that slab.

| Reader | Within 10% | Worst error | Largest relative change L32 to L48 | (6,±8) W3 L48 |
|---|---:|---:|---:|---:|
| Carrier | 4/20 | 31.96% | .25% | 6.937 |
| Film | 0/20 | 39.46% | 2.81% | 6.073 |
| Static | 20/20 | 9.08% | .00006% | 9.301 |

The dynamic readers fail especially on diagonals. No size alarm fires. Reflected rays count separately and are symmetry copies. A spectator positive Gram matrix with diagonal one and cross term .5 keeps the same axial calibration and records while assigning squared lengths 148 and 52 to (6,±8). This rival leaves the dynamics fixed. It tests uniqueness against invisible geometry only. If the records must measure this sheared geometry, their reflection symmetry fails that requirement. The static reader recovers approximate lattice ranges over the selected rays. Geometry and the calibration mark are supplied. Both time and distance remain compatible with a fundamental metric generating the same records.

## B review extension · one weak bulk reduction

[Design](bulk.md) · [mobile reference extension](pair.md) · [code](bulk.py) · [all probabilities and controls](bulk.log).

Fix the Wilson mass at .1 and the independent square mass at .10652. Here β=1/(cosh(8 asinh(.10652/2))−1)=10.861848, giving tree 4πβ=136.4940. The approximate 137 target additionally uses polarization. In this section the electric coefficient is β and the magnetic coefficient c²β. Take d=4Σ sin²(kᵢ/2) over three spatial axes, remove its constant mode when inverting, and write G for the periodic Green function of d. Keep instantaneous Coulomb attraction V(x)=−G(x)/β to a unit compensating hole at the origin. A common self-energy cancels. With M=.1+hd/2 use

    E = 2 asinh[½ √((M²+h²Σ sin² kᵢ)/(1+M))]
    ω = 2 asinh(c√d/2)

This ideal positive-band Hamiltonian uses scalar density vertices. It drops spin form factors, exchange with transverse light, compact defects, vacuum polarization and pair creation. Its photon remains harmonic. This is a finite-strength approximation separate from the slab ensembles. A static reference breaks translation invariance and can absorb momentum. In a second calculation the reference is mobile, has equal mass and carries opposite momentum. The neutral pair at total momentum zero then has kinetic energy 2E in its relative coordinate. Its relative motion cannot establish a one-charge pole.

### Self-triggered clock

Retain the LAW-0181 phase latch at L=64, restricting the carrier to the two axial momenta k=2π/64 and 2k. The filter is a physical assumption that prevents scattering into all other modes. Write g and w for the carrier and photon gaps. V mixes these momenta by v=−1/(βL³d(k)). In the sum and difference basis its diagonal shifts are ±v. Start bright. The surviving carrier amplitude excluding loss evolves by

    K = −i [[v, −g/2],[−g/2, −v]] − diag(0,.04)
    C(w) = .08 ∫₀∞ exp[(iw−.005)t] |(exp(Kt))₂₁|² dt

A dark jump records a photon quadrature, with separate preparations for X and Y. Compute C with the two-copy resolvent. Event probabilities are (C(0)±Re C(w))/2 or (C(0)±Im C(w))/2, plus loss 1−C(0). No scheduled readout enters.

| Relative rates | X given hit | Y given hit | Loss |
|---|---:|---:|---:|
| No attraction | −.302103 | .036786 | .167420 |
| h=c=1 | −.302103 | .036786 | .167420 |
| h=.8, c=1 | −.159600 | −.020934 | .205709 |
| h=1, c=1.2 | −.186081 | −.041280 | .167420 |
| h=.8, c=1.2 | −.093102 | −.036870 | .205709 |
| Mobile reference, h=c=1 | −.040631 | .583928 | .125891 |

The projected Coulomb correction changes either conditional mean by less than 2×10⁻⁷ here. Changing relative rates or the reference has a much larger effect. This clock tests rate ratios for a specified apparatus. Neither a common lapse nor an absolute time unit follows from these labels.

### Four spatial readers

Use v=(6,0,0),(4,±4,2) on L=40. In each band the normalized initial packet is uniform over 27 sites centered on the origin with phase exp(iπ v·x/24). Omit the photon zero mode before normalization. Translate that packet by v for detection. Interleave half kinetic, full potential and half kinetic steps for massive probes. Read the maximum overlap probability over snapshots t=0,.25,…,24 in separate trials. Divide its peak time by the axial peak time and multiply by six. This detector uses sampled generator times, distinct from the first-hit experiment above. The flight log uses h=0 as the photon flag, with a denoting c there and the attraction multiplier for carriers.

For static work use D(v)=G(v)−G(16,0,0) and read 16/(1+D(v)/D(8,0,0)). For a separate mechanical instrument mount a scalar displacement u at each site with bending energy Σ(Δu)²/2. Apply opposite unit loads at the two endpoints and measure relative deflection. Minimization on mean-zero fields gives J(k)=1/d² off the zero mode and deflection 2[J(0)−J(v)] in position space. Normalize by the axial deflection and multiply by six. The mechanical meter is an independent supplied material law using the same adjacency. Neither static reading uses a time input. The electric normalization cancels only after converting the static work into a calibrated length.

| Reader | Diagonal | Control |
|---|---:|---|
| Carrier | 7.75610 | 7.9500 without attraction, 6.7200 for h=.8 |
| Photon | 6.18750 | 6.21429 for c=1.2 |
| Static work | 5.87604 | 6.04595 at L=128 |
| Mechanical | 6.02771 | 6.01379 at L=128 |

Only the carrier misses the 10% gate. Halving integration steps at fixed readouts changes carrier probabilities by less than 7×10⁻⁸ and neither inferred length. Halving the readout interval changes the photon to 6.28125 and leaves the isotropic pinned carrier at 7.75610. For the mobile relative coordinate the .25 and .125 readings are 8.10 and 7.75610. The resolution dependence cautions against treating the alias as a physical shift. Static and mechanical length changes under volume increase stay below 3.1%, though the raw static potentials and displacements have stronger volume dependence. Flight volume dependence remains open.

Reflection leaves all four readings invariant. Z3 checks that adding a spectator xy Gram cross term .5 gives squared lengths 52 and 20 and prohibits their equality. A shear that actively changed the apparatus could be detected, while a latent shear leaving records fixed remains possible. Neither an intrinsic metric nor its absence follows. A fundamental metric generating the same observations survives in both tests.
