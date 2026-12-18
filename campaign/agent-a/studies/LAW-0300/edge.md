# A local 3-4-5-0 strip

[Forecast](edge-plan.md) · [All small sectors](edge.py) · [Larger blocks](extended.py)

Use exactly the adjacent-site transfers of [Zeng, Zhu, Wang and You, Eq. 3](https://arxiv.org/pdf/2202.12355#page=3). In species order the annihilation counts are (1,−2,1,2) and (2,1,−2,1), with negative entries denoting creation. Doubled fields occupy j then j+1. Add adjoints. Both rows are orthogonal to Q=(3,4,5,0) and R=(4,−3,0,−5), mutually null in signature (−,−,+,+) and primitive as a pair (minors include 5 and −3). The chiral quadratic charge anomaly vanishes.

Keep the two-leg Wilson regulator from the forecast, with A dispersion v sin k in the indicated signature, B opposite and mixing 1−cos k. Apply the transfers only on B. Periodic A(0) is exactly isolated for each species. The two negative slopes retain charges 3 and 4, with the same first-row moment bound as in [spectra](spectra.md). At finite momentum there is Wilson mixing between legs. This changes the kinetic cell relative to the published four-site model and does not replicate its DMRG calculation.

**Numerical result.** After removing A(0) there are m=2L−1 orbitals per species. For all centered charge sectors (Q−6m,R+2m) enumerate bit strings with exact fermion signs. Use dense small blocks and two lowest Ritz values for larger ones, checking residuals below 10⁻⁶. At zero coupling four free B zero modes give 16 ground states and zero first spacing. At both couplings the same four sectors tie to numerical precision, ±(1,−2) and ±(2,1). The forecast of a unique ground fails.

| L | g | Total dimension | First spacing | L times spacing | Next resolved energy above four |
|---|---|---|---|---|---|
| 2 | 5 | 4096 | ≈0 | ≈0 | .165323 |
| 2 | 7 | 4096 | ≈0 | ≈0 | .060213 |
| 3 | 5 | 1048576 | ≈0 | ≈0 | .524675 |
| 3 | 7 | 1048576 | ≈0 | ≈0 | .487177 |

The [larger run](extended.log) groups four fixed-occupation Fock spaces, applies one-species Hamiltonians by axis rotation and adds signed sparse transfers. It reproduces the two selected L=3 energies from the independent bit-string matrix. At L=4, g=7, the (1,−2) block gives −24.842442 and (0,0) gives −24.057667, each with over two million states. This is a sector comparison only. No global L=4 spacing is assigned. Residual checks guarantee proximity to spectrum, not completeness or exclusion of missed levels. Neither a stable thermodynamic mirror gap nor confinement follows. A simulator can test charge selection and spacing in these precise periodic geometries.
