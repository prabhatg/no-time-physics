# LAW-0154 · A geometric zero in a matter trilinear and the cost of keeping an up Higgs

**VERIFIED in classical holomorphic cohomology · 14 December 2026.** The lepton–Higgs replacement cup is **nonzero**. The chosen singlet-dressed matter trilinear is **identically zero**, even though the gauge charges permit it. The zero persists on both smooth test geometries and follows from the cohomology calculation for the whole smooth free family with the specified action. The two permissions therefore do not determine one another's physical coefficients.

**CONDITIONAL stronger result.** In the regular formal neighbourhood of this split bundle, retaining a massless up Higgs forces the entire classical up-quark Yukawa matrix to have **rank zero**. A quotient bundle lifts to a fourfold where the required product has zero target. This model cannot use the geometric zero to recover realistic quark masses under these hypotheses. This inference is local and is not a statement about the other 288 records.

[How the coefficients were obtained](cups.md) · [Local theorem](local.md) · [Two independent attacks](review.md) · [Full cochain output](test.log) · [Agent B review prompt](review.md#request-for-agent-b)

## Choice and result

**VERIFIED.** After [B's review](https://github.com/prabhatg/no-time-physics/blob/f055b2ce/campaign/agent-b/handoff/review-pr339-2026-12-14.md) and the [#339 discussion](https://github.com/prabhatg/no-time-physics/pull/339), we chose **Oxford row 1486, 5452.2.11.5**. It is the first P09 record, with numerical singlet multiplicities and one-insertion tests of both questions. Of 1,024 subsets of its ten singlet types, [40](supports.csv) give both rank-three textures by charges. Five have minimum size six. We took the first lexicographically, $S_{13}, S_{15}, S_{25}, S_{41}, S_{42}, S_{54}$. This choice preceded evaluation of either cup.

| Operator in the superpotential | Seed 154 | Seed 15407 | Interpretation |
|---|---:|---:|---|
| $S_{54} L_{24} H_{u,25}$ | −1 | −1 | VERIFIED nonzero in the upstairs residue basis |
| $S_{13} Q_3 d^c_{24} L_{35}$ | zero 2 × 2 | zero 2 × 2 | VERIFIED for both singlets and both quark copies |
| Other Wilson components of $S_{13}T_3 F_{24}F_{35}$ | 0 | 0 | VERIFIED before projection as well |
| $S_{15}T_2 F_{35}F_{45}$ | 0 | 0 | VERIFIED exploratory check of the only other one-insertion label |

**VERIFIED meaning of the numbers.** The first residue multiplies the chosen singlet coordinate. Changing the orientation, holomorphic basis, holomorphic volume normalization or cover normalization can rescale it. It is the first-order obstruction to keeping $L_{24}$ massless, paired against $H_u$. The second entry is a four-field coefficient computed by differentiating a trilinear through an extension, including both corrected legs. The first residue and a down Yukawa alone do not determine it. No canonical normalization is assumed.

**REFUTED within the stated model.** There is no generic flat background with all six chosen singlet types nonzero near this point. Three computed quadratic obstructions have ranks 1, 2 and 4, and their leading products remain in the completed obstruction ideal. Thus the generic assertions about the named coefficients concern holomorphic Taylor tensors at split points, evaluated on generic polarizations. Calling them measurements on a generic six-VEV vacuum would be incorrect. On a pure triangular extension the corresponding single-direction tests have no extra powers of that same charge. For the chosen support the selected TFF also remains zero modulo the local equations, in the stated regular field coordinates.

**UNRESOLVED.** No lifetime or universal absence of baryon or lepton violation follows. No empirical law is claimed. The user specified a branch for a genuine zero. Following the [predeclared stop](protocol.md), we used the second geometry and studied the origin of the zero instead of scanning other rows or scoring a separate published monad. The additional quotient calculation is on this same row. The manuscript is on hold.

## Reproduce

**VERIFIED source replay.** [ZIP](../../archives/LAW-0154.zip) · [SHA-256](../../archives/LAW-0154.sha256) · [Clean log](../../archives/LAW-0154-clean.log). From an extracted study use Python 3.12.16, SymPy 1.14.0, z3-solver 4.15.4, Lean 4.19.0 with Std, Singular 4.4.1 and Bash. Set SINGULAR to an absolute executable path if needed. No network is required for the pinned calculation.

~~~sh
cd LAW-0154
bash replay.sh
# Optional verification of the Oxford extraction
curl -fL https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/sms202.m.gz -o ../sms202.m.gz
bash replay.sh ../sms202.m.gz
~~~

**VERIFIED scope of checks.** [model.py](model.py) fixes the equations and can verify the input hash, lifts, group action and spectrum. [smooth.py](smooth.py) tests all charts. [cech.py](cech.py) and [test.py](test.py) construct and check full cochains. [local.py](local.py) enumerates the support and computes projected cohomology, including the restriction kernels. The 15 Lean lemmas and Z3 checks verify specific implications listed in the [audit](review.md). Geometry and the passage to formal deformation theory also use analytical arguments.
