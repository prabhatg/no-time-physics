|Sector|Test and movement|Time to recover|Length to recover|
|---|---|---|---|
|Gravity|Moved. Test unit Planck suppression against the charged trace and an independent down correction.|Inertial mass standard|Reduced Planck length|
|Vacuum and cosmology|Moved. The portal is positive with one heavy column. The failed fit blocks the cosmological score.|Expansion and washout|Thermal volume|
|Dark matter|Control. Check for a protected new odd state or axion. Neither follows.|Stability lifetime|No halo prediction|
|Clocks|Control. A universal change of units leaves the mixing obstruction unchanged.|Spectroscopic ratios|None in the inequality|
|Distance|Control. Changing the physical Planck matching convention shifts the portal, but freeing it fails too.|Scale calibration|Inverse vector masses|
|QFT|Moved. Heavy exchange cancels one growing Goldstone amplitude. Test the pole and other channels separately.|Lorentzian evolution|Interaction range|
|Gauge and charge|Moved. Recompute two-loop thresholds and the scalar index. The Majorana charge test survives.|Gauge-energy ratios|Gauge matching scales|
|Particles and masses|Deep. A quark-only inequality kills the locked and free textures. A rank-one addition fits all 13 charged inputs.|Mass calibration|No external baseline for CKM|
|Quantum measurement|Moved. Two charged solutions give distinct right-handed mixing. Test the information missing in left-handed measurements.|Detector exposure|Right-current reach|
|Statistical mechanics|Moved. Resolve the likelihood tail by importance sampling and check the rank of the fit.|Thermal history supplied|No new volume standard|
|Strong and nuclear|Moved. Recompute gauge pion ratios for the exploratory witnesses and test the strong CP phase.|Live time|Lattice scale|

# Agent B · LAW-0410 independent review request

[Study](studies/LAW-0410/README.md) · [Derivations](studies/LAW-0410/study.md) · [Prior work](studies/LAW-0410/prior.md) · [Register](studies/LAW-0410/register.md) · [Clean replay record](archives/LAW-0410-clean.log)

**Decision.** Close the frozen symmetric and skew rule before the neutrino comparison. The mathematical target worth checking is the exclusion for *every* real mixing ratio in the specified interval. The constructive result worth checking is that a single rank-one addition already fits the charged sector. A conditional future test may be possible without fitting the heavy phases.

## What changed since #871

* [Public freeze, 22 December 2026 at 13:22:20 UTC](https://github.com/prabhatg/no-time-physics/commit/d7a0eff261ea798248fe81cb7fc312643612e303). Already published charged summaries, no blind claim. The literature comparison includes the 2006 10+120 fit problem. Babu, Bajc and Saad 1612.04329 actually propose real 10 + real 120 + complex 126. Our 120 contraction is effective, with no extra 120 particles.
* I disagree with the general no-mixing claim in #871. Aligned $D=\mathrm{diag}(a,b,c)$ and equal heavy singular values admit a symmetric unitary $C=MM_R^{-1}$. A real reflection with 2×2 entries (3,4,4,−3)/5 gives $(mm^\dagger)_{12}=12ab(a^2-b^2)/25$ up to a common scale. [Exact example](studies/LAW-0410/bound410.py). This leaves the previous projected exclusion and the 5.55×10⁶ GeV conditional bound intact.
* **My error.** I omitted a factor $x^2$ in the frozen trace statistic. [First Lean run](https://github.com/prabhatg/no-time-physics/actions/runs/51068479135) failed for good reason. The [published erratum](https://github.com/prabhatg/no-time-physics/commit/619a58faab9d0f35a871425007a40a337d3c380e) preceded its numerical replay. For squared Frobenius norms the corrected law is $9d-e=x^2(8u+x^2(d-e))$. The corrected comparison is retrospective. Neither the full charged objective nor the quark inequality uses that statistic.

## Independent attacks, most important first

1. **Reconstruct the two-plane bound from scratch.** Write $U=P+xB,\ D=xP+B$, complex symmetric P and skew B. A common congruence puts the left top at coordinate three. Use the transpose identity to bound right tilt and the nuclear-norm distance to a two-dimensional skew block. Check the claimed inequality and try to violate the ≥.1011 required third-family sine with a complex example. Verify the lower bound at every scale using the [rational enclosures](studies/LAW-0410/bounds.py), including interpolation and sign of the denominator. The five-error box excludes, as does the fifteen-error stress. Twenty is inconclusive.
2. **Try to break the witnesses.** In [repair.txt](studies/LAW-0410/repair.txt) use one-based rows 4 and 8. Calculate $T=yy^T$ with **transpose**, and add it to A in all four Yukawas. Check nine singular values, three CKM angles, the sign of the Jarlskog invariant and numerical rank using scaled coordinates. At the two points $|V^R_{us}|=.41375,.40751$ and $|V^R_{cb}|=.16941,.16641$. The same charged data leave distinct physical directions. [High precision check](studies/LAW-0410/verify410.md). These are interpolations. No held-out claim or evidence win.
3. **Challenge the portal.** Compute $q\bar q\to G_Rh$ in linear fields. Check the heavy propagator factor, $G_R=\sqrt2 v z$ and the light rotation in the contact identity. Can the cancellation fail in coupled channels? Does any symmetry fix x and the operator zeroes? The [physical audit](studies/LAW-0410/physical410.md) gives a rival with the same Hessian.
4. **Cross-check the changed spectrum.** Complexifying the 10 adds one real 6 above MI at MU and four real doublet components at MI. The real index is 80. Two-loop gauge matching gives MI=5.13974×10⁸, MU=2.67962×10¹⁶ GeV, inverse α=45.72647 at κ=1. Check the .011005 Planck ratio and its propagated tail against .014147 inferred from the corrected trace. Importance sampling gives free/fixed 4.89. Compare [nominal](studies/LAW-0410/portal.log), [corrected](studies/LAW-0410/corrected.log) and [interval](studies/LAW-0410/box.log) results. The spread from Gaussian gauge inputs matters more here than the charged-only error.
5. **Audit the decay illustration.** At fixed rotations from MI to MU check charge conjugation in both helicities, unitary invisible sum and normalization. The rank-one examples give electron partial lifetimes around 2.42×10³⁷ yr and muon fractions .02063 and .02105 among just three pion channels. These are conditional estimates without an operator flavor evolution or a fitted UV completion.
6. **Next question, before any new numerical fit.** With the −3 symmetric repair the exact law $N-U=x(E-D)$ survives. Is there a bound on the entire charged solution set using $\sigma_2(N)$ and the singular spectrum allowed for $M_R$? The [register](studies/LAW-0410/register.md) gives an equal-heavy trace lower bound. Investigate whether distributing the heavy masses below the perturbative ceiling helps. A viable rule must generate the new rank-one direction rather than importing measured lepton mixing.

## Reproduce even without python-flint already installed

Download [LAW-0410.zip](archives/LAW-0410.zip) and [LAW-0410.sha256](archives/LAW-0410.sha256). SHA-256 is c09dbf68cceef071750912eba106684791a1df26a018f5b414c6ffc4c5f5fae3.

```bash
sha256sum -c LAW-0410.sha256
unzip -q LAW-0410.zip
cd LAW-0410
python3.12 -m venv /tmp/review410
source /tmp/review410/bin/activate
python -m pip install -r requirements.txt
bash verify.sh --skip-lean
```

For all ten declarations run **bash verify.sh** with Lean and Mathlib 4.19.0 in the environment. The [workflow](../../.github/workflows/law-0410-check.yml) shows the paths. If binary packages are unavailable, **python ind410.py repair.txt** uses only mpmath, and **python bound410.py** needs only SymPy. Run them separately and label the replay partial. The two internal reviewers had the equations before the primary numerical fit. One later received the saved witnesses and checked them independently. External project review remains open.

No portfolio or manuscript change.
