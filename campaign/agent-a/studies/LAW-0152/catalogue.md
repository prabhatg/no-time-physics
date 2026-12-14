# Catalogue coverage and reproducibility

**VERIFIED sources.** Credit Lara Anderson, James Gray, Andre Lukas and Eran Palti for [1106.4804](https://arxiv.org/abs/1106.4804) and [1202.1757](https://arxiv.org/abs/1202.1757). The second [Oxford file](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/) is from Anderson, Constantin, Gray, Lukas and Palti [1307.4787](https://arxiv.org/abs/1307.4787). Both plain and gzipped inputs produced identical decompressed SHA-256 values.

| File | Decompressed SHA-256 |
|---|---|
| sms202.m | ee7d8d91e63237bd47891fbbb5f3827d9c4e4e82c60644ac23980c684d1ba991 |
| GUTall.m | 94f091b7b839b1806bc6f2db29b090aafc8789b108d3add8e5c15f65203f3c9d |

**VERIFIED.** [extract.py](extract.py) tokenizes the field lists as data. It never executes Mathematica expressions. IDs are CICY, quotient order, symmetry number and local ModelNumber, with a one-based source row. The 2,113 entries include 2,012 with DownSpec, of which 1,568 have one pair, 192 two and 252 three. The remainder include 98 marked True carrying a nontrivial equivariant block, one such block with symbolic IsSM and two marked False. Nontrivial blocks can change the charge dictionary itself. A source row is not an inequivalent vacuum. These counts come from the pinned files rather than prose totals or a deduplicated literature count.

**VERIFIED lookup.** [decision.csv](decision.csv) is the primary first-failure list. Read a_up, a_down, b, c and d in the order in the [protocol](protocol.md). Columns upperUp and upperDown grant every listed singlet. The next two columns give the earliest trilinear and dimension-five powers on that same support. Infinity means impossible. A vertical bar in first marks alternatives. The finite column indicates the result before doing geometry. Source labels block and unknown mark missing inputs, nonSM the two negative flags. No exclusion is inferred for a missing spectrum.

**VERIFIED uncertainty treatment.** In [charges.csv](charges.csv) a token ab represents the singlet $e_a-e_b$ in the S columns. The field copies are repeated explicitly. Compare the 751 numeric spectra with 1,261 having symbolic multiplicities. In the first pass independently grant or omit every uncertain arrow. This overestimates possibilities. [refine.py](refine.py) then uses the quotient index of a difference bundle. With individual descent at a common slope-zero point, $h^0=h^3=0$ for distinct nonisomorphic factors, or they cancel for identical factors. Hence
$$
h^1(S_{ij})-h^1(S_{ji})=-\chi_X(L_i L_j^{-1})/|\Gamma|.
$$
A positive excess forces that direction. With zero excess the two directions occur together. This reduces 361 first-gate ambiguities to 57. **UNRESOLVED.** Their individual first failures require more than the supplied charge and index data. Every completion still fails. The optional assignments are envelopes, not a census of realizable multiplicities.

**VERIFIED tables.** [tables.zip](tables.zip) contains models.csv (unrefined row summaries), completions.csv (6,131 Oxford assignments plus one distinct tetraquadric), refined.csv (forced arrows and optional pairs), index.csv and gut.csv (one per GUT record), and relations.txt (zero-based transitive relation index). The selected pair in the charge file is ordered up then down. In the completions file common lists labels that individually permit both full ranks and preferredWorks checks the corresponding pure designated projections and complementary minor support. The independent mass test allows arbitrary mixing. [weak.csv](weak.csv) lists passing completions under the weaker bare-trilinear rule.

## Follow-up GUT file

**CONDITIONAL.** The 63,325 line sums are GUT inputs. There is no list of their descended Higgs and singlet multiplicities in that file. To make a useful stronger test, [gut.py](gut.py) obtains triple intersections by multiplying the defining divisor classes in the ambient Chow ring. For a line of degrees $k$ use
$$
12\chi_X(k)=2\int_X k^3+c_2(TX)\cdot k .
$$
The sum of the five and of the ten pair indices each give $-3|\Gamma|$ in every row. If each line descends individually and there are no extra colored exotics, minus the divided indices give the three T and F labels with multiplicity. Difference indices force a subset of the singlets. Nonintegral individual division or a negative chiral count sends 21,967 rows to descent, outside this reduction. This is not a physical rejection.

**VERIFIED search.** [envelope.py](envelope.py) enumerates all $2^{20}$ off-diagonal relations on five slots, retaining the 6,942 reflexive transitive closures. Every directed singlet graph has one of these reachability relations. For each consistent index row allow all extensions of the required arrows and all ten possible matched Higgs labels. This deliberately grants hypothetical fields. The all-degree test uses closed cuts evaluated over bit sets. Require effective trilinear protection against all available singlets and permit any positive dimension-five degree, then require a common full-rank Higgs label. Arbitrary VEV subsets that discard a required arrow are outside this GUT-envelope statement. Thresholds, lepton mixing and nontrivial blocks are not inferred from indices.

| CONDITIONAL last elimination in this enlarged search | Records |
|---|---:|
| No combination satisfying a and b | 20,183 |
| None also satisfying c | 29 |
| None with the required common pair d | 19,889 |
| Some formal charge completion | 1,257 |
| Outside individual descent assumptions | 21,967 |

**UNRESOLVED.** [The 1,257 open inputs](unresolved-gut.csv) each include one abstract Higgs and one relation witness. The witness number indexes relations.txt starting at zero. The remaining GUT records and the full list are in tables.zip. In gut.csv envelope denotes the first cumulative gate with no completion left. firstOpen denotes the earliest gate that can reject at least one remaining assignment. These fields cannot identify the actual first failure of a descendant whose data are absent. The construction supplies no new cohomology, Wilson line or vacuum. For instance, index entry 5256.2.44 has an abstract completion with Higgs 23 and minimum dimension-five degree two. It is a positive control, not a verified model.

## Additional spectra

**VERIFIED.** [Follow-up audit](followups/README.md) cross-identifies the two examples in [2507.03076](https://arxiv.org/abs/2507.03076) with Oxford rows 1638 and 1637. Both fail down rank in this filter. Extra nonperturbative factors change the result and admit dangerous terms. One distinct tetraquadric in [1311.1941](https://arxiv.org/abs/1311.1941) fails up rank. The 5273 example in [2611.21751](https://arxiv.org/abs/2611.21751) admits a bare dimension-five operator. Its 55 singlet completions first fail either down rank or dressed trilinear protection.

**CONDITIONAL literature check.** The more recent 2544 example of Chervonyi and Ruehle [2612.12480](https://arxiv.org/abs/2612.12480), sections 3.3–3.5, has T labels 345, three F12 and three Higgs pairs 34,35,45. [publish.py](publish.py) tests the displayed arrows from (3.17)–(3.19) and the odd sectors near (3.27). Allowing odd fields gives a dressed trilinear, e.g. $T_5 F_{12}F_{12} S_{41} S_{32}$. On the matter-parity-preserving support 43,53,45,54,32,24,25 and on the indicated A and B restrictions, both Yukawa ranks are allowed, trilinears are protected, and the diagonal charge of $T_3T_4T_5F_{12}$ allows it **bare**. This fails c regardless of additional singlets. The authors' intergenerational or dynamical suppression is different from the requested charge-dressing criterion. This charge test does not refute their mass fits. The D-prefixed lines in decision.csv are support choices for one example.

**UNRESOLVED coverage.** No claim of every heterotic construction in the literature is made. The exhaustive row counts refer to the two identified Oxford files. Further work should obtain descended data for the open GUT inputs, starting with a direct check of the required Higgs charge and the singlet directions. No GUT-only record was promoted to the expensive stage.
