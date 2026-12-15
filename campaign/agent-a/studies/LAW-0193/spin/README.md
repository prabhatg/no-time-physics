# The field-only minimum is 66

**Certified.** The undecided 1,024-event cutoff in [LAW-0192](../../LAW-0192/spin/field.md) is closed for the same seven-decimal history and the full saturated-path field of strength 1.3. At 65, 238 active events are infeasible. At 66, 235 active events are feasible with a strict upper bound .99990. Any solution for a smaller threshold restricts to these tested rows, so 66 is the minimum. The free and simultaneous minimum remain 68. This is the affine row family with free moments and contraction required only after dressing. The direct smeared spinor test has different constraints.

[Dual witness](cert/field1024_65.json.gz) · [Exact inequality](proof.log) · [Separate verifier](dressed.py) · [Upper witness](cert/row1024_66.bin.gz) · [Upper check](upper.log)

## New exclusion

Let A=z⊙L be the rectangular map with 476 component rows. On allowed entries require conjugate(z)⊙Y=M, a rowwise combination of the five exact affine tests on L. The real trace pairing v of A against Y is then fixed. Off the support let Y=BD. If A is contractive, nuclear duality, the factor bound and the Frobenius bound on the residual imply

    v ≤ (‖B‖²_F+‖D‖²_F)/2 + √476 ‖Y−BD‖_F.

The earlier optimizer paired a low-rank factor against an approximate projected dual. The unscaled numerical gap of .00002765 at step 2500 was still smaller than its .00004521 residual allowance. Instead, project the iterate back onto the affine dual space and split the **whole projection** by its singular values. This spends 476 columns and eliminates most of the residual. The floating gap was .00001268. Only the following integer test counts.

Use the inherited independent checker with factors at 10⁹, coefficients at 10¹⁸, and [interval path sums](paths.py) enclosing real and imaginary parts in 10⁻¹³ units. Each allowed residual squared is bounded by dividing the upper squared discrepancy on that entry by the positive lower bound on |z|². In the checker's integer units the doubled excess 2v−‖B‖²_F−‖D‖²_F is 25366823667503. Its square exceeds 130053545983445789256496, the full 4·476 times residual budget. The original [upper method](../../LAW-0192/spin/README.md) independently checks the repaired row moments and 940 conservative positive pivots on the same data. Transport to the five inherited boosts follows by congruence with the supplied normal. Loss, chirality and a missing common inner product remain separate problems.

## Search reproduction

Run bash replay.sh for verification. Search is optional. From this directory use a new temporary directory d, set OPENBLAS_NUM_THREADS=1 and run the following. Single precision trajectories may vary. No unsuccessful threshold is inferred from a stalled solver.

```bash
python altdual.py 1024,65 .999 "$d/seed" 201
gzip -cn "$d/seed200" > "$d/seed.gz"
python run.py "$d/seed.gz" .009 "$d/field.json" 2501
python svd.py "$d/seed.gz" .009 "$d/sharp.json" "$d/field.json2500.npy" 450
```

The seed recipe, tester and feasible 66 matrix are inherited. The warm iterate was saved after update 2500. The [projection](svd.py) succeeded at its first evaluation. The historical failed short runs are in [search notes](../../LAW-0192/spin/search_notes.md).
