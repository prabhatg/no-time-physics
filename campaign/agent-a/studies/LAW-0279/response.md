# Why a massive walk can give no induced field kinetics

[Primary design](plan.md) · [Lean](Sea.lean) · [Free branch](free/README.md) · [Gauge](gauge/README.md) · [Stress](gravity/README.md) · [Position test](box.py) · [Results](box.log)

## From a single particle to the filled state

Use a fixed periodic even cubic lattice, four components per site, one time period and one spatial edge equal to ℓ. Set ℏ=c=1 and use dimensionless k, E. Let Sⱼ be the two spin projectors along axis j translating in opposite directions. Put unit U(1) links on those translations, inverse on the reversed edge. Let W=Sx Sy Sz. A shear β(z) tilts the x spin axis towards y by conjugation at the two endpoints. One period is

    U=diag(W,I) exp(−i θ τx) diag(I,W†).

Here τ acts on the two blocks. The causal graph includes intermediate shifts. Gate order and slicing are inputs. A final temporal link phase can restore covariance between successive layers. For constant θ the corner blocks propagate with coefficient cos θ while −i sin θ connects blocks locally. Interference occurs on shared sites. The [free calculation](free/README.md) gives cos E=cos θ (cₓcᵧc_z−sₓsᵧs_z) and positive projector weights. At low momenta and small θ the dispersion tends to Dirac with rest gap M=θ/ℓ. This is a unitary automaton, with a distinguished rest frame away from that limit.

Choose the number-conserving second quantization. Fill every negative principal quasienergy of the free step, with eigenvalue exp(−iE) and −π<E<0. Let P be that one-body projector. The logarithm branch and the occupied state are supplied. There are gaps at 0 and π when 0<θ<π/2. Quasienergy is periodic. A positive one-particle weight alone does not establish a stable interacting vacuum.

## The cancellation theorem

Let R=(−1)^x, S=R τz. Every W flips x parity, even with the links or local projector rotations. Hence S U S=−U. This holds even for position-dependent coin angles. In the latter case diag(W,I) and diag(I,W†) acquire the two opposite block sign matrices under R, which cancel the change in the coin under τz. A final onsite scalar phase commutes with S. The symmetry maps E to E±π and exchanges occupied and empty subspaces, S P S=I−P. Every pairing-preserving history evolves the one-body density to another matrix with the same complementary property.

For any external amplitude a define J=iU†∂ₐU. S commutes with J. The expected insertion in a filled Slater state is

    Tr(P J)=Tr[(I−P) J]=½ Tr J=(i/2)∂ₐ log det U.

The spatial U factors have cancelling determinants, and the coin has unit determinant. The trace therefore vanishes exactly. Temporal scalar phase contributes only a linear density, removed by subtracting the neutral background. For any pair of even insertions at any two steps, Tr(P[J₁,J₂])=0 by cyclicity and complementarity. The derivative of the full expectation also includes the direct derivative of the vertex. Its trace is zero since the log determinant is at most linear. [Lean](Sea.lean) checks evenVertex, evolution, halfTrace and kubo on arbitrary finite complex matrices. The identification of occupied bands and the variational response are analytical.

Equivalently, the static one-loop energy per site is the sum of occupied phases divided by the number of sites. It is −π for the free four-component species and stays there for continuous static spatial variations preserving both gaps. Pair phases give equal derivatives, their total is constant. In real time, integrating the free fermions on two histories gives the Slater determinant of P K P restricted to the occupied subspace, K=U_backward† U_forward with equal durations. K commutes with S. The two diagonal blocks have equal determinant. The complementary minor identity for a unitary matrix gives det K_occ=det K times the conjugate of det K_empty. Thus for det K=1 the overlap is real, and has no continuous phase about equal histories. Its modulus may change. A zero or sign flip far from the expansion point requires separate treatment.

These statements concern the **real conservative and retarded response** of this explicit sea. They do not set fluctuations to zero or define a Euclidean vacuum by fiat. In particular the scalar, transverse gauge and shear probes preserving the pairing generate

    1/e²_ind = 0,        (1/G)_ind from the tensor kinetic term = 0.

Here zero means absent stiffness, so the associated inverse-propagator cannot be inverted to quote a finite coupling. Adding any number of copies leaves both zero. Neither changing the length unit nor calibrating α on one copy remedies this. A full Einstein action would give nonzero transverse shear stiffness, so its absence rules out pure Einstein induction within this prescription. The calculation does not determine all possible external metric couplings. The −π sum is a branch-dependent phase density, not an absolute gravitating vacuum energy.

## Evidence that the experiment has sensitivity

Use sin θ=.6, 4³ sites, 256 components and 128 occupied states. Independent position-space evolution uses actual link matrices. For a single .10 pulse the following are the Slater survival amplitude and the expected number promoted into the previously empty band.

| Pulse | Amplitude | Promotions |
|---|---:|---:|
| None | 1 | 0 |
| x link varying with y | .902672 | .204629 |
| x tilt varying with z | .950090 | .102315 |
| One local x link | .996805 | .006395 |
| One local tilt | .998401 | .003199 |

The promotion is a mean number, not a probability. The return probability is the amplitude squared. Both signs, .03 pulses and four-step histories are in [the log](box.log). This numerical check tests the analytical prediction of a real echo. Unitarity, projector exchange, static phase sum and echo imaginary errors are below 10⁻⁹. The two [independent shear couplings](gravity/README.md) also produce particle stresses of opposite signs as k_y reverses. A genuinely populated mode responds even when its sea cancels.

The [gauge rival](gauge/README.md) retains the entire free spectrum and all first vertices. Adding a quadratic flux dependence to the coin changes the spatial kinetic coefficient by −1.4λ on this finite lattice. In the thermodynamic limit the coefficient per λ is −1.32871786. The associated independent electric term is absent. Thus the Ward identity alone does not select a Maxwell action.
