# Charge test, lifetime sensitivity and literature audit

## 1 · Can a character protect the proton?

**VERIFIED charge-only test.** With additive mod-three characters, t denotes the triplet and h the up doublet in the vector five. The up Yukawa is $QuH_u$. For two Q's the relevant vertex is $QQT$ with the color partner T. A literal $QQH_u$ is not a Standard Model singlet.

| Field | Q | u | d | L | e | N | $H_u$ | $H_d$ | T | $\bar T$ |
|---|---|---|---|---|---|---|---|---|---|---|
| Wilson | t | −t−h | h−t | 0 | h | −h | h | −h | t | −t |
| Retained internal character | −t | t+h | t−h | 0 | −h | h | −h | h | −t | t |

**REFUTED.** No subgroup of this deck action separates the operators. The internal row denotes the character required for a surviving mode, including possible massive triplets. All four Yukawas, both triplet sources in each channel, and QQQL, uude, uddN have zero total character already. The combined deck and Wilson action acts trivially on the projected states. Moreover the deck group preserves the holomorphic volume form. If the supercharge has character r, its bilinear has $2r=0$ modulo three, hence $r=0$. A nontrivial R action cannot be inherited this way. [All 48 embeddings](selection.log).

**VERIFIED larger challenge.** [Z3](challenge.py) also grants independent charges $q_i$ to three complete 16s, and charge H or K to each Higgs and its color partner. Yukawa permission requires a perfect matching for each of $q_i+q_j+H$ and $q_i+q_j+K$ at superpotential charge $2r$. The prohibition requires every four-family sum with unequal repeated legs to differ from $2r$. A symmetric rank-three matrix requires such a matching. With three families in complete multiplets, one light Higgs pair and no other light non-Abelian matter, the strict visible instanton tests in doubled fundamental normalization read
$$
A_3=4\sum_i(q_i-r)+6r,\quad
A_2=4\sum_i(q_i-r)+4r+H+K-2r.
$$
**VERIFIED within scan.** For ordinary $\mathbb Z_3$ and $\mathbb Z_3^2$, demanding both vanish componentwise leaves no solution. Without that test solutions exist. A formal R example $r=1,\ q_i=0,\ H=K=2$ passes both tests but fails volume preservation. A non-unified lepton triality also passes these two mixed tests. Neither supplies the requested geometric symmetry. Additional Green–Schwarz shifts, exotic matter, gravitational and Abelian anomaly constraints or further automorphisms are outside this scan. **UNRESOLVED** A different anomaly-free UV realization. The single-pair obstruction in [Coverage.lean](Coverage.lean) works for arbitrary cyclic order when both vertices and a direct mass are allowed. The [two-pair rival](physical.md) changes this hypothesis.

## 2 · What changes geometrically?

**VERIFIED.** The [four forms](geometry.md) identify a color direction isolated by the diagonal vertices. The [direct tensor](flavor.md) has ranks (2,0,0) there at the tuned equation. Complete cancellation fails. The following benchmark therefore tests the cost of the residual left-handed operator.

## 3 · What lifetime is implied?

**VERIFIED non-identifiability.** The polynomial color multiplication map in the vertex evaluation basis sends $U_t$ to $P U_t$ with eigenvalue $w_0$ for $U_t(p)=1$. In that convention the inverse is $-1/1288180$ for the main P and $-1/2$ for the rival. Scaling P by a nonzero constant changes this number and leaves X unchanged. Normalizing $P(p)=1$ gives inverse one. This shows why a triplet mass cannot be read in GeV from this map. The crossed exchange is a Green-function calculation. Its reduction to a single physical mediator is an extra assumption. Neither the volume nor the Kähler metrics nor the supersymmetry breaking spectrum are fixed.

**CONDITIONAL estimate.** Write $M_c\sim{\cal V}_6^{-1/6}$ in natural units for an isotropic scale, and assume a one-scale reduction $M_T=\rho M_c$ after normalizing P. Let y absorb the normalized projected source factors, including the external flavor and contraction weights. Use one effective neutrino channel and the wino scaling of [Proton decay in SUSY GUTs](https://academic.oup.com/ptep/article/2022/12/12B104/6516965), with $m_{\rm eff}$ absorbing the loop function. Use the [two-body partial-width convention](https://doi.org/10.1140/epjc/s10052-020-7872-3) and a representative matrix element scale, with [lattice context](https://arxiv.org/abs/2111.01608).
$$
C_6=\frac{A\,\alpha_2}{4\pi\,m_{\rm eff}}\frac{y}{\rho M_c},
\qquad
\Gamma(p\to K^+\bar\nu)=\frac{m_p}{32\pi}
(1-m_K^2/m_p^2)^2 |W C_6|^2.
$$
**CONDITIONAL inputs.** Take $M_c=2\times10^{16}$ GeV, $\rho=1$, $|y|=10^{-6}$, $A=1$, $\alpha_2=1/30$, $|W|=0.10$ GeV². These are round sensitivity inputs. No fitted value of y follows from a holomorphic rank. [rate.py](rate.py) uses $m_p=0.93827$ and $m_K=0.49368$ GeV, $\hbar=6.582119569\times10^{-25}$ GeV s, and 365.25 days per year.

| Effective dressing scale | Conditional partial lifetime | Largest absolute y for the requested 10³⁴ years |
|---|---:|---:|
| 10 TeV | 2.43 × 10³⁰ yr | 1.56 × 10⁻⁸ |
| 100 TeV | 2.43 × 10³² yr | 1.56 × 10⁻⁷ |
| 1,000 TeV | 2.43 × 10³⁴ yr | 1.56 × 10⁻⁶ |

**VERIFIED arithmetic.** At that W the reference lifetime requires $|C_6|\le 2.07\times10^{-31}$ GeV⁻². Lifetime scales as $(\rho M_c m_{\rm eff}/|y|)^2$ at other fixed inputs. [Log](rate.log). The reference is the requested comparison, without asserting an experimental bound. **UNRESOLVED** A model-specific lifetime needs a normalized mass spectrum, dressing, threshold evolution, flavor rotation, hadronic matrix elements, interference and summation over distinct final states. Dimension-six gauge exchange remains independent.

## What the original descent calculation establishes

**VERIFIED bibliographic scope.** On 2026-12-14 the [arXiv record](https://arxiv.org/abs/0911.1569) listed v1 only. The [journal record](https://doi.org/10.1007/JHEP02(2010)054) and [INSPIRE](https://inspirehep.net/literature/836417) identify JHEP 02 (2010) 054. A targeted erratum search and a screen of 156 INSPIRE citing records for bicubic, monad or correction leads found no explicit correction in the material inspected. Follow-up PDF checks covered [1001.2419](https://arxiv.org/abs/1001.2419), [1108.1031](https://arxiv.org/abs/1108.1031), [1404.2767](https://arxiv.org/abs/1404.2767), [1410.2603](https://arxiv.org/abs/1410.2603), [1808.09993](https://arxiv.org/abs/1808.09993), [2108.07316](https://arxiv.org/abs/2108.07316), [2110.14029](https://arxiv.org/abs/2110.14029) and [2111.07333](https://arxiv.org/abs/2111.07333). [PDF hashes](literature.sha256). In particular 2108.07316 §2.5 discusses a different bicubic example with at least nine upstairs tens and leaves equivariant descent open. **UNRESOLVED** Unindexed or unexamined corrections. This was a targeted search, not an exhaustive review of all citations.

**REFUTED under stated hypotheses only.** In [0911.1569 v1, (5.34)–(5.35) and (5.44)](https://arxiv.org/pdf/0911.1569), one upstairs mode is assigned opposite characters in the exterior square and its dual. With equivariantly trivial determinant, wedge gives an equivariant isomorphism $W\simeq W^*$. Freeness and zero ordinary index make the equivariant index zero. With $H^0(W)=H^3(W)=0$ and invariant volume, duality gives $H^1(W)\simeq H^2(W)\simeq H^1(W)^*$. A one-dimensional representation of this odd-order group satisfying that relation is trivial. The same mode cannot supply two distinct inverse weak characters. A different lift or gauge quotient requires a separate analysis. This is a test of that inference, with no claim to exclude the entire model family.
