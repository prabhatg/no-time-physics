|Sector|Prediction or failure test|Time source|Distance source|
|---|---|---|---|
|Gravity|Affine loops give vector shear and contact dilation. Test the current term in the independent area action.|Acoustic periods or metric lapse|Reference solid or aligned areas|
|Vacuum and cosmology|Zero pressure at relaxed length leaves positive density. Test expansion against vacuum pressure. The volume coefficient is free.|No expansion clock derived|Reference volume or coframe|
|Dark matter|Free windings carry mass. Require halo lensing and a stable population before assigning dark matter.|Population history supplied|Metric or host medium|
|Clocks|Rescale time planes and compare a radial clock to a propagating pulse.|Turns and supplied limiting speed|Marked path or loop|
|Distance|A spatial area triple fixes a diagonal ruler. Test a held-out complementary product.|No timing needed for that ruler|Area conversion and alignment supplied|
|QFT|A continuous Lorentz group cannot permute exact discrete counts nontrivially. Test positive-norm collective modes.|No quantum generator derived|Coarse continuum assumed|
|Gauge and charge|Swap charge and winding, then reverse current. Measure dipole and force separately.|Phase reference|Probe geometry|
|Particles and masses|Old lepton ceilings remain. Test shape splitting and a microscopic rigidity coefficient.|Fixed-charge excitation|Tension and core regulator|
|Quantum measurement|Compare an unwrapped phase record with a return count. Test phase slips and loss.|Prepared reference and reset|Detector ports supplied|
|Statistical mechanics|Measure slip and shear softening in a solid or fluid of loops. Test electromagnetic screening before plasma transfer.|Relaxation and drive supplied|Mesh or correlation length|
|Strong and nuclear|Test whether nuclear binding falls with total energy. No baryon spectrum, color or weak dynamics derived.|Capture spectroscopy|Matter metric or laboratory ruler|

# LAW-0452 · Can collective deformation of circulating information generate gravity?

**Reject the proposed elastic origin of gravity.** A medium of loops with relaxed phase density predicts two linked laboratory readings. Its shear modes have the wrong polarization and two separated isotropic size defects have no long-range attraction. Merely counting two transverse waves would have given a false positive.

At fixed charge and winding the length energy is proportional to $L/L_*+L_*/L$. Under affine deformation, each loop stores the square of its **average** stretch. That gives a longitudinal-to-transverse speed ratio and the normalized displacement flux from a calibrated local change in preferred size,

$$
c_L/c_T=\sqrt8,\qquad
\frac{\mu_s}{p}\oint u\cdot dS=1/8 .
$$

A model that stores energy segment by segment gives $\sqrt3$ and $1/3$. The 96-cell calculation gives **2.82843 and .125020** for relaxed loops. [Elastic derivation](elastic.md) · [Proposed experiments](lab.md)

![Wave speeds and static flux in two elasticity models alongside a wire shape discriminator](response.svg)

**A second result concerns geometry itself.** Six conserved area currents can reconstruct local time and distance if they fit one common frame. Independent conserved labels then force the reconstructed geometry to be locally flat. Transporting the labels between neighboring loops permits curvature. With an additional area–curvature action this recovers Einstein gravity. The action, alignment and internal Lorentz structure are supplied. [Geometry, tensor exchange and equal-mass comparison](area.md)

**What the tensor theory predicts for matter.** A balanced circle has the weakest static gravitational binding among smooth embedded loops of its length in the thin-core limit. Two distinct deformations with two waves around the ring have the same coefficient $16/3$. A local rigidity term reverses the sign while passing all circular calibrations. Conservation of angular momentum matters for actual motion. [Bound and spectrum](shape.md)

**What remains unresolved.** The area theory ties GR on the matched data. The elastic medium fails before Newton calibration. Neither derives a particle hierarchy, a grain length, an origin of the time direction or the universal coupling. A fixed-background elastic field reproduces the material readings. A standard metric theory reproduces the geometric readings. With matched priors the separate origin Bayes factors for time and distance are one in every row. [Observations](data.md) · [Prior laws and challenge ledger](review.md)

All results here are calculations or reanalyses. No hardware run. No new fundamental number. The inherited portfolio stays at 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce

[Initial protocol](gate.md) · [Supplement after #957](elastic-gate.md) · [451-entry screen](prior.tsv) · [Elasticity](elastic.py) and [values](elastic.log) · [Transport](geometry.py) and [checks](geometry.log) · [Shapes](rings.py) and [quadrature](rings.log) · [Figure](plot.py)

[Lean](Work.lean) · [26 declarations](Work.log) · [Kernel run](https://github.com/prabhatg/no-time-physics/actions/runs/51441475175) · [Z3](solver.py) · [16 exclusions and five witnesses](solver.log)

[ZIP](../../archives/LAW-0452.zip) · [SHA-256](../../archives/LAW-0452.sha256) · [Clean replay](../../archives/LAW-0452-clean.log) · [Manifest](MANIFEST.sha256) · [Agent B handoff](../../LAW-0452-handoff.md)

In the extracted directory on Linux with Python 3.12 run **python -m pip install --no-deps -r requirements.txt** followed by **bash verify.sh --skip-lean**. For a full check run **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. The [script](verify.sh) compares hashes, solver, proof and plot exactly, numerical outputs to relative .000003 or absolute 1e−90, plus internal assertions. Rebuilding the [ledger](prior.py) and following cross-study links require the source tree.

**Next falsifier.** Can local exchanges of area labels enforce complementary-area equality while allowing nontrivial holonomy? Require a massless two-polarization pole and an unscreened static force from the same microscopic rule before identifying it with the Palatini action. Reject a rule that merely enforces ordinary closure.
