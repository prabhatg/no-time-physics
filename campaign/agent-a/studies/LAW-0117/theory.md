# Dynamics, inverse problem and limits

## A source released once

Set c=1, the equilibrium outer radius to 1 and a reference mass to 1. Use one spatial axis for the mechanics and projected propagation directions in three dimensions for the output. Newtonian mass, stiffness, G=10⁻⁶, flat light travel, the clock laws, pulse energies, a common initial rest state and a 48-unit evaluation window are inputs. The one-dimensional center of mass is free. The gauge is an inertial proof mass with a spring to the hub. It is a resonant proxy for a pressure instrument, without a fluid equation of state.

Let y be the ten displacements, M the diagonal mass matrix, and D the outward difference operator on the nine bonds. Row i measures outward endpoint separation relative to equilibrium. With positive stiffnesses K and switched targets r the matter energy is

$$
E_m=\tfrac12 v^T Mv+\tfrac12 (Dy-r)^T K(Dy-r).
$$

The hub starts at the origin. The visible stations are at ±.5 and ±1. Additional masses lie at ±.25 and ±.75 in separate channels. Only hub bonds are loaded. The instantaneous change debits the battery by the new spring energy, with the switch assumed stationary and lossless. A displacement-free gauge attachment at zero equilibrium length has no leading radiative moment. The gauge sees base acceleration and reacts on the hub. The switch's own stress, energy of creating the background geometry and static binding are absent. In particular the model emits from subsequent bond motion and omits the stress-rate impulse of changing a rest length. It represents a prepared release. It cannot predict radiation from realistic preparation.

With a fixed hub, right internal targets +a and −a and common angular frequency f give outward displacements ±a(1−cos ft). Their forces at the hub sum to zero. Their weighted stresses have unequal lever arms and retarded phases. In the full calculation the hub moves, and the cancellation is approximate. When both sides have the same visible loading the hidden differential motions can dominate radiation without noticeably affecting outer radar.

## Field transport and recoil

[physics.py](physics.py) uses a reduced positive-energy radiation model. It inherits the longitudinal angular projection of [LAW-0116](../LAW-0116/theory.md) for spring stresses. For each signed direction u, the axial momentum of a line packet carrying energy E is uE. Transverse components are assumed to cancel by azimuthal symmetry. Each direction has weight 1/n under midpoint integration of its hemisphere. Let L be equilibrium bond length, C the midpoint average of the two endpoint velocities and

$$
b=-\sqrt{G/(2n)}(1-u^2) K_i L_i D_i.
$$

At each port with incoming amplitude x and midpoint mechanical velocity v, use

$$
a=\frac{bv}{1-uCv},\qquad y=x+a,\qquad
\Delta E=\Delta t\,a(2x+a).
$$

Give the endpoint momenta a kick
$$
\Delta p=-\Delta t\,(2x+a)b^T-u\Delta E C^T .
$$
The first term has zero sum over endpoints. The second sums to the opposite projected field impulse. Taking the dot product with v gives exactly minus the energy increment. Because v is the mean across the simultaneous kicks, this is the change of kinetic energy. The denominator is a chosen work correction, not a derived gravitational vertex. The recorded local residual measures the remaining iteration error.

Ports sit at equilibrium projections. The eight nonzero-length midpoint locations are distinct on each signed line. The delay to the downstream cut from midpoint position xᵢ is $d_i=1-u x_i$. The discrete grid realizes every delay as an integer number of steps. One implementation routes incoming waves port to port. A second sums emissions shifted directly to the cut. Squaring before summing emissions would lose precisely the interference that drives the sign. At the final cut count all packets still on links, including terminal links. Summed material momentum is the negative of escaped plus in-flight momentum after all optical packets return. Retaining the linear internal reactions alone would miss the net kick.

These equations are a **passive line model**. They lack a covariant source, gravitational stress of the light and battery, the dynamical near field, and self-consistent metric corrections to the clocks. The impulse is a wave-model prediction. Neither tensor gravity nor equivalence with general relativity is established. The alternative uniform-bond calculation changes spatial radiation profiles only in the independent predictor.

## Light, clocks and storage

A packet of energy e traveling in direction s=±1 carries momentum se. The emitting hub of mass m and velocity v loses momentum se. Charge its reservoir $e-sev+e^2/(2m)$. At reflection let q be incident plus reflected energy. Momentum transfer is sq, so exact balance with the Newtonian mirror requires

$$
q^2+2m(1+sv)q=4me.
$$

Use the positive root. At absorption the hub gains se and its battery gains $e-sev-e^2/(2m)$. The free mechanical segments are affine matrix exponentials. Radiation kicks occur at step midpoints. Light intersections are solved on each smooth segment. Two launches requested by the same return are issued locally in a fixed order with no intervening drift. Reordering the independent field directions was tested separately.

Clock A is $dA=\sqrt{1-v_h^2}\,dt$. Clock B has $dB=(1+.04(y_{+1/2}-y_{-1/2}))dA$. Counts are integer floors after scaling by 40,000 and 12,000 and adding .25. The second launch fires on A count 12,000. Exact threshold convention prevents floating-point ambiguity at that crossing. The offset sensitivity changes recorded values after the fact. Packet energy units are 10⁻¹¹. Each reception stores nine integers, including signed arm code and local sequence number. The extension uses codes ±2 for internal returns. The hidden evaluator retains unrounded data. A missed-return control deletes one record and checks refusal. Actual loss and recovery are future work. A run terminates its record after 22 outer returns per side. This is a local count window, not a detected full period.

The log has at most 46 rows, with a preallocated blank memory. A 32-bit slot per integer is sufficient, or 13,248 bits total. The model assumes degenerate memory and no erasure, preparation heat or stress from the clock mechanism. All arms draw on the same finite battery. No active reset is simulated.

## Predicting the sign from two additional echoes

At each first outer return send one extra packet toward that side's near internal mass. Convert its emission and reception counts to readings l and r. In the approximate symmetric, stationary-hub model the light reflects at $t=(r+l)/2$ and the outward displacement is $x=(r-l)/2-.25$. Recover

$$
f=\arccos(1-x/.01)/t.
$$

This requires known target amplitude and the first half-period. The code checks the domain and the upper-frequency bound. There is no fitted mapping from signs to frequency labels. Only A and the supplied constants enter. The same target could be ambiguous at later contacts.

[transfer.py](transfer.py) diagonalizes the symmetric visible half-chain with stiffness rows (1,−.5) and (−.5,.5), unit masses and initial acceleration (.001,0). Each normal velocity is proportional to sin(ft). The two hidden velocities on each side are ±.01 f sin(ft). Multiply each bond's velocity difference by −K L. For each direction delay each term until its front, integrate all pairwise sine products from the later front to time 48, then integrate with weight $Gu(1-u^2)^2/2$ over the signed sky. The independent implementation drops the radiation reaction, optical kicks and the moving-port denominator. Its true-frequency limit can therefore differ from the coupled result. The separate uniform-bond version averages the delayed sine over each full bond before time integration.

A second interior echo means one on each side. In the one-sided comparison both probes still travel but one return is hidden from the inference. This equalizes physical disturbance. A device which never launched that packet would be a different comparison.

## Quantization and thermodynamic sensitivity

There is no Planck constant in the classical runs. For a conditional check only, assume independent coherent output modes with Poisson occupation and no thermal background. Mode j has frequency ωⱼ, projected direction uⱼ and mean energy Eⱼ. Then the variance of signed impulse is $\hbar\sum_j u_j^2\omega_j E_j$. If the energy-weighted mean angular frequency is at most 1, a sufficient five-standard-deviation separation from zero for all close cases is ℏ below 3.23 × 10⁻¹⁸. That bandwidth assumption is unverified, especially for a sudden release. This estimates a variance, not an observed confidence level.

An optical carrier of angular frequency 4 × 10⁶ and mean packet energy 10⁻⁸ has coherent energy variance ℏωE in a narrow-band approximation. Requiring rms energy jitter below one tenth of a return-energy bin gives ℏ below 2.5 × 10⁻²³. A pulse with rms duration 2.5 × 10⁻⁶ and a Gaussian minimum bandwidth has rms angular width 2 × 10⁵, 5% of this carrier frequency. A single hypothetical value 10⁻²⁴ satisfies these two estimates. It is a design sensitivity, without a physical calibration or proof that all counts survive. Timing error, quantum recoil, phase diffusion, thermal correlations and detector efficiency can erase the separation. The earlier illustrative 10⁻¹⁵ would fail this optical estimate. Neither clock phase per action nor a universal ℏ is derived.
