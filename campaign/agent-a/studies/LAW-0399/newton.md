# Which fields restore a positive inverse Newton coefficient?

**Four additional light Weyl singlets suffice for a positive sign. Three only reach zero.** The MSSM also flips the sign in this benchmark. Restoring the sign and accounting for the observed magnitude are very different requirements.

[Counting code](counts.py) · [Z3 and Arb output](counts.log) · [0173 induction](../LAW-0173/induction.md) · [0173 truncated order](../LAW-0173/contact.md) · [Weyl and gauge audit](gauge.md)

## Covariant regulator

Assume no bare Einstein term, one mode per flat real component per elementary four-volume, a common filter, masses negligible relative to the cutoff, the free one-loop covariant operators and the same ghost regulator as the gauge fields. Write $M^2=1/(8\pi G)$ and evaluate the share $M_{\rm ind}^2\ell^2$ at $\ell=1/M$. Under the **extra hypothesis** that all real scalars have $\xi_g=1/6$,

$$
 W=\sum_s(1-6\xi_s)+n_{\rm Weyl}-4n_V=n_{\rm Weyl}-4n_V,\qquad
 M_{\rm ind}^2\ell^2=\frac{J(0)}{96\pi^2}W.
$$

The propagating Maxwell check does not derive the −4. The one-form determinant and complex ghost do. Counting just two polarizations would give W=69 for conformal SM scalars. A diagnostic contact fraction t would give 69−72t, crossing zero at 23/24. Changing t changes the prescription.

The matched proper-time filter gives $J(0)=4\pi$. For comparison the local sharp spectral limit of the **same count condition** gives $J(0)=4\sqrt2\pi$. The latter is the supremum of the moment over the admissible smooth filters, with possible oscillations in a literal finite sharp spectrum. The columns are alternatives, not additive pieces.

|Content|Real scalars|Weyl|Vectors|W|Proper-time share|Sharp-limit share|
|---|---:|---:|---:|---:|---:|---:|
|SM|4|45|12|−3|−3.979%|−5.627%|
|SM + three sterile Weyls|4|48|12|0|0|0|
|Two Higgs doublets total|8|45|12|−3|−3.979%|−5.627%|
|MSSM|98|61|12|13|17.242%|24.384%|
|SM + two singlet Dirac fields|4|49|12|1|1.326%|1.876%|
|SM + dark U(1) and two Dirac fields|4|49|13|−3|−3.979%|−5.627%|
|SM + dark U(1) and four Dirac fields|4|53|13|1|1.326%|1.876%|

Each SM generation gives 12 quark and 3 lepton Weyls. Color alone contributes +36 from quarks and −32 from gluons, net +4. Removing the entire color sector leaves W=−7. Removing only gluons would give +29, an inconsistent interacting theory used only as a sign diagnostic. No confinement or hadronic matching follows. For the [MSSM](https://arxiv.org/abs/hep-ph/9709356), count 45 matter Weyls, 12 gauginos, 4 higgsinos, 90 real sfermion components and 8 real Higgs modes. This is bookkeeping under imposed scalar couplings, without a supergravity completion.

For F extra Weyl fields and V extra vectors the strict inequality is $F\ge4+4V$. Vectorlike dark pairs can satisfy it without chiral anomalies. It says nothing about abundance, stability or thermal history. For the proper-time prescription alone, reaching **at least** unity with sterile Weyl increments requires W≥76, hence 79 new Weyls. The last increment overshoots to 100.798%. The sharp limiting threshold is W≥54 or 57 extra Weyls. Exact integer equality is impossible at these common massless normalizations. General mass thresholds, additional gravity terms and different resolutions can move them. In particular three massive sterile fields need not even reach zero.

## Truncated order regulator, separate result

LAW-0173's direct kick at degree cap K=3 has $h=1/(2\pi\sqrt6)$ and gives only the change in the scalar contact,

$$
 \Delta M^2\ell^2=-\xi_g hK,\qquad \Delta S\,\ell^2/A=-2\pi\xi_g hK .
$$

At 1/6 these are −.03248737 and −.20412415 per scalar. Four Higgs components shift that regulator's own unknown baseline by −.12994947 or −12.995 percentage points in the inverse-Newton share. No full W or absolute SM share is defined by this kick because the kinetic, spinor and vector determinants were never supplied. The corresponding extra contact for eight real scalars is −.259899 in total. Adding this to the proper-time or sharp numbers would double count and would mix incompatible regulators.

## Decision

The plausible-content failure criterion is avoided **for the sign** in the covariant benchmark. No tested minimal extension predicts the full magnitude. The 0173 minimally coupled SM reference was +1.326291%. The conditional conformal SM case differs by −5.305165 percentage points, already calculable from 0173. The present mass and source tests give no reason to replace that reference. Neither percentage is a direct measurement of G.
