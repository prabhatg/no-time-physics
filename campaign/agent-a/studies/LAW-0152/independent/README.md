# Independent check · Higgs mixing and lepton directions

**VERIFIED charge calculation.** Independently parse the Oxford [Anderson, Gray, Lukas and Palti data](https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/linebundlemodels/) for [1106.4804](https://arxiv.org/abs/1106.4804) and [1202.1757](https://arxiv.org/abs/1202.1757). Run `python cuts.py /path/to/sms202.m.gz` on either the compressed or uncompressed source. The script pins the uncompressed SHA-256. Run `lean Kernel.lean` and `python overlaps.py` for the two algebraic tests. Compare with the three logs. This audit shares the source, conventions and benchmark with the lead analysis. It uses its own parser, cut enumeration and flavor test.

**VERIFIED.** Exactly 2,012 of 2,113 records have DownSpec. The other 101 cannot be scored this way. Include every listed singlet type provisionally, even for unknown multiplicity. The test below also allows any subset. An insertion $S_{ij}$ moves a unit of positive excess from $j$ to $i$. Subtract the target diagonal first. Any subset without an outgoing edge must start with nonpositive excess. This suffices by integral max flow. Connect the source to positive sites with their excess and connect negative sites to the sink with the magnitude of their deficit. Give each singlet edge capacity equal to total excess. Only cuts with no outgoing singlet could prevent full flow, and those are exactly the inequalities tested. This imposes no degree bound.

**VERIFIED.** With the catalog's PhysHiggs pair, 306 records allow a perfect matching for each Yukawa. Allowing both matrices the union of all Higgs supports raises this to 309 across 15 distinct charge records. Failure in this permissive test persists on every subset. For those 15, test all 9,728 subsets of arrow types (296,192 counting source-row multiplicity). Only 80 subsets permit both full matchings while excluding every dressed $10\bar5\bar5$ with distinct family indices. All belong to one spectrum, (7862,4,5) models 15–18. All 80 also forbid the dimension-five operator. This permits arbitrary choices of which available singlets actually acquire VEVs. No flatness or independence of physical coefficients is presumed. This is the stronger interpretation of proton protection after arbitrary dressing on the chosen support.

**VERIFIED.** On every one of those 80 subsets, up Yukawas require $H^u_{12}$ and down Yukawas involving the three $d^c$ require $H^d_{34}$. The latter statement survives including lepton directions. With rows 12,34 and columns 12,34,15,15,15, the latter three being lepton doublets, the doublet mass has support
$$
M=\begin{pmatrix}*&*&*&*&*\\0&*&0&0&0\end{pmatrix}.
$$
A right null vector with nonzero second entry forces row two to vanish. A left null vector with nonzero first entry then forces row one to vanish. Exactly one light Higgs pair in the holomorphic kernel would require rank one. No such pair feeds both sectors. The argument is invariant under invertible field redefinitions applied to all tensors. Lean checks this implication over a domain. The charge computation uses no equality between distinct coefficients.

**CONDITIONAL physical extension.** What if light means small nonzero mass? Write $M=\alpha\otimes w+s\otimes\beta$, where $\alpha,\beta$ are the up and down Yukawa covectors. This form persists under arbitrary positive kinetic normalization because the same field transformations act on the Yukawas. Use orthonormal frames with $\alpha$ on row one and $\beta$ on column two. Rotate the component of $w$ perpendicular to $\beta$ onto column one. This leaves a triangular two-by-two block and three vanishing columns. At rank two, $\beta$ has no overlap with those three massless modes.

**VERIFIED algebra.** Write that block as $U\,\mathrm{diag}(m_l,m_h)V^\dagger$, $0\le m_l\le m_h$, $m_h>0$. Put $p=|U_{11}|$, $q=|V_{21}|$, $r=m_l/m_h$. These overlaps use unit-normalized directions. The vanishing lower-left entry and two-by-two unitarity imply
$$
pq=r\sqrt{1-p^2}\sqrt{1-q^2},\qquad
pq\le r,\qquad \min(p,q)\le\sqrt{r/(1+r)} .
$$
The last inequality follows by substituting both proposed strict lower bounds in the equality. It is sharp at equal overlaps. Z3 checks the consequences and the rival dropping the texture zero. This does not require either normalized overlap to equal a measured mass. In particular arbitrary Yukawa magnitudes, non-holomorphic terms, extra fields and supersymmetry breaking could change the inference.

**UNRESOLVED.** Neither this algebra nor a dressed charge permission determines an actual cup product or a proton lifetime. Requiring only absence of an undressed trilinear weakens the filter and the 80-subset claim does not apply to that different criterion.
