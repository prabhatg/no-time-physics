# Can the quotient itself distinguish a down Higgs and a dressed lepton?

**VERIFIED audit scope.** This internal reviewer received the 305-row target, the proposed deck and Wilson mechanism, and the LAW-0152 archive. The raw character check uses a separate parser. The final substitution check consumes the main investigator's three paths per row. The lift normalization, enhanced symmetry and normalizer checks are exploratory challenges. Counts are records, with no probability measure on compactifications.

## What the projection does

**VERIFIED.** The [metadata](descent.csv) match the [Oxford model file](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/sms202.m.gz). The free group is $\mathbb Z_2$ for 24 records and $\mathbb Z_2^2$ for 281. In the published generator bases the color and weak Wilson characters are respectively $(0,1)$ or $(00,01)$ in bit notation. In either group write them as $c,w$ additively. Both $H_d$ and $L$ are weak doublets of the five-bar and carry Wilson character $-w$. The invariant projection keeps cohomology with the opposite character after equivariant lifts. The singlets that descend have trivial combined character. See [Anderson et al., Eqs. 4.24–26 and Table 4](https://arxiv.org/pdf/1202.1757). A deck transformation including its lifts acts trivially on every retained state.

**REFUTED.** A different bare lift bit does not supply a protective parity. Let $e_i$ be a line character shift. A pair gets $e_i+e_j$ and $S_{ab}$ gets $e_a-e_b$. In **628 of 915** comparisons the raw pair twists differ. In **zero of 915** do they differ after adding the twists along the displayed charge substitution. This holds for an arbitrary path because both pair charges have total weight two, hence equality modulo the diagonal is exact. The phases refer to shifts relative to the reference lifts. Z3 finds a possible bare difference for 30 of the 32 generator bit assignments on arbitrary two-element subsets and none after dressing. It also rules out any Wilson mismatch for the three Yukawas, $LH_u$, the three matter trilinears and both dimension-five operators under $3c+2w=0$ modulo two. No claim that these couplings are geometrically nonzero follows.

**VERIFIED correction to a possible lift argument.** The five raw EquivStr entries XOR to a nonzero vector in 216 records. This need not be an absolute determinant, since the reference lifts matter. For an honest lift with determinant character $d$, twisting all five by $d$ changes the determinant by $d^5=d$, cancelling it. Every pair and difference is unchanged. Every ten's tabulated cohomology is uniform in the characters, so the ten multiplicities are unchanged too. The selected wavefunctions and actual products can change. This argument preserves the charge test only. It does not establish global anomaly cancellation.

## Two attempts to evade the argument

**VERIFIED enhanced block, conditional on the split-field description.** Record 243 (7862.4.5.14) is the only one with repeated line degrees. Lines 3 and 4 have identical lifts. Keep their full unitary block $B$, including the extra $SU(2)$. All tens have label 2, all family five-bars 12, and $H_d$ is $\det B$. Let $a,b,c,d,y,p$ count the insertions $S_{12},S_{21},S_{2B},S_{25},S_{B5},S_{51}$. An up entry needs
$$
 a-b-p=0,\qquad -a+b+c+d=-2,\qquad y-c=2,\qquad d-y+p=0.
$$
Thus $a,p\ge 2$. The $B$ fundamentals outnumber antifundamentals by two. Every nonzero invariant requires two linearly independent $S_{B5}$ columns. Indeed if they all lie on one line, scale the complementary direction by a phase while fixing that line. The dual columns have only zero or negative weights and cannot give the required positive determinant weight. The source has three fundamental copies. At any VEV with a nonzero polynomial up entry there is consequently a nonzero covariant
$$
 S_{12} S_{51}^{2}\, (S_{B5}^{u}\wedge S_{B5}^{v})
$$
for suitable copies, of charge $H_d-F_{12}$. The wedge of one copy with itself would vanish. The enhanced gauge group cannot protect every replacement while maintaining even one up entry under these assumptions. Z3 checks the unbounded degree balances. The independent-column argument is analytic. This is a selection test, with no assertion of flatness.

**VERIFIED catalogue check.** An independent residual geometric symmetry could come from a normalizer modulo the deck group. Cross-checking the [381 nontrivial family-wide ambient cases](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/discretesymmetries/symmlst.txt) of [Lukas and Mishra, §4 and Table 3](https://arxiv.org/pdf/1708.08943) gives **zero matches**. Five configuration numbers have no listed entries. On 7862, the positive control finds entries 7, 8, 9 and 11. All have free group order 16 in Table 3, whereas this target uses order four. Thus identification does not rely on matching symmetry ordering between catalogues. This is a lookup in the published classification, without an independent reconstruction of its normalizers.

**UNRESOLVED.** A special locus, a nonambient symmetry or a new action on multiplicity spaces can evade that lookup. To count as protection, an automorphism must preserve the chosen geometry, Wilson embedding up to gauge equivalence, bundle and VEVs. One must compute its action on descended modes and on the holomorphic volume form for an R symmetry. Different parities for $H_d$ and $L$ in an abstract effective theory alone do not supply this realization.

**CONDITIONAL physical scope.** The local objects are holomorphic interaction terms at a common four-dimensional point. The test conserves gauge charges and tracks possible baryon and lepton number violation. No causal propagation experiment, external time standard, energy budget or source cost enters the character sums. A decay measurement needs a vacuum, kinetic and mass bases, actual coefficients, supersymmetry thresholds and dressing, running, hadronic matrix elements, exposure, efficiency and backgrounds. Neither a clock law nor a decay rate is inferred.

## Replay

**VERIFIED.** Run from the study directory with Python and z3-solver. The optional source replay verifies both SHA-256 digests, independently re-extracts the numerical metadata, checks the repeated columns and their multiplicities, and compares the full CSV. The offline replay uses the stored metadata and the parent row file.

```sh
python physical/descent.py | diff -u physical/descent.log -
curl -fsSL https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/sms202.m.gz | gzip -dc > sms202.m
curl -fsSL https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/discretesymmetries/symmlst.txt > symmlst.txt
python physical/descent.py sms202.m symmlst.txt | diff -u physical/descent.log -
```
