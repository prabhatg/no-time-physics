# A lower electric coupling reduces both the force and the binding

**Certified under the finite reduction.** [Agent B’s review #449](https://github.com/prabhatg/no-time-physics/pull/449) identifies a real incompatibility if the original and hierarchy couplings are both treated as the same physical charge. With the hierarchy value and the original interaction cost held fixed, the extended calculation retains only **4.49% of the old shallow gap** on 10×26. The width and all motion scores pass 1% at the new mass. The original static strength and rest binding fail. Recalibrating the contact can restore the shallow mass by input.

[Freeze](plan.md) · [Lean](Check.lean) · [Z3](exact.py) · [Transfer](transfer.py) · [All rows](transfer.log) · [Resolution](resolution.log)

## Which calibration survives?

The test accepts q*=4π/137.036=.091701236… from the three-family illustrative calibration as a conditional input. It does not derive a long-distance Coulomb charge in a theory of massive vectors. Assume the light hierarchy affects this test through q* only. The two screened mediators, with masses .5 and 1 in unit fermion mass units, have squared amplitude weights 1 and 1/16. Keep these unchanged. The value D(0)=65/16 belongs to the propagator stripped of the charge. The physical zero-transfer current coefficient is q D(0).

| Quantity | Original | Common coupling |
|---|---:|---:|
| q | .49969810 | .09170124 |
| q D(0) | 2.03002355 | .37253627 |
| Ratio of interaction coefficients | 1 | .18351328 |

At fixed spectral shape the massive static potential, force and minimal two-current stress insertion scale by that same factor. Any spectrum with squared masses at least .25 and total weight ≤17/16 has D(0)≤17/4. Thus even the largest permitted common-coupling static coefficient .38973026 misses the old target by far more than 1%. Changing a pole weight to absorb the charge discrepancy would require revisiting the budget.

## Freeze the contact before changing the charge

Use the [sibling pair model](../pair/README.md) and its signed resolvent B. The prior case is LAW-0206 radial production matching with vacuum polarization. The extended case adds the equal-shell Pauli vertex and the LAW-0207 constant threshold crossed kernel. For each set of matrices, write s=q*/q₀. Reuse the first-order matrix V, the total retained fourth-order kernel W and the projected first-order source g₁ computed at q₀. Evaluate H=D+sV+s²W and source g=f+s g₁. The same factor enters the covariant on-shell one-body renormalization, leaving the charge mass fixed. All loop coefficients used here come from the same two propagator poles. The local two-vector amplitude is proportional to q*, including the mixed mode. Recompute its mass and phase-space dependence rather than rescaling an old width at fixed mass.

Fix c₀=B(q₀,0,m₀). The fixed-cost test solves B(q*,0,m)=c₀. The alternative refits c*=B(q*,0,m₀) separately for each mass. The free and interacting inverse residues are evaluated at the actual pole, and the width diagnostic divides the leading unit-source width by the respective derivative. It omits the radiative correction to that decay vertex. The pole solver brackets the root with positive-definite shifted blocks and both frequency signs. The interval on the triangle follows by monotonicity of its positive parameter integrand below 2, with the closed channels omitted.

| Kernel | Rest target | Fixed-cost mass | Gap retained | Width / new gap | Width / gap after refit |
|---|---:|---:|---:|---:|---:|
| Prior | 1.50 | 1.5726534 | .854693 | .00000752 | .00000509 |
| Extended | 1.50 | 1.5737273 | .852545 | .00000756 | .00000509 |
| Prior | 1.99 | 1.9994754 | .052458 | .00227952 | .00038332 |
| Extended | 1.99 | 1.9995510 | .044898 | .00253336 | .00038329 |

The extended shallow refit changes the cost from .29836331 to .28529168. In the fixed-cost transfer d rises to .87909 as the mass approaches threshold. In the refit it is .20912. The mixed-vector channel opens in the shifted deep case because the mass rises above 1.5. The benchmark is sensitive to the binding contact and to the assumed local decay vertex.

At P=1,2,3,4,5,6,8 solve the same equation with the corresponding rest cost. Both the gap ratio to √(4+P²)−√(m²+P²) and d_rest/d_moving pass 1% in all 56 primary cases. Each denominator uses that case’s **new** rest mass. For the extended fixed shallow case P=8 gives 1.004744 and 1.001618. Under refitting these are 1.000836 and 1.000374. Neither statement restores the old binding at fixed cost.

**Exploratory resolution check.** [Protocol](extra.md) and [code](resolution.py). Calibrating the old cost at q₀ separately at each resolution and holding it through the change gives extended gap fractions .00446, .04490 and .06909 for 6×14, 10×26 and 14×26. Alternatively holding the numerical 10×26 old cost even across resolutions gives .01541, .04490 and .05346. Binding is substantially reduced in every case, but its remaining fraction is not converged. No massless limit or full fourth-order result follows.

## Counterexample to the proposed static-only identity

The dependence on q² at fixed spectrum, mass, gap and inverse residue is exact in this leading decay calculation. [Lean](lean.log) checks the cleared scaling and uniqueness of the two weights at fixed masses .5 and 1 with fixed total weight and static coefficient. In that two-atom family the input constraints already select the spectrum. If only a common mass floor and static data are required, the statement that the width is completely determined is false. Even fixing total weight is insufficient.

At m=1.99 hold the total weight W=17/16 and D(0)=65/16. Keep one mode of mass .5. Choose second mass a and solve the static equation for light weight w=(D(0)−W/a²)/(4−1/a²). The resulting spectra all have the same electric coupling. Compute the full local two-vector kernel including unequal final masses and the identical-particle factor. These are widths per unit squared pseudoscalar coupling.

| a | w | Heavy weight | Width / gap, outward interval |
|---|---:|---:|---:|
| .75 | .978125 | .084375 | [.000082127,.000082128] |
| 1 | 1 | .0625 | [.000080154,.000080155] |
| 2 | 1.0125 | .05 | [.000077227,.000077228] |

This counterexample leaves intact the previous **lower bound** under its own old charge, mass, floor, vertices and residue. It rejects exact determination under the broader conditions. The line at nonzero transfer or the individually resolved radiation spectrum can distinguish the alternatives.

## Replay

Run `bash replay.sh` inside this directory with the parent dependencies and the included sibling [pair](../pair/) files, whose hashes are frozen. The replay first checks Lean and Z3, then the primary and exploratory calculations. It requires no network. Integer endpoint pairs in [transfer.log](transfer.log) are 10⁻⁹ ticks. Strength gives q₀, q*, their ratio, both static values and the maximum. Rival rows give second mass, weights and unit width ratio. Rest rows give original and refitted costs, mass, gap retained, interacting and free derivative, interacting and free width/gap, then binding and width pass flags. Motion rows give energy, gap and residue scores and two flags. Resolution rows give cost, root and retained fraction. The initial concurrent read of the still-growing resolution log was repeated after the writer finished. Lean covers elementary finite implications and Z3 the stated algebra. The analytical field reduction, external mass scale and background evolution are not derived by those formal checks.
