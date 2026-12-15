# Two carrier clocks and two operational rulers

**Conditional.** In response to [B #394](https://github.com/prabhatg/no-time-physics/pull/394), test one additional fermion in the empty positive subspace of each half-filled free sea, with a rigid compensating background. Peierls saddle only. There is no fluctuating electric string, interaction or dynamical wall. This internal reviewer knew the parent proposal and the earlier calibration. [Frozen plan](protocol.md) · [packet calculation](measure.py) · [later static comparison](static.md) · [density calculation](energy.py). The old ring references are external comparisons. No old vacuum is imported into these carriers.

## Charged time readings

Set hopping and ℏ to one. On the axial slice use
$$
 h(k)=\sin k\,\sigma_z+[.1+w(1-\cos k)]\sigma_x .
$$
For Wilson w=1 this is a spin block at zero transverse momentum. For staggered w=0 choose a transverse eigencombination exchanged by the alternating mass. The remaining momenta k and k+π are a two-level pair in the half-zone. The Fourier potential exchanges the pair at the zone seam. The positive branch launch has real spinor with both components positive. The probability envelope is Gaussian with rms 1.25 momentum bins about π/4. For the perturbed Hamiltonian project into its unoccupied subspace. This models Pauli blocking with the sea already filled for each setting. It is not a quench of the sea.

Let a denote acceptance, and p the normalized spectral weights of the resulting state. The probability per launch for returning to this accepted mode is $a|\sum_j p_j e^{-itE_j}|^2$. Every other outcome including failed preparation is a miss. This assumes ideal coherent mode extraction. Each sample needs a fresh launch. The reader scans a window centered at each multiple of the flat group period L divided by group speed, corrected for the supplied lapse. This is a calibrated search, not a clock operating without timing input. All three maxima and the normalization are in [the return table](returns.tsv). Resolution is .001 nominal periods. The threshold is .5 per preparation.

| L=128 setting | Wilson first peak | Staggered first peak | Resolved windows of three, Wilson / staggered |
|---|---:|---:|---:|
| Flat, also uniform scalar .04 |133.253|182.821|3 / 3|
| Lapse .9, scalar .04 |148.059|203.134|3 / 3|
| Same but mass unscaled |147.467|203.540|3 / 3|
| Flat with .04 cos(2πx/L) |134.318|194.521|3 / 2|

Multiplying the complete Hamiltonian by .9 stretches both clocks by 1/.9, just as 2J and 4J ring frequencies become 1.8 and 3.6. This is enforced by the lapse postulate. A spatially constant scalar offset cancels at fixed particle number. The unscaled-mass rival preserves all flat calibration while changing the rate. A nonconstant electric potential also changes propagation and the staggered third peak drops to .482. The ring probes are localized references in an equipotential patch. Their internal coupling in a spatial gradient is unspecified. On L=64 only the first staggered return clears .5 in each of five settings. A resolved peak need not mean a completed lap on any single preparation. Repeated destructive checks would change the state. No absolute time or equivalence principle follows.

## Flight and equilibrium work

With $E(k)^2=\sum\sin^2 k_i+[.1+w\sum(1-\cos k_i)]^2$, measure the translated packet overlap squared
$$
 \left|\int d^3k\ p(k)\exp[i k\cdot v-itE(k)]\right|^2 .
$$
Use the Gaussian on the covering momentum space, equivalent to folding its probability density into the zone. The receiver projects onto the translated launch mode. All tested displacements are even so the staggered folding contributes no residual phase. Launch momenta are centered along the tested directions. Thus aiming and mode matching already use the lattice. The .05 time grid gives peak estimates only. Initial probability .17510 is substantial. These are packet peaks, not first causal arrivals.

For static work in the same saddle, the band projectors give a positive density susceptibility proportional to the momentum average of
$$
 (1-\hat d_k\cdot\hat d_{k+q})/(E_k+E_{k+q}),
$$
where d contains the three sines and the mass term. Indeed the trace of opposite projectors gives the numerator up to the constant spin and taste factor. For staggered fields the full-zone sum unfolds the shifted sine signs of the doubled cell, with scalar density vertices. Terms with unmatched Clifford factors vanish under the trace. This uses both staggered tastes. A fixed overall factor cancels in the range. Treat its inverse on nonzero momenta as the electrostatic Green function G without a bare term. A separate point-pair support and weak-source work meter are required. Use $D(v)=G(v)-G(16,0,0)$ and infer $16/[1+D(v)/D(8,0,0)]$. This is an effective Coulomb calibration, without an independent mechanical standard.

| Probe for (4,±4,2) | Wilson | Staggered |
|---|---:|---:|
| Flight peak / axial peak |5.35 / 5.90|7.35 / 8.15|
| Flight length, axial mark 6 |5.44068|5.41104|
| Work length on side 32 |5.54287|5.61139|
| Work length on side 64 |5.97149|6.02827|

[Flight refinements](ranging.tsv) at 12 and 18 Hermite points per dimension chose identical peaks. The [static calculation](energy.log) convolves the Laplace factors by FFT with 32 and 48 mapped Legendre nodes. Three direct mode sums per size and species agree to relative error below 2e−9 at 48 nodes. Finite-volume shifts are much larger. Flight and work use different calibration specimens. Their errors share the lattice and do not establish a speed standard.

Reflection kᵧ→−kᵧ interchanges the two tests without changing the dispersion or scalar response. The shear assigning squared lengths 52 and 20 instead of 36 therefore survives when it is a spectator metric. Imposing universal isotropic propagation with respect to that shear would predict unequal flights. Neither premise follows from the saddle. Run bash replay.sh for all synthetic checks.
