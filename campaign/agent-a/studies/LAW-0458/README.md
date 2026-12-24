|Sector|Result and falsifier|Time source|Distance source|
|---|---|---|---|
|Gravity|A massless common wave needs a static cancellation. Test the extra pole and light versus matter response.|Oscillation counts|Network links and tensor action|
|Vacuum and cosmology|Rest density implies HR ≥ 0.517 at the two trial normalizations. Test dilution and curvature.|Assumed expansion law|Supplied cell density|
|Dark matter|The relative mode is massive. Require a lifetime, abundance and lensing transfer before assigning it to a halo.|No production clock|Static range|
|Clocks|Two beats give a ratio of 0.470151. Change preparation and count missed turns.|Relative phase records|Angular drive profile|
|Distance|Compare tail attenuation and a radius inferred from the two angular energies.|Stationary records or echo|Bulk gap, links and speed|
|QFT|Occupied states block negative-band final levels. Test complete versus accessible spectral weight.|Transition spectroscopy|Thin spherical profile|
|Gauge and charge|Changing the partner flips an amplitude. Check it by interference. The original strong angle remains.|Phase reference|Charge and gauge action|
|Particles and masses|A fixed proton-scale shell gives a 436 MeV gap, relaxing it gives 352 MeV. Both miss the Delta test.|Energy calibration|Proton mass fixes scale|
|Quantum measurement|Weak line ratio 0.15308 versus 0.24063 for a scalar drive. Blind the implementation.|Driver and readout clock|Local couplings|
|Statistical mechanics|Energy comes from the drive. Measure recoil, heat and missing events. No arrow derived.|Preparation order|Apparatus geometry|
|Strong and nuclear|Strict thin membrane has zero pressure and D-term. Compare with the nonzero total lattice stress.|Scattering kinematics|Momentum transfer|

# LAW-0458 · Can rotational transitions generate gravity?

**Local tides excite internal modes. A shared deformation can turn two gapped responses into one massless wave and one massive wave.** This is a candidate mechanism for long-range response. It needs a precise cancellation, a universal matter coupling and tensor constraints before it describes gravity. The literal nucleon wall and a gravitational medium of those walls both fail.

[Rotational transitions, clocks and rulers](rotation.md) · [Generation and energy](network.md) · [Pressure and real data](data.md) · [Laboratory test](lab.md) · [Reviews and prior laws](review.md)

## One quantitative transfer

A spin-half level cannot have a diagonal quadrupole moment. A tide instead connects it to spin 3/2 **and** 5/2. At the equal gaps proposed in 0457, the first transition carries only 15.31% of the second's strength for a prescribed axisymmetric energy-weighted drive. A scalar potential with the same shape gives 24.06%. The second line is essential. These are weak-drive predictions for a fixed wall.

The stronger hypothesis lets the two transitions share a deformation h. A uniform change of h costs no energy once all amplitudes have adjusted. Let $d_i$ be the squared gaps and $u_i$ their positive response weights. In one coherent channel, eliminating the local oscillators gives the inverse response

$$
K(z)=z\sum_{i=2,3}\frac{u_i d_i}{z+d_i},\qquad z=k^2-(\omega+i0)^2.
$$

When the clamp opens the original two frequencies become zeros in the common response. A massless pole and an intermediate resonance appear. The squared gap of that resonance is $d_2d_3/\langle d\rangle_u$. Its strength relative to the massless pole is the weighted variance of the squared gaps divided by their squared mean. Both are determined once the couplings are specified.

![Predicted line ratios, common-response zeros and released modes](response.svg)

**Why this falls short of gravity.** Coupling only to the tidal field has two derivatives at each end and loses the Newtonian pole. A shared strain avoids that cancellation, but the massless pole disappears if the uniform static cost is changed. The stress of an isolated object requires a different conversion from a prescribed lapse. The response alone leaves five shear components. Supplying the linear Einstein and Fierz–Pauli structures produces tensor exchange conditionally. Matching G with a nonoverlapping population of the proposed walls would require radii of at most a few Planck lengths. The weak-background approximation then breaks down. No universal new force is established.

## What the data decide

The stationary single membrane places all outward pressure and inward tension at the same radius. They cancel locally, giving $D(0)=0$. Two fits to the same lattice calculation give −3.87 ± 0.97 and −3.35 ± 0.58. The [mass-only comparison](data.md) also rejects the wall on charge size, axial charge and the trial Delta identification. A minimal MIT bag predicts a negative D but fails other tests. Neither model earns an origin preference for spacetime by matching a static record.

**Laboratory proposal.** First measure two drive strengths on a programmable wave platform. Then release the common coordinate on an independently calibrated oscillator array. At a cyclic unit of 1 kHz and 1% residual inertia, direct and conserved-stress transfers predict **1119.71 versus 844.05 Hz**. The [test plan](lab.md) includes a calibrated gradient rival, finite pulse and loss checks, and prospective costs. An engineered spectrum tests the coupling rule. No bench run or direct gravitational detection is claimed.

**Emergence ledger.** Clock ratios and attenuation lengths are independently readable. Causal order, initial states, the propagation cone, $\hbar$ and a gradient scale remain inputs. A fixed-spacetime implementation, a timed graph or a relational description with identical records and matched priors gives Bayes factor one for time and one for distance in each row. The unequal structural scores of wall and bag compare matter laws. Optical gain and medium screening require independent tests by varying carrier power and density. Portfolio 15 supplied, 20 inclusive, one conditional and zero unconditional. No new measured constant derived. Manuscript held.

## Reproduction

[Decision record](gate.md) · [Review 971 addendum](addendum.md) · [457-law index](prior.tsv) and [builder](prior.py) · [Agent B handoff](../../LAW-0458-handoff.md)

[Angular solver](angular.py) and [outputs](angular.log) · [Network](release.py) and [values](release.log) · [Pressure and evidence](gravity.py) and [scores](gravity.log) · [Lee input](lee.tsv) · [Pulse and power](bench.py) and [results](bench.log) · [Figure generator](plot.py)

[Lean](Work.lean) · [26 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51467441759) · [Z3](solver.py) · [22 exclusions and seven witnesses](solver.log)

[Archive](../../archives/LAW-0458.zip) · [Checksum](../../archives/LAW-0458.sha256) · [Clean replay](../../archives/LAW-0458-clean.log) · [Manifest](MANIFEST.sha256) · [Dependencies](requirements.txt) · [Verification](verify.sh)

Use Python 3.12 on Linux with a virtual environment. In the extracted directory run **python -m pip install --no-deps -r requirements.txt**, then **bash verify.sh --skip-lean**. Use **bash verify.sh** for a full replay with Lean and Mathlib v4.19.0 available. Numerical tokens allow relative 0.000003 or absolute 1e−90. Figure, solver labels, checksums and proof output compare exactly. Cross-study links and the prior screen need the full repository.

**Next falsifier.** Can a wall of finite thickness derive its internal stress and the zero-cost uniform deformation from the same conserved microscopic action? Predict the D-term and the released resonance before fitting either.
