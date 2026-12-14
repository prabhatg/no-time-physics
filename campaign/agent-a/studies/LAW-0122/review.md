# Adversarial review and challenge ledger

Two independent model reviewers received the candidate mechanism and prior handoff before the protocol freeze. The first examined identifiability, the second physical implementation. Both flagged the distinction between reversible occupancy and commitment. Their parity and phase examples informed the protocol, so reproducing them is a challenge replay. The new four-particle phase case and primary monitoring grid were frozen before calculation. After scoring, both reviewed the implementation with access to the same files. Their new detector attacks and the analytical bounds extending those attacks are exploratory. These are internal reviews, with shared model definitions and code on the second pass. Neither is an external peer review or a separate laboratory validation.

| Challenge | Evidence and disposition |
|---|---|
| The observer borrows a launch clock | Packed state, static crossings and a local blank flag remove the external schedule. Evaluator time is used for snapshot checks only. A phase reference, initial order and bath rates remain supplied. Scope limited. |
| A completed wave implies an earlier forecast | Rejected. [Negative currents](closed.csv) and inverse transport allow erasure. Only the monitored branch has a retained copy, issued before admission of the second crossing. |
| Dark modes are a numerical timeout | [Exact nonzero overlap](dark.log) and two integrations resolve this within the specified detector. A local shift can remove the asymptotic obstruction. A pair of opposite shifts restores it. |
| Equal sign rates determine opportunity | Rejected. Both reviewers independently proposed position leakage. The mathematical reviewer reduced it to one local bit. [Replays](attacks.csv) keep every visible issue rate and change pending weight. |
| A Markov point estimate follows from calibration | Rejected by [seven exact distributions](witnesses.csv). A positive lower bound survives for sufficiently correlated disjoint pairs. A longer parity measurement resolves the same length but fails for a fresh six-tag parity source with every shorter marginal fixed. |
| Equal energies and tag marginals justify independence | Rejected for a wider source class, including under autonomous monitoring. The packed pure motional state in the primary design excludes this attack. |
| Energy conservation protects a permanent score | Open. The ideal detector changes hopping-energy fluctuations. A closed finite implementation of its arrow and reset is missing. |
| Two signed fields independently establish the coupling | Rejected. Both use the same rotor state with separate field laws. The mechanical control and equal-radius null test signs. A complete source and its transient fields remain open. |

## How a detector changes the outcome

Resolve the first right-site occupation z as the sign is copied. Splitting each jump L into zL and (1−z)L preserves the sum of L†L, hence the entire no-click law, sign probabilities and distribution of issue times. The incoming matrix R loses cross terms between different z. Resolving every occupied position instead retains just its diagonal. These additional channels measure no tag. They add one bit or a whole position record to the environment. At four particles and γ=1 the pending probabilities for no position leak, one bit and full resolution are 0.012145, 0.121643 and 0.197951. The completion probabilities are 0.545914, 0.468961 and 0.399662. All three give the same conditional sign accuracy.

For two particles the dark state (|03⟩−|12⟩)/√2 cancels exactly in the coherent issue channel. The one-bit bath removes that cancellation. In the pre-issue basis 01,02,03,12,13 the amplitudes have form (a,ib,−c,−c,−id). The dark weight becomes γ∫c²dt. The real four-component generator and exact tensor-square integral in [dark.py](dark.py) yield

$$\frac{4(\gamma^4+6\gamma^2+12)}{(\gamma^2+8)(\gamma^4+24\gamma^2+72)}.$$

At γ=1 this is 76/873. Mixing detectors with leak probability p multiplies this weight by p. This gives a discriminator using unresolved weight in an ideal asymptotic model. A finite observation cannot simply classify silence as permanent.

## A hidden coherent preparation

On a line with one extra left site use the two configurations x,y in [the protocol](protocol.md). Choose uniform tags and prepare (|x⟩+iZ|y⟩)/√2 or reverse the sign of i, where Z is their product. Both choices have identical motion density after forgetting tags, identical tag law, and identical motion jointly with every proper subset. Since hopping is real, the conjugate states also have identical energy distributions. A local phase-sensitive preparation conditioned on the full parity is an extra resource. For full-occupation probabilities f and g of the two phases, the selected parity is ±(f−g)/(f+g).

The earlier three-particle snapshot challenge gives +.23108 and −.98764 at 3 and 4. The new four-particle case gives −.97014 and +.99206 at 4 and 5. The corresponding combined snapshot probabilities are only .000674 and .013724. At 1 the denominator is so small that subtracting double-precision amplitudes shifts the ratio by 3.94×10⁻⁶, exceeding the nominal threshold. [source.csv](source.csv) preserves that failure and reports orbital determinants recomputed at 40 and 60 decimal digits. The converted results agree to 10⁻¹⁵. Absolute agreement of tiny probabilities alone is inadequate.

The physical reviewer then challenged the same source with the autonomous monitor. All k=0 positions can revoke. [attacks.py](attacks.py) reproduces four-particle completion weights .137261 and .143962 for the two phases at γ=1. The opposite source conventions have equal total completion and give **49.0361% versus 50.9639%** agreement with the same copy-A rule. At three particles they give 45.5570% versus 54.4430%. No clock sampling is needed for this failure. Directly verifying a pure packed launch or measuring a joint phase-parity observable would distinguish this mechanism. Single-site tag checks cannot.
