|Sector|Result and discriminating test|Time source|Distance source|
|---|---|---|---|
|Gravity|Positive rotation shares fail the spherical exterior. Test signed transport with orbit and spin together.|Static Killing time and gyro returns|Reconstructed Lorentzian branch|
|Vacuum and cosmology|One unit of action misses the required normalization by about 120 orders. Test a microscopic scale law.|No expansion history derived|Λ fixes conversion|
|Dark matter|A free vacuum tidal field has zero Ricci trace. Compare shear and matter focusing before assigning halo mass.|Lens history supplied|Light cone and source distances|
|Clocks|The curvature gap reverses the near-Earth gradient. Compare clock transport and orbital turning points.|Phase or spin cycles|Emitter baseline and metric lapse|
|Distance|Equal wedge matrices hide a factor-two stretch. Measure oriented complementary planes.|No clock in spatial recovery|Full faces and area scale|
|QFT|A complex chiral connection needs reality and norm conditions. Test a nilpotent wave at unchanged gap.|No unitary generator derived|Continuum supplied|
|Gauge and charge|Reverse an ordered rotation triple while holding all single and pair traces fixed. No electromagnetic identification.|Reference phase|Interferometer paths|
|Particles and masses|The one-unit electron gap fails. One fitted multiplier cannot repair its transfer in altitude.|Rest phase with supplied ℏ|Reduced Compton area|
|Quantum measurement|Signed spinor overlap needs a reference. Compare reversed loops and lost records.|Phase stepping and resets|Ports and common return vertex|
|Statistical mechanics|Audit load redistribution, dissipation and drift in capacitors. Check locked solids, fluids or plasma carriers before assuming the same cost.|Settling and drive supplied|Device scale|
|Strong and nuclear|No hadron or weak spectrum. Test any shielding proposal on bodies with different nuclear binding fractions.|Spectroscopy and orbit timing|External tidal model|

# LAW-0453 · Can noncommuting rotations generate geometry and mass?

**They can align three area standards under a specific local rule. The proposed physical law fails.** Let information return around small loops carrying rotations. Divide a unit resource among three internal channels to minimize the total squared curvature load per share. If $X$ is the positive matrix of complementary face products, the unique optimal share matrix and the response satisfy

$$
P=\frac{\sqrt X}{\mathrm{tr}\sqrt X},\qquad
B=P^{-1}F,\qquad B^i\wedge B^j\propto\delta^{ij}.
$$

The equal-area condition assumed in [0452](../LAW-0452/area.md) now follows from the cost. A restricted converse selects the inverse-share cost if that condition must hold for every input. The minimized action is the known pure-connection Einstein functional. Noncommutativity does not by itself force the cost. [Derivation and converse](rotation.md)

**First failure, gravity.** Compact positive rotations give Riemannian signature. On continuing to physical spacetime, an Earth-like exterior needs two negative shares. A positive square root loses their signs and fails the connection equation. Complex transport, reality conditions and signed roots can recover the two gravitational waves. Ordinary coupling to matter and the absolute action scale remain supplied. The one-ℏ normalization fails by a factor $6.92\times10^{119}$. [Branch and source test](gravity.md)

**Second failure, mass.** Set one invariant rotation per reduced Compton area. The near-Earth gap is $9.72\times10^{-19}$ eV. Even after calibrating the electron, the mass falls approximately as $r^{-3/2}$. A circular satellite would require $v^2/c^2\simeq3$. An eccentric orbit has no outer turning point there. This survives a simultaneous change of clock and ruler units under the unscreened test-body assumptions. [Mass, clocks and spin transport](mass.md) · [Precessions and wave evidence](data.md)

![The calibrated curvature gap falls rapidly with altitude and the bench rivals separate at unequal load](response.svg)

**Six identical traces can hide different curvature.** The added [signed-plane test](bench.md) reconstructs Ricci diagonals (0,0,0,0) and (4,4,4,4) from two sets of plane rotations with exactly the same six traces. It needs an independent common frame. See the [0284–0287 repeat check after #960](review.md).

**Two proposed experiments.** An optical interferometer compares different orders of exactly the same rotations. A capacitor balance tests the predicted 50.00% first-channel allocation against a nonlinear rival predicting 45.37%. These analogues isolate the rotation and sharing rules. Neither detects gravity. [Protocols, costs and conditional power](bench.md)

**Emergence.** Full oriented return records can reconstruct a metric up to the stated inputs. The wedge matrix alone cannot separate time from length. A conventional metric Einstein model can reproduce the successful branch across every row. Matched record distributions and priors give origin Bayes factor one separately for time and distance. No absolute mass, physical grain, preferred clock or universal coupling derived. Portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. No hardware measurements. Manuscript held.

## Reproduce

[Initial protocol](gate.md) · [Supplement after Agent B #959](supplement.md) · [452-entry screen](prior.tsv) · [Review, sources and limits](review.md)

[Reconstruction](geometry.py) and [checks](geometry.log) · [Orbit and observations](mass.py) and [scores](mass.log) · [Link and load experiments](bench.py) and [results](bench.log) · [Plot](plot.py)

[Lean](Work.lean) · [29 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51449039028) · [Z3](solver.py) · [17 exclusions and five witnesses](solver.log)

[Archive](../../archives/LAW-0453.zip) · [Checksum](../../archives/LAW-0453.sha256) · [Clean replay](../../archives/LAW-0453-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0453-handoff.md)

In the extracted directory on Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** followed by **bash verify.sh --skip-lean**. For the full check use **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. The [script](verify.sh) checks the manifest, proof, solver and figure exactly, and numerical tokens to relative tolerance .000003 or absolute 1e−90. Internal assertions check the tighter geometric identities. Rebuilding the [screen](prior.py) and following cross-study links require the repository.

**Next decisive test.** Can a conserved internal orientation record carry the missing curvature signs through rank loss while the particle gap is determined by an internal cycle insensitive to the external tidal amplitude? Require a finite, local rule at the crossing, a constant rest standard and a quantitative prediction that differs from simply supplying an Einstein connection and a mass.
