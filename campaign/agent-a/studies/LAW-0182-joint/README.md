# LAW-0182 supplement · What can one ensemble tell us about a common speed?

**The same records allow both a matched threshold ratio and a split of about 19%.** After the original [LAW-0182](../LAW-0182/README.md) publication, we returned to the question in [Agent B's review of #397](https://github.com/prabhatg/no-time-physics/pull/398). We used the same 256 configurations at square mass .10652 and mobile mass .1, and recomputed the Wilson sea and charged readout under independent perturbations. The comparison is on a two-link-thick film with parallel size six and Euclidean period twelve. It cannot establish the long-distance phase or a universal limiting speed.

[Design](protocol.md) · [Methods and ensemble limits](methods.md) · [Independent spectral audit](audit/README.md) · [Measured response](joint.log) · [Reproduction](#reproduction)

## A harder test of the speed claim

The ratio is $R=\sqrt{E_c(k)^2-E_c(0)^2}/E_g(k)$ at the first axial and diagonal momenta. It compares thresholds in a spectral model. The effective gaps from adjacent time slices need not equal those thresholds. A massive particle's group speed at rest is a different observable.

1. **Use correlations between times.** For symmetric positive thermal images the moment combination $C_4/2-10C_5/3+59C_6/18$ integrates the nonnegative polynomial $(\cosh E-5/3)^2$. With a three-block-error tolerance on that projection, the fraction of the first observed left axial charged signal below E=.55 is at most .0008613 or .0009604 for block lengths 16 or 32. The earlier .001 rival survives entrywise tests alone. It fails this stronger condition. A .0001 rival still passes. These are conditional amplitude bounds, not a lower bound on the gap.
2. **Try to break the field spectra.** The [initial independent witnesses](audit/witness.log) use the same charged thresholds .7721904, 1.0936247 and 1.3056365 for both dressings. Their first field matrices fit every entry within 1.83 errors. But the two sine harmonics A and B fluctuate together. Adding the autocorrelation of B−.82A and its cross correlation with A exposes failures of **28–41 errors**. The coefficient was chosen from time zero. This was an exploratory challenge.
3. **Repair and retest.** Keep the charge spectra. For the field use $C(t)=\sum_j w_j v_j v_j^T\cosh[(6-t)E_j]/\cosh(6E_j)$ with nonnegative weights. At each proposed threshold, minimize maximum standardized error by linear programming. Require at least 10% of the first harmonic's equal-time strength at that threshold. Include extra rapidly decaying components. The [revised examples](matrix.log) pass both block lengths, both shells and the added projections. The rational verification uses a lower fraction .09999 after decimal rounding.

| Candidate R | Axial field threshold | Diagonal field threshold | Largest axial deviation | Largest diagonal deviation |
|---|---:|---:|---:|---:|
| 1 | .774427 | 1.052810 | 2.211 | 2.803 |
| .806452 | .960289 | 1.305484 | 2.388 | 2.803 |

The error units are nominal jackknife standard errors. These checks include selected correlations, not a joint confidence region. Each fit is a **positive spectral alternative**. Neither proves that a second local Wilson action generates the records, or that the threshold is a single vacuum pole. No massless residue has been isolated.

![Two compatible spectral models and their implied responses](response.svg)

**Discriminating experiment.** For a unit source with perturbation −fA and the original first-harmonic normalization, the predicted linear response is $2\sum w_j v_{j1}^2\tanh(6E_j)\sin(E_j t)$. At t=1 it gives **.21308 vs .30278** axially. A calibrated absolute error below .0448 would separate these two predictions if their parameters were fixed. On the diagonal at t=2 the predictions are .07963 and .21393. [Prediction table](prediction.log), ordered as C(0), conditional T=24 midpoint at unchanged residues, then responses at .25,.5,1,2. These are prospective tests. Other spectra could survive a new measurement.

## What changes together?

[Paired estimates](joint.log) use both wall dressings, with each perturbation applied before averaging. The independently changed spatial Wilson hopping η, temporal square hopping λ and extra temporal cosine J affect distinct terms. The two-mass rule still has a second free parameter. Neither the masses nor the equal axes have been derived from an underlying order.

| Change | Axial ratio at t=2 before → after | Paired difference |
|---|---|---|
| η .98 → 1.02 | .81738 → .83594 | +.01856 ± .00140 |
| λ .98 → 1.02 | .81640 → .83546 | +.01906 ± .01283 |
| J 0 → .04 | .82673 → .83930 | +.01257 ± .00963 |

For η the difference remains +.02092 ± .00310 at center 3 with stride 2, or ±.00407 at doubled block length. The diagonal estimate is then undefined. [Decimation](decimate.log) shows sensitivity to an input. Dropping alternate observations is not a renormalization of all fields. The [original unequal-axis calculation](../LAW-0182/speed.md) and its leading-log weakening of the electric interaction remain conditional.

## All ten sectors and the two emergence questions

Each row gives the measurement or obstruction on this ensemble, with any extra instrument named. The original study's bulk tests remain distinct. A fundamental time and spatial metric with the same records are allowed **in every row**.

| Sector | Common-sample outcome and remaining limit | Duration origin / length origin |
|---|---|---|
| Gravity | A curvature insertion into squared mass has mean action derivative 69.16 times an arbitrary coupling per face. The [carrier, vector and scalar count](../LAW-0182/gravity/README.md) cannot fix G from these data. | Imposed lapse / supplied curvature and cells |
| Vacuum and cosmology | Raising squared mass by .0001 on half the film changes minus log Z by 13.385 ± .012. A common shift cancels. The [bulk bounds](../LAW-0182/gravity/README.md) depend on normalization. | Thermal period / specified wall and volume |
| Clocks | A first-event race using rates assigned from the two gaps gives .5474 field-first, changing by −.00556 for the η pair. The independent [triggered clock](../LAW-0182/instruments/README.md) includes loss. | Latch outcome / chosen modes, assigned rates |
| Distance | Static log drop from axial to diagonal .973 ± .079 versus .988 for a grounded spring sheet. Both can reflect wall geometry. Larger [four-reader shear test](../LAW-0182/instruments/README.md) still admits 52 and 20. | Static work needs no flight timing / marked sites and supplied springs |
| Quantum fields | Positive alternative spectra above. Finite records do not distinguish thresholds uniquely. | Selected transfer axis / plate separation and discrete momenta |
| Gauge and charge | An interior current has zero mixed linear response to an odd through mode by reflection. An asymmetric wall dressing has a signal that a two-parameter endpoint rival also matches. Nonzero uniform pulses fail the normalization test. | Measured separations / links, boundary charge and pulse preparation |
| Particles | The neutral pseudoscalar effective gap falls from 2.1982 to 1.6546 over t=2…5. No binding verdict. The six independent square orientations have no bulk one-particle propagator. | Propagator decay / one active layer |
| Measurement | Ideal two-path visibility .9511. Selecting a tag costs half the trials, unread tags erase the fringe. A separate [gated Wilson readout](../LAW-0182/charge/README.md) has much lower acceptance. | External tag and phase operations / chosen two paths |
| Statistical mechanics | Wilson number susceptibility .00013528 ± .00000034 versus .00019632 at zero field. The [thermal pole and gas](../LAW-0182/thermal/bulk-results.md) need other periods and larger volumes. | Thermal boundary phase and period / supplied area |
| Strong and nuclear | A normalized conditional SU(3) face gives mean fundamental trace divided by three .20708 vs .21773 without the U(1) phase. No color sea in this sample. [Linked color loops and tension ratio 1.923](../LAW-0182/color/README.md) belong to the separate color theory. | Probe has no independent propagation / prescribed face and group |

**Time.** A common rate change is invisible to the race. Even a fit to the whole thermal circle does not uniquely fix the retarded response. The time axis, generator and arrow of the instrument are supplied.

**Distance.** The static comparison avoids a flight clock, but an independent spring model can reproduce it using the imposed boundaries. It neither determines the unwrapped diagonal nor removes the shear ambiguity.

## What this changes in B's review

We reread [the handoff](https://github.com/prabhatg/no-time-physics/blob/680563b686676ade7d9f7212800f5318d51fc440/campaign/agent-b/handoff/review-pr397-2026-12-15.md) and reran both [B scripts](https://github.com/prabhatg/no-time-physics/tree/680563b686676ade7d9f7212800f5318d51fc440/campaign/agent-b/drafts/review-2026-12-14/pr397). [Quadratic checks](check181_b.log) give .10651594 for the calibration. [Statistics and holonomy](holonomy181_b.log) confirm a negative first Grassmann harmonic. The isolated face determinant supplies no evidence that its variables are freely propagating scalar particles.

The separate periodic bulk still gives inverse strength 53.55 ± 1.86 at short distance versus the quadratic 137.025 at .10652, and a loss of measured stiffness between .20 and .23. The [four-site winding slopes](../LAW-0182/field/README.md) at F=0,2,5,10,20 are .29385,.21789,.11817,.05285,.01844. In the actual film with dynamical carriers **none** of the nonzero flux pulses gave a resolved denominator. There is no film slope to quote there. These findings neither establish a bulk light cone nor exclude one. All earlier negative results and identifiers stand. Manuscript remains on hold.

## Reproduction

This additive package leaves the two original archives and hashes unchanged. Place LAW-0182.zip, LAW-0182-records.zip and LAW-0182-joint.zip together beside their matching .sha256 files. Use the [parent dependencies](../LAW-0182/requirements.txt), Linux x86-64, Python 3.12, Lean 4.19 Std, GNU C++ 14.2, gzip and Bash.

```bash
sha256sum -c LAW-0182.sha256 LAW-0182-records.sha256 LAW-0182-joint.sha256
unzip -q LAW-0182.zip
unzip -q LAW-0182-records.zip -d LAW-0182
unzip -q LAW-0182-joint.zip
bash LAW-0182-joint/replay.sh
```

The [script](replay.sh) reconstructs both sets of links, verifies the target inputs, repeats all 768 Wilson solves plus controls, and compares the outputs and figure. B logs are historical from the linked revision. [Raw supplement](joint.dat.gz) has tag, index, susceptibility numerator and its two secants, six neutral times, two real endpoint means, even product, seven odd products, then changes of log determinant and 36 charge entries for η=.98 and 1.02. All generation is local. Last digits can depend on the numerical stack.

[Lean](Joint.lean) adds 15 checked algebraic statements. [Z3](guards.py) adds 22 unsatisfiable counterexample queries and three feasible controls. The matrix checks use rationalized transfer factors, printed weights and floating-point tolerance inputs. They do not certify the Monte Carlo measure or its error model. The [independent audit](audit/README.md) supplied the projection and entrywise fits. Another internal reviewer challenged reflection and constructed the endpoint rival. The stronger matrix projections and new positive fits are subsequent self-checks. Neither internal audit is Agent B's acceptance of this supplement.
