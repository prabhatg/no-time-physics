# Can two free-fall contrasts and a known source recover the clock coupling?

**Independent mathematical review.** I received the scalar charge equation, the proposed trace hypothesis, Agent B’s question, a prescribed isotope calibration and a relative tolerance of 10⁻⁸. I used no primary scoring code or scores. This is a synthetic, deliberately tuned adversary. The other tests in the main study are outside its calibration.

Write the coefficient vector as

$$b=(d_g,d_{\hat m}-d_g,d_{\delta m}-d_g,d_{m_e}-d_g,d_e).$$

Use the row $R_A=(1,Q_{\hat m},Q_{\delta m},Q_{m_e},Q_e)$ from [Damour and Donoghue, Eqs. 73–76](https://arxiv.org/pdf/1007.2792), with $F_A=1$. Model Earth by one third Fe-56 and two thirds Si-28 by mass. Give both models even the bare $d_g$, besides Earth charge and Ti-48 minus Pt-195 and Be-9 minus Ti-48 charge contrasts. Stack the four rows as $M$. Its first four columns are invertible. For the final column $m_5$, take $v=(-M_{1:4}^{-1}m_5,1)$ where the subscript denotes **columns**. Then $Mv=0$ by construction, and

$$v\simeq(0,-0.25868844,4.69196237,69.94646583,1).$$

Take $b_0=(g,0,0,0,0)$ and $b_1=b_0+hv$, with illustrative $h=g=3\times10^{-6}$. Both have $d_g^2=9\times10^{-12}$, far below the LAW-0420 universal Cassini ceiling. This scale check leaves composition-dependent solar propagation and ranging to a separate analysis. They agree on both zero Eötvös signals exactly in the charge model, including any common denominator. The rival changes the logarithmic fine-structure response per scalar unit from zero to $h$. A local frequency ratio with differential alpha sensitivity $K$ acquires an alpha term $Kh$. Measuring it requires a field change or a calibrated source modulation. No rolling solution is assumed. An independently observed absolute charge of Ti would also help.

**How to break the degeneracy.** Add Be-9 minus Al-27 toward Earth. The rank rises from four to five with $d_g$ supplied. At leading weak-field order $\eta_{\rm Be-Al}=q_E(R_{\rm Be}-R_{\rm Al})b_1=-4.236\times10^{-15}$. A two-sided Gaussian test of size .05 has power .05012 at the [terrestrial uncertainty](https://arxiv.org/pdf/2101.02096) of $1.3\times10^{-13}$ and .806 at a hypothetical $1.5\times10^{-15}$. The [2026 Sun-directed measurement](https://arxiv.org/abs/2602.02815) needs a different source charge. These powers presuppose known charge rows and unbiased independent errors.

**Scope.** The rival spends nonuniversal coefficients and fine tuning. It lies outside an exact trace theory. The contrast-only calibration cannot select that theory uniquely in the larger space. Varying each $F_A$ independently by ±.001 over 64 synthetic corners leaves the largest fixed-rival Ti–Pt effect at $1.43\times10^{-17}$ or less. Re-solving at each corner restores exact matching. This tests one small normalization perturbation, omitting nuclear-model uncertainties, alloy corrections, screening and binding beyond the stated rows. The numbers are design examples.

Without $d_g$ supplied, there is an additional obstruction at unit $F_A$. Every neutral row in this approximation annihilates $(-0.000275,0,0.000275/0.0017,1,0)$ because neutron excess and electron fraction obey $(A-2Z)/A+2Z/A=1$. More neutral species alone cannot remove this mass-ratio ambiguity in that limit. Real mass defects spoil the exact cancellation. Independent clock sensitivity to $m_e/\Lambda_3$ or a precise common-force calibration is valuable.

[Reproduction script](attack.py) · [numerical checks](attack.log)
