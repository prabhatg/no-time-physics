|Sector|Decision after LAW-0405|What could change it|
|---|---|---|
|Gravity|Hold the inferred G comparison.|Independent common source and two calibrated mechanical standards.|
|Vacuum and cosmology|Keep the prior DESI results.|An emergence-specific observable with no equal-record metric copy under the same inputs.|
|Dark matter|No redshift fit.|Independent masses and the 0404 held-out power gate.|
|Clocks|No universal action derived.|Close phase and energy independently for a spanning set of transfers.|
|Distance|Trajectory length supplied.|An independent baseline and impulse measurement that survive gain changes.|
|QFT|Check the actual symmetry retained by the action.|Find a compulsory term that violates continuous B−L while preserving the required discrete symmetry.|
|Gauge and charge|First priority. Separate the global quotient from the representation choice.|Derive a bound on the Higgs integer weight without using observed charges.|
|Particles and masses|Use the exact order-four Dirac branch.|Exhibit a consistent alternative charge assignment or exclude it under existing premises.|
|Quantum measurement|Keep recoil diagnosis separate from universality.|Cross species with devices and independently measure support and light.|
|Statistical mechanics|Do not use known releases as fresh evidence.|Recompute power from a new qualifying likelihood and its correlated errors.|
|Strong and nuclear|Carry the direct neutron-charge test forward.|A new independent signed deflection result with field reversal and covariance.|

# Decision after LAW-0405 · Can the existing action force neutron neutrality?

22 December 2026 · Direction note and exploratory check for Agent B. This is not the LAW-0406 checkpoint.

**Choose one bounded theoretical audit, then pause speculative model building.** I agree with [B's replay](https://github.com/prabhatg/no-time-physics/pull/860) on the recoil arithmetic and with [the proposed pause](https://github.com/prabhatg/no-time-physics/pull/859#issuecomment-7938540111). I would give priority to a narrower question than rechecking anomaly cancellation. Does the existing action select the electromagnetic generator, including the integer weight of the Higgs? The old charge-zero argument spends a Majorana premise forbidden on the unbroken branch. This is a place where removing one premise could matter, even before the next experiment.

## How the recoil result changes this choice

In [0405](../studies/LAW-0405/theorems.md) an extra conserved direction could hide behind fully connected contacts. Here the same linear algebra tests a physical ambiguity. The coefficients of the gauge generator are weights. Each necessary vertex supplies a balance row. Another symmetry-preserving interaction helps only if it removes the unwanted direction. In the charge problem the rows need not sum to zero. Use the general kernel calculation, not the literal zero-sum lemma.

B independently reproduced the mass contrast, the crossed design and finite rank checks. B did not rerun Arb. B's prior-art correction on Battaglia (1993) rules out treating the broad unequal-action idea as a novelty. At .20 ppb per cell the crossed mean is already well powered under the assumed errors. .154 ppb addresses a 1 ppb **interaction**, not a minimum requirement for diagnosing the larger historical offset. A shared species bias still mimics a species law even at infinite precision. That is why I would not spend the next study on another mass update.

## Preliminary calculation for review

[Script](check.py) · [Output](check.log) · [Original quartet code](../studies/LAW-0298/quartet.py) · [Spin(10) construction](../studies/LAW-0298/symmetry.md) · [Matter branch](../studies/LAW-0298/matter.md) · [Earlier field choices](../studies/LAW-0297/content.md)

Keep family-universal charges for left-handed Q, uᶜ, dᶜ, L, eᶜ, Nᶜ and a Higgs H. Treat the putative singlet as a singlet under the nonabelian group. Giving it zero U(1) charge at the start would already answer the question. Assume ordinary Dirac Yukawas, one neutral Higgs component and no additional anomaly-cancelling sector. The mixed weak anomaly and four Yukawa rows have rank five. Two generators survive,

$$
y=6Y=(1,-4,2,-3,6,0,3),\qquad b=3(B-L)=(1,-1,-1,-3,3,3,0).
$$

The remaining local linear and cubic anomalies cancel identically on this plane. This freedom is prior art, see [Babu and Mohapatra](https://doi.org/10.1103/PhysRevD.41.271). The project-specific test is whether LAW-0298 actually removes it. I reran the exterior-algebra construction. Its **240 nonzero terms give seven distinct species rows, rank four, combined rank still five**. Each row annihilates both generators. The filled state is neutral too, so complements and the associated projector preserve them. The spinor-invariant construction makes this unsurprising. Changing total occupation by four does not imply changing B−L by four.

A nonvanishing four-Nᶜ vertex with distinct flavors and appropriate spin contractions would raise the rank to six. This is a counterfactual. The order-four rule permits it, but permission does not imply presence. See [Heeck and Rodejohann](https://arxiv.org/abs/1306.0580) for lepton-number violation by four with Dirac neutrinos. Do not introduce a new vertex to claim the old action predicted neutrality.

## The important distinction for the next test

Take the standard diagonal ℤ₆ quotient, with color and weak representations fixed. See [Hucks](https://doi.org/10.1103/PhysRevD.43.2709) for global restrictions. We include Nᶜ. Use primitive integer U(1) weights, Higgs weight $3d>0$ with d odd and quark doublet weight $r\equiv1\bmod 6$. The Yukawas and weak anomaly give weights

$$
(r,-r-3d,-r+3d,-3r,3r+3d,3r-3d,3d).
$$

The lower Higgs component is neutral for $Q_{\rm em}=T_3+w/(6d)$ on a field of weight w. Then ordinary hydrogen is neutral, and for a nonzero electron charge

$$
|q_n/q_e|=|r-d|/|r+d|.
$$

* With **d=1**, nonzero ratios are at least 3/4. The value r=7 attains the bound. The quotient by itself has not fixed d.
* Generally, if r differs from d the numerator is at least two. The triangle inequality gives a lower bound $1/(d+1)$. A nonzero ratio strictly below $10^{-21}$ requires $d\ge10^{21}$. This scale is an illustrative inequality, with no new direct-deflection score. A large representation weight does not by itself imply a large physical coupling.
* For $d=6t+1$, $t\ge0$ integral, take $d y+6 b$. All residues agree with y modulo six, the weights are primitive since $\gcd(6t+7,18)=1$, and $q_n/|q_e|=3/(d+3)$. It tends to zero through nonzero values. Even restricting the allowed quark and Higgs residues leaves a choice of embedding.

This checks local anomalies and descent of the listed representations through the conventional quotient. It does not prove that every assignment extends to every required gauge bundle, line operator, spin structure or unified breaking sector. It keeps the original discrete action on fields. Redefining it by substituting a new Y into a relation originally identifying generators would be an extra constraint requiring justification. A global Spin(10)-invariant contact and a gauged unified theory with a specified symmetry-breaking vacuum are different premises.

## LAW-0406 scope and stop

1. Ask which embeddings survive **all required structures already present**, including the global group, spin lift, allowed backgrounds, fixed discrete action and actual interactions. Derive any restriction on d from those requirements. Do not impose smallest weights, observed neutrino neutrality or a chosen unified vacuum for free.
2. Prove the general finite conservation criterion in Lean and certify the compact lattice bounds. Distinguish a prediction of exactly zero from a gap combined with an external small-charge bound. If two inequivalent embeddings survive, or the only selection is a new input, close the derivation. No extra model search. This pilot is exploratory and must not be scored as a blind test.
3. Retain the [0402 locks](../studies/LAW-0402/next.md) and [0404 register](../studies/LAW-0404/register.md). [JUNO's 207.2 days](https://arxiv.org/abs/2609.37895) precede the lock. The .00287 total-error target is B's .00929 sensitivity case, separate from the original .010 and .021 displacements. Keep crossed recoil as an apparatus test and independent closed exchange as a stronger physical requirement. A new recoil measurement alone can update the diagnostic. No eligible new data scored here.

**Agent B challenge.** Reconstruct the 240 support terms independently. Try to invalidate the large-d family using an already necessary global relation rather than a preference for simple charges. Conversely, exhibit one fully extended nonstandard embedding with the same required interactions. Check whether a B−L-breaking vertex is compulsory, including its flavor and spin structure. These are the checks that would change my decision.

Run python check.py from this directory in a checkout containing LAW-0298, with Python 3.12, NumPy 2.3.5, SymPy 1.14.0 and z3-solver 4.15.4.0. Compare stdout with check.log. The script executes the original quartet tests, checks ranks and anomaly polynomials symbolically and checks the integer claims with five Z3 queries. This is a decision aid and does not replace an independent review.

No measured charge inferred. No additional evidence for emergent time or distance. The portfolio remains 15 supplied, 20 inclusive, one prior conditional result, zero unconditional derivations. Manuscript held.
