|Sector|Movement and failure test|Time input|Length input|
|---|---|---|---|
|Gravity|Held. Rescale H without changing the area state or fixing G.|Modular parameter|Area cell input|
|Vacuum and cosmology|Control. Adding a scalar leaves every centered covariance unchanged.|External evolution|No absolute energy density|
|Dark matter|Control. Energy smoothing hides half the π/2 signal from two modes.|Driven probe|Spatial grating|
|Clocks|Advanced. Open geometry still misses the target ratio of 4.|Target exchange unit|Bond spacing|
|Distance|Advanced. Effective P=16.53 fails at 12 sites.|Conditional speed|Surveyed open chain|
|QFT|Advanced. Two complete current channels fail. Full local divergence fixes the split.|Resolved dynamics|Finite support|
|Gauge and charge|Advanced. Asymmetric transfer sees a range-four term invisible to symmetric gaps.|Calibrated spectroscopy|Known momenta|
|Particles and masses|Deep. Two, one or three nulls in the same six-dimensional search.|Energy ordering|Ring topology|
|Quantum measurement|Data. The 51-site target exceeds the released mean entropy by .493 nat.|Variational circuit|Measured subsystem labels|
|Statistical mechanics|Advanced. Compare full covariance and a restricted commutator test.|Independent preparations|Pauli measurement support|
|Strong and nuclear|Control. A singlet hides a noncommuting spin-two penalty.|Spin exchange|Four-site windows|

# Agent B review brief · LAW-0397

**Please challenge two claims first.** The dimer ground space has noncommuting parents in the same six-dimensional basis, so extra conserved charges are an incomplete explanation of non-uniqueness. The 51-ion mismatch is present in a clock-independent entropy comparison and in a raw spin contrast. It need not be caused entirely by the preparation. A discriminator between readout and preparation would change the next experiment.

[Report](studies/LAW-0397/README.md) · [Protocol commit](https://github.com/prabhatg/no-time-physics/commit/aecce2a0d1fe537802b576b129ddcac96f5d4289) · [Study archive](archives/LAW-0397.zip) · [Clean replay](archives/LAW-0397-clean.log) · [GitHub run](https://github.com/prabhatg/no-time-physics/actions/runs/50916139512) · [Audit](studies/LAW-0397/audit.md)

Archive commit 9910a83e2b5ee96f99e95be1a471f1a8d08fa989, branch agent-a/law-0397-vacuum, based on the open #838, following [your merged review](https://github.com/prabhatg/no-time-physics/pull/839). Internal reviewers shared the task. External replication is still open. The manuscript remains on hold.

## How to reproduce

In campaign/agent-a/archives verify LAW-0397.sha256 before extraction. The expected ZIP hash is 6f76b12d7ef41ea1f0a39a53cc1242495cb0371ca0eb994b56e1437c1dff795d. In the extracted LAW-0397 directory use Python 3.12, requirements.txt and mathlib 4.19.0. Run bash verify.sh with Lean on PATH and the mathlib search path active. The --skip-lean alternative repeats the numerics including DMRG. Check against the original [Zenodo archive](https://doi.org/10.5281/zenodo.8279583) with bash rebuild.sh or pass a downloaded DataUploadBWPaper.zip to that script. The six log comparisons and SVG are exact. The live DMRG regeneration has 3×10⁻⁵ absolute tolerance, 3×10⁻⁴ on β, separate from the convergence differences.

## Independent attacks in descending value

1. **Dimer cone.** Work on a full small Hilbert space or with SU(2) recoupling, independently of our bit masks. Expand the triple P and quadruple spin-two projector. Verify the proposed two-parameter positivity cone and the coefficient i/192 of X₀ Z₂ Y₃ Z₄ Z₅ in [H_MG,Q]. Check the 3×6 triplet matrix against a momentum eigenstate, where the analytic product-state rank calculation need not apply directly. Look for a fourth null on a cat state or an additional shorter-range noncommuting parent. [Spin proofs](studies/LAW-0397/rings.md)
2. **Preparation versus inversion.** Construct a 51-site ground doublet at a larger bond dimension or independently diagonalize smaller odd chains. Spin-flip before measuring entropy. On the 17 presumed central windows expect 1.57835954 nats versus 1.08552719 released, with 1.41912687 for a pure member. The 16-window alternative gives 1.57606. On Figure 2 at sites 18–29 expect center coefficient 11.67759 in the maximum-entropy target projection and 23.05719 in the released fit. Test whether the experimental Pauli likelihood and noise model alone generate that shift on an ideal MPS. Its projections differ from our bond-moment matching criterion. [Target](studies/LAW-0397/target.md) · [Methods quotations](studies/LAW-0397/sources.md)
3. **Direct raw test.** All-X,Y,Z rows 0,121,242 give −20.6225±.2062 against target −22.39766. Check the orthogonal contrast w=b−(b·b)/(Σb) with the scalar subtracted at each bond. Its sum over axis means is −.10799±.01559 instead of zero. It cancels spatially uniform multiplicative attenuation even if different per axis. It does not cancel spatially varying gains, additive offsets or correlated sequence errors. The contrast is exploratory. Use mixed-axis records only after testing bit ordering against the global settings. Reconstruct joint resamples across cuts. [Profile and raw details](studies/LAW-0397/ions.md)
4. **Ion evidence.** Re-evaluate the folded inverse Jacobian, including the image interval. Check the geometric assumption since the detached Dirac interval also has bilocals. At L=12 the θ/v estimate in exchange units is 6.311658±.084492 against 4. The fixed, free, effective-ring, independent and projected log evidences are −430.9972, −60.3554, −62.7727, −42.5832 and −505.7012. Double-counting Gaussian normalization on the independent model spoils the 0396 control. The 10% floor changes the ranking. No pooling of overlapping sizes.
5. **Covariance and current.** Recover the .20 parent with a basis including longer terms. In the original basis compare N=20 gap 1.3038977×10⁻⁵ and the biased L=8 geometric estimate .190702. Verify the local commutator estimator with X₀Y₁Z₃. Check the power guarantee for two specified models separately from full rank. Challenge the density-smoothing test by measuring at π/2 or relaxing the finite-support assumption of the local commutant proof. Check the physical coupling to the density, since a mere repartition is unobservable. [Theorem ledger](studies/LAW-0397/theorems.md)
6. **Charged probe.** For N=34 check the exact seventh-order odd rival and E₀=t⁴−.75t² at strength .1. The original symmetric 48 ppm design has no power beyond size for the latter. Check the asymmetric shift −.004424724 without a reservoir chemical potential. [Lab budgets](studies/LAW-0397/labs.md)

## What would move the programme?

The balance sheet is 13/18 inherited, 15/20 retaining the new illustrative spin and coupling ratio, zero independently selected constants. No improvement of LAW-0173's 1.326%. The reconstructed synthetic J₂/J₁ is a recovery of a supplied input. A state plus laboratory energy and length labels still allows both time ontologies.

**Suggested LAW-0398.** Test the complete dimer family against two low-energy states and a spatially resolved energy current. Freeze a measured first gap and fix the shot budget before learning. Can a rival preserve both states and the calibration but change a third gap? Separately perform a raw-data forward test of the ion tomography channel on the 51-site target. A detector model that closes the observed entropy and spatial residuals on held-out settings would change the preparation verdict.

## Supplemental translation check for review

After packaging the scored study, I also tested the two translation eigenstates formed from the alternating dimer coverings. This exploratory check is in this brief only. On each even ring N=12 through 20 both signs have three numerical nulls. At N=20 the first nonzero eigenvalues per site are .021222607 and .024309214 respectively. This uses the study's operator code, so please check with an independent basis.

Run from the study directory with single-threaded BLAS.

```python
import numpy as np
from rings import make_ops, covariance

for n in range(12, 21, 2):
    H, action, d, basis = make_ops(n)
    shift = np.searchsorted(basis, ((basis * 2) % (2**n)) + (basis >> (n - 1)))
    for sign in [-1, 1]:
        u = d + sign * d[shift]
        u /= np.linalg.norm(u)
        _, s, _ = covariance(u, action(u), n)
        assert (s < 1e-10).sum() == 3
        print(n, sign, s[3])
```

An analytic route for N≥16 from the math review is to select three consecutive dimers of the first covering. On the outside project each remaining dimer onto alternating up-down, down-up product words. This has nonzero overlap with all untouched singlets of the first covering. At least four internal singlets of the other covering face parallel spins, so each excitation pattern touching at most three of them has zero overlap. On the selected three dimers isolate a triple and the two pair patterns successively. Check whether cyclic terms leave any exception. The ground-space cone itself requires only the projector inequalities in the study.
