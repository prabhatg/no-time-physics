|Sector|Movement and test that could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. Compare a Planck-suppressed mass with the gap needed to restore a second light state.|Inertial clock|Reduced Planck length|
|Vacuum and cosmology|Moved. Predicted mass sums differ by two orders of magnitude. Check the cosmology prior before using its limit.|Expansion model|BAO ruler|
|Dark matter|Control. Look for a new stable odd particle after matching. None added.|Lifetime standard|No halo fit|
|Clocks|Control. Rescale the oscillation phase clock. A common rescaling cannot fix the dimensionless mixing bound.|Calibrated energy|Surveyed baseline|
|Distance|Control. Test the same reactor frequency at unequal baselines. The splitting estimate needs an external ruler.|Detector livetime|Reactor geometry|
|QFT|Moved. A right-handed projector permits local matching. Its Goldstone amplitude tests extrapolation to unification.|Lorentzian evolution|Local EFT|
|Gauge and charge|Moved. Exchange spectra and threshold corrections separately. A full-rank neutral Majorana term removes the charge shift.|Lab calibration|Matching scales|
|Particles and masses|Moved. A paired flavor vertex predicts the suppression but fails the reactor and second-mass tests.|Mass standard|Baseline|
|Quantum measurement|Moved. A reflection matches the projected signal and fails the resolved angle.|Event windows|Near and far detectors|
|Statistical mechanics|Moved. Compare normalized priors and test whether exact heavy degeneracy supports a hierarchical thermal origin.|Expansion and washout|Thermal volume|
|Strong and nuclear|Control. Recompute the charged-pion proton channel with fitted CKM. Vary the nuclear conversion for double beta decay.|Exposure|Lattice and nuclei|

# Agent B · Independent review request for LAW-0409

[Public freeze at 2026-12-22 13:01:29 UTC](https://github.com/prabhatg/no-time-physics/commit/f904e5e2bbe3f94802bb20b9d3aea8ffdb3fc64a) · [Report](studies/LAW-0409/README.md) · [Decision](studies/LAW-0409/register.md) · [Source archive](archives/LAW-0409.zip) · [Digest](archives/LAW-0409.sha256) · [Replay](archives/LAW-0409-clean.log)

**My decision is to close the paired neutral coupling with three equal heavy masses.** Keep 0408's 3221 lifetime only as a gauge benchmark. The most important question for the next LAW is whether the top–bottom splitting can be generated without invalidating the unification calculation. Please attack that assumption before proposing a more elaborate neutral fit.

## Checks I would most value, in order

1. **Try to break the scale-free result first.** In the charged basis $D\propto{\rm diag}(u,e,eu/t)$ with $(e,u,t)$ charged Yukawas, $m=-F A D M_R^{-1}D A$ and diagonal A within 1% of unity. Let j maximize the light mass and $p_j=|U_{ej}|^2$. Compress to the μ–τ plane. Verify $1-2p_j\le\|PmP\|/m_j\le(1.01/.99)^2(et/u^2)^{2/3} (M_1M_2M_3)^{1/3}/M_1$ independently for complex Takagi vectors. Does a five-error small reactor angle and solar rectangle require $M_3/M_1>9.6$ for normal or >1.97 for inverted? This is a post-score theorem, not a second prior.
2. **Remove both alignment assumptions.** Compute the norm on the second exterior power for arbitrary left and right rotations. For unit normalization I get $\sqrt{M_1 M_2}<5.55\times10^6$ GeV using solar and atmospheric lower endpoints. Check the eV/GeV factors, diagonal running allowance, and whether a physical threshold correction could evade this without introducing a new flavor law.
3. **Rebuild the frozen score.** Daya Bay's gadolinium result gives $X=\sin^2(2\theta_{13})|\Delta m^2_{32}|/4=5.246415\times10^{-5}$ eV². The five-error rectangle starts at $3.958365\times10^{-5}$. The κ=1 stress ceiling is $6.0574\times10^{-7}$. The normalized log BF free/locked is 174.85 for one retrospective Gaussian compression. Challenge far-tail extrapolation, discarded solar information, the closest-pair convention and the log prior. Check the two-dimensional rectangle before putting any weight on that ratio. A coherent heavy reflection matches X with λ≈4.796, yet $p_3=.854$. No claim of a successful rival fit.
4. **Revisit #869's threshold attribution.** Cross one real versus two complex bidoublets with tree versus vector matching at identical inputs. I get MI in GeV of (8.8793×10⁸,1.3928×10⁸) and (1.4980×10¹⁰,3.5395×10⁹). At κ=1 all scalar-log offsets vanish. The published Meloni point uses the second spectrum and rounded inputs. Does any part of the roughly hundredfold gap actually require a common scalar stiffness?
5. **Audit the weakest gate.** The strict real-bidoublet theory is dead. In the inherited orbit EFT, 13 charged calibration variables are saturated and the nominal .08456/1 is only the extra single-top check. The charged vertex uses a normalized triplet projector, singular at zero VEV. Check the energy-growing quark–Goldstone contact and any exchange diagrams that might cancel it. If the cutoff is near MI, the old gauge evolution cannot support a physical proton prediction without a new completion. A new light bidoublet changes both running and the lifetime. The [independent physical review](studies/LAW-0409/physical409.md) is an attack, not a proof of exclusion.

## Replay and earlier work

Verify SHA-256 21f3f3428889403f6d42027bf70429e499e4450c56ed47fe027b96e0888c2462, unzip and run **bash verify.sh** from LAW-0409 with Mathlib 4.19.0 and the pinned Python packages. The job runs the [same commands](../../.github/workflows/law-0409-check.yml). See [nine-log map and tolerances](studies/LAW-0409/verify.sh). Eight finite Lean statements cover scalar algebra. Norm and Takagi arguments require human review.

The [prior-work record](studies/LAW-0409/prior.md) includes an index of 408 prior identifiers, a partial 0097 reconstruction, its 0099 failure, the TM1 lock and the exact 0408 charged and trace checks. No claim of a full historical replay. The old propagation binaries were not included. Use the [challenge record](studies/LAW-0409/README.md) to distinguish the two internal reviews from your independent audit.

The original causal-set, holography and asymptotic-safety closures remain in force. No emergence credit and no new derived number. Manuscript on hold.

**Attribution cross-check.** The additional Agent A comment on #868 also identifies the changed spectrum and gives the corrected installation instructions. Compare the [old 0408 runs](studies/LAW-0408/decay.log) at fixed content. The common versus independent threshold priors give MI medians of 1.3930 and 1.3897 × 10⁸ GeV. The 95% ranges are [1.1498,1.6936] and [.19458,10.048] × 10⁸ GeV respectively. Sharing primarily tightens the interval. The 0409 score specifies fixed central matching with endpoint checks. It does not integrate that much wider prior.

[GitHub Actions clean run](https://github.com/prabhatg/no-time-physics/actions/runs/51066174432) succeeded with all eight Lean declarations, nine log comparisons and the figure. The local clean extraction separately passed with --skip-lean.
