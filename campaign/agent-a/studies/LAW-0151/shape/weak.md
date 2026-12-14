# Stress test with electroweak insertions

**VERIFIED charge bounds.** [Anderson et al., Eq. (3.7)](https://arxiv.org/pdf/1202.1757) gives the five-component charges. Use $S_{ab}=e_a-e_b$, down Higgs $H_{3i}=e_3+e_i$, up Higgs $U_{3i}=-e_3-e_i$. Then $H_{34}U_{35}$ requires $S_{54}$, while $H_{35}U_{34}$ requires $S_{45}$. This is opposite to the singlet label in the prose immediately after (3.13). Charge permission does not give a nonzero coupling.

Allow arbitrary neutral VEVs of Higgs and, as a rival, lepton doublets F. Require a regular holomorphic contribution at the split point. Hypercharge forces every insertion beyond the minimal quark Yukawa to use one up and one down-type doublet, including any lepton VEVs. This counts fields regardless of the index contractions. Every such pair has nonpositive charge in slot 3 and in the sum of slots 1 and 3. The same holds for all listed singlets. Without lepton VEVs slot 1 is separately nonpositive. The direct restrictions are therefore

- The last two ten-plets coupled to each other in the up matrix give slot 3 equal to minus one with target zero. The lower two-by-two block vanishes.
- With Higgs VEVs only, both down columns from the two $F_{45}$ have slot 1 zero with target one.
- Allowing a lepton VEV weakens the down restriction. Each $T_{4,5}F_{45}$ coupled to a down-type doublet has sum in slots 1 and 3 at most one with target two. Thus the two $F_{45}$ columns can use only the $T_3$ row. The previously forbidden $T_3F_{45}F_{12}$ has allowed charge.

This bounds the up and down ranks by $(2,1)$ with Higgs VEVs only and $(2,2)$ allowing lepton VEVs. The test does not establish any nonzero operator, electroweak vacuum or proton stability. Integrating out a threshold with a unit determinant at the split point preserves regularity. Even localized powers of the Higgs mass determinants are neutral on both cuts. Singular thresholds carrying a cut charge or supersymmetry breaking can change these conclusions. Run `python weak.py | diff -u weak.log -`.
