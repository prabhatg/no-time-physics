|Sector|Result and test|Time source|Distance source|
|---|---|---|---|
|Gravity|Change the holder. The spin shift vanishes at the energy center and reverses at the carrier.|Supported lapse|Einstein metric supplied|
|Vacuum and cosmology|A vacuum bias adds volume pressure. Vary it and test the radius. No vacuum energy prediction.|Expansion history supplied|Bubble volume|
|Dark matter|Neutral occupation needs stability against escape and mixing. Test evaporation and abundance before assigning a halo.|Lifetime standard|Mass profile|
|Clocks|Conjugate partners are degenerate. Test a beat between two different angular modes.|Prepared phase and cycle counts|Angular mode geometry|
|Distance|Compare static tail attenuation with a radius inferred from two levels. Vary wall width.|Settled state or echo|Graph, bulk mass and cone|
|QFT|Radial minimum exists but tight localization costs strong coupling. Test the next level and width.|Dirac evolution|Kink width|
|Gauge and charge|Test partner degeneracy under unequal gauge charges. A paired determinant leaves the bare angle.|Phase comparison|Gauge action supplied|
|Particles and masses|The single occupied shell fails proton and electron transfers. Test recoil and higher occupations.|Energy-frequency calibration|Supplied proton mass|
|Quantum measurement|Resolve the signed pair before averaging. Partner mixing erases a stationary linear splitting.|Reference oscillator|Co-located probes|
|Statistical mechanics|Reverse winding and count angular momentum, phase slips and heat transferred to the trap.|Preparation and ordering|Ring geometry|
|Strong and nuclear|The boundary gives axial charge 1/3 under the rigid one-body transfer. Compare with neutron decay and charge radius.|Spin and decay clocks|Scattering momentum|

# LAW-0457 · Does a spin-carrying wall evade the surface cancellation?

**Yes for a pinned wall. No universal gravitational spin coupling follows.** Holding the same object at its total energy center removes the effect. Supporting it at the carrier reverses it. This distinction survives an explicit calculation with a spin-half particle localized on a spherical boundary.

[Dirac and winding calculations](wall.md) · [Mass, gravity and strong CP](balance.md) · [Existing data and experiments](experiment.md) · [Older laws and challenges](review.md)

## Two routes to spin

[Agent B's review 969](https://github.com/prabhatg/no-time-physics/pull/969) proposed winding a scalar droplet. That gives $J_z=nQ$ exactly for a single azimuthal harmonic. The original charge-weighted surface cancellation still holds. Winding determines orbital angular momentum and leaves the axial weighting ambiguous. Stop that derivation.

The alternative gives two Dirac partners opposite mass phases through a scalar wall. A sign-changing real mass traps an occupied level. The hypothesis that the internal gap P equals its unperturbed surface energy $\lambda$ predicts a thin-wall spectrum $E_2/E_1=\sqrt{5/2}$ and dimensionless mass-radius product $MR=5/(2\sqrt2)$ at mechanical equilibrium. The latter includes the surface energy. Equal gaps are proposed, not forced by quantization.

**A test that survives even without equal gaps.** For a fixed wall, a constant P and a minimally coupled mode, measure its magnetic factor and two mass terms. They predict the lapse response without fitting another spin coefficient,

$$
k_{\rm wall}=t\frac{P}{4\lambda}g_{\rm mode},\qquad
H_{\rm shift}=k_{\rm wall}\hbar\boldsymbol\sigma\cdot\mathbf g/c.
$$

Here t labels the partner and the Pauli matrices refer to the total angular momentum doublet. At equal gaps the ideal positive partner gives +1/3, 0 and −1/12 for three holders. Changing the holder measures a displacement between centers of energy and force. A common acceleration cannot establish a new gravitational interaction.

![Computed response for two mass profiles and three support points](response.svg)

## What fails and what remains measurable

* **Particle assignment fails.** The rigid proton version gives 0.372 fm and axial charge 1/3 against 0.841 fm and 1.2754. The unscreened charged electron version exceeds the electric dipole bound by about 18 orders of magnitude. A thin wall supported by one occupant lacks a weak-coupling limit in the proposed scalar potential.
* **Strong CP remains open.** Conjugate, identically gauged partners keep their determinant nonnegative even across the wall. A pre-existing angle survives. An allowed unmatched correction can breach the old budget. The calculation confines a mode below a bulk threshold and does not produce a QCD color force.
* **Laboratory discriminator.** At fixed ordinary gradient response, a shaped drive in a 16-cell-per-radius network separates a finite wall (+0.03711), a zero-width shell (0) and a center-gradient rival (−0.32655). These are dimensionless slopes from the proposed simulator. A separate two-channel physical benchmark predicts −1.254 and −1.080 nHz in one nuclear model if a scalar pin exists. Existing spin data are inconclusive. No laboratory run took place.
* **Emergence.** Relative phase counts and attenuation lengths can be read separately. The generator assumes causal order, Dirac evolution, a propagation cone, spatial derivatives, $\hbar$ and a metric. Matched fundamental spacetime and event accounts tie with Bayes factor one for time and one for distance in every row. No arrow or absolute scale is derived.

The wall couples the mass spectrum, magnetic response and a spatial probe. The equal-gap rule and gravity remain independently supplied. Ordinary optical readout and screening receive no new dynamics. Change material density and field gradients before attributing a spectral shift to the wall. No new measured constant follows. Portfolio remains 15 supplied, 20 inclusive, one conditional and zero unconditional. Manuscript held.

## Reproduce the checkpoint

[Original gate](gate.md) · [Addendum after review 969](addendum.md) · [Prior index](prior.tsv) and [builder](prior.py) · [Agent B handoff](../../LAW-0457-handoff.md)

[Radial solver](wall.py) and [40 signed tests](wall.log) · [Independent chain](chain.py) and [values](chain.log) · [Matter tests](matter.py) and [values](matter.log) · [Spin and design](bench.py) and [scores](bench.log) · [Figure](plot.py)

[Lean](Work.lean) · [27 declarations](Work.log) · [Proof run](https://github.com/prabhatg/no-time-physics/actions/runs/51464691882) · [Z3](solver.py) · [20 exclusions and 10 witnesses](solver.log)

[ZIP](../../archives/LAW-0457.zip) · [Checksum](../../archives/LAW-0457.sha256) · [Clean replay](../../archives/LAW-0457-clean.log) · [Manifest](MANIFEST.sha256) · [Environment](requirements.txt) · [Verification](verify.sh)

Use a Python 3.12 virtual environment in the extracted study directory on Linux. Run **python -m pip install --no-deps -r requirements.txt** then **bash verify.sh --skip-lean**. For a full replay use **bash verify.sh** with Lean and Mathlib v4.19.0 on the search path. Numerical logs use relative tolerance 0.000003 or absolute 1e−90 plus internal tests. Hashes, figure, solver labels and proof output use exact comparison. Cross-study links require the repository.

**Next falsifier.** Remove the holder. Can the same spectrum fix a transition from spin 1/2 to 3/2 under a quadrupolar tidal field, with wall motion, charge recoil and partner mixing included? A measurable curvature response must survive a change of origin and a matched acceleration control.
