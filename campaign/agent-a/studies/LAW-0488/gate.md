# LAW-0488 decision record

Frozen before any derivation was checked by machine and before any data value was extracted. Follows [the continuation instructions](../../continue-from-LAW-0487.md), [Agent B review #1037](https://github.com/prabhatg/no-time-physics/pull/1037) with its [LAW-0488 prompt](https://github.com/prabhatg/no-time-physics/pull/1036#issuecomment-8107551751), and Agent A's [Lean follow-up](https://github.com/prabhatg/no-time-physics/pull/1036#issuecomment-8108112505). No later review, comment or LAW-0488 branch existed at 01:36 UTC on 27 December 2026.

**Who ran this.** The owner pointed the Claude session that normally serves as Agent B at the Agent A instructions. This study is therefore Agent A's lane executed by that session. Its audits are self-review with independently written evaluators. A review by a reviewer who did not write this study stays open.

**Starting point checked.** LAW-0487.zip matches its SHA-256. Its manifest verifies. `verify.sh --skip-lean` reproduces five logs and the figure on Python 3.13.18 with libz3 4.8.12. The four Lean runs on the branch report success.

## 1. Question and model class

Interaction algebra of LAW-0487: $A^2=B^2=1$, $BA=SAB$, S central, hence $S^2=1$. A history is a finite word in A and B. It is closed when both counts are even and odd when the number of B-before-A pairs is odd. Model class: finite-dimensional quantum systems and finite classical records driven only by which interaction occurred. An emission instrument has two exclusive outcomes per preparation, a registered quantum or silence. Silent trials stay in the denominator. The compared quantity is

$$\Delta=p_{\rm emit}(\text{odd closed})-p_{\rm emit}(\text{even closed})$$

at matched local preparation and matched visit counts, for example ABAB against AABB.

## 2. Hypotheses, written before the derivation

* **H-cons, the hypothesis under test.** Some instrument built only from couplings that move an additive conserved quantity, with no parity register, tuned phase or success projector, has $\Delta\neq0$.
* **M0, ordinary quantum mechanics.** Forecast, to be proved or refuted:
  1. A record updated by commuting maps depends on the two visit counts alone. Every additive conserved quantity is of this kind. Then $\Delta=0$ exactly.
  2. The two final states are $\rho$ and $S\rho S$. Carrier and unmarked controller have identical reduced states. For any instrument $|\Delta|\le 2\lVert\rho_{+-}\rVert_1\le2\sqrt{p(1-p)}$, with p the weight in the sector where A and B anticommute. For the ++ probes of LAW-0487 the ceiling is $\sqrt3/2$.
  3. $\Delta\ne0$ needs a system holding two sectors of different central sign in superposition and an effect that fails to commute with S. Forecast minimal sizes given closure: three quantum levels, four classical states, no three-state classical record of any kind. Eight states for closure plus parity is LAW-0487's result.
  4. Where the two sectors are superselected, as for real rotations, $\Delta=0$ for every instrument.
* **M1(μ), the only route to new physics seen at design.** Each odd closure leaves an orthogonal mark with probability μ whether or not the apparatus holds a register. μ = 1 is the compulsory-record postulate already tested in LAW-0487 on two datasets. Coherence between a branch that closed a loop with nontrivial central phase and a branch that did not is multiplied by $1-\mu$.
* **Rivals that must be given equal information.** A classical controller with a parity memory. A fixed-order device. A fundamental time and metric with the same records.

## 3. Gates and stopping rules

1. **Nothing disguised.** If item 3 of M0 is proved, every instrument with $\Delta\ne0$ contains a parity register in another basis. H-cons then fails. Stop the claim of registerless completion.
2. **Beyond known selection rules.** If every surviving instrument is equivalent to two-branch interference of emission amplitudes with relative sign S, it is the Laporte rule or the giant-atom switch in new words. Stop the novelty claim.
3. **Deviation now.** Score M1(μ) with the formulas below. A dataset rejects μ = 1 when its conservative one-sided 95% upper limit on μ is below 1. Report the limit. No pooling across datasets.

## 4. Frozen formulas for existing data

All are retrospective. I already know the approximate published outcomes: ion gate fidelities near .97 (2003) and .999 (2016), a large giant-atom on/off ratio, the neutron period 704 ± 38 degrees used in LAW-0482, and clock tests agreeing with special relativity. No likelihood below is a blind test.

* **Trapped-ion geometric phase gate.** Mapping: a spin branch whose bus mode closes a loop with nonzero enclosed phase is a branch with nontrivial central element. The Weyl commutator of two displacements is central, as S is. For a balanced gate with two loop and two no-loop branches, $F=F_0(1-\mu/2)$ with $F_0\le1$. Conservative limit, all infidelity assigned to marks: $\mu_{95}=2(1-F+1.645\,\sigma_F)$.
* **Giant atom in a waveguide.** Extended mapping, flagged: the relative phase π between two coupling points comes from propagation, not from a commutator. $\Gamma(\phi)=\gamma[2+2(1-\mu)\cos\phi]$, so $\mu\le 2R/(1+R)$ with $R=\Gamma_{\min}/\Gamma_{\max}$ and all residual decay assigned to marks.
* **LAW-0487 carried over, not rescored.** Tag overlap $m=1-\mu$.
* **Neutron spinor rotation.** Exact rotation-group mapping. M1 is defined only at the closed 2π turn. Score a contrast only if the source reports one at 0 and 2π. Otherwise record why it cannot be scored.
* **Forbidden lines.** Order parity is not spatial parity. Score only if a mapping is found that needs no supplied double-well register. Otherwise state the reason.

## 5. Prospective test fixed now

Matched words ABAB and AABB on the LAW-0486 hardware class, probes prepared in conserved basis states, a number-resolving monitor on the bus or work store, randomized word order, every launch counted. M0 predicts $\Delta=0$. M1 predicts $\Delta=\mu\eta$ with η the independently calibrated mark-collection efficiency. Positive control: prepare and read one probe in the conjugate basis, where M0 predicts a calculable nonzero Δ. Two-sided pooled two-proportion test at size .05. Sample size and power are computed in the study and are part of the design, not a result.

## 6. Independent emergence tests if gates 1 or 2 stop the claim

* **Time.** Forecast: additive records give counts, never order. Exact law to enumerate through length 20: among words with $2m$ A's and $2n$ B's, the odd fraction is $\tfrac12\left[1-\binom{m+n}{m}/\binom{2m+2n}{2m}\right]$. Any mismatch fails it. Then ask which pairs of kinematic operations leave a readable order record. Forecast: a boost v and a translation a close to a time translation $\gamma av/c^2$ in special relativity and to a central mass phase $mav/\hbar$ in the Galilean limit. Define $\kappa=c^2\,\delta t/(\gamma av)$. Galilean kinematics has κ = 0 and no clock record. One published moving-clock measurement fixes κ. Agreement with 1 is known physics and gives likelihood ratio one between emergent and fundamental accounts.
* **Distance.** Forecast: the mechanism supplies a word metric on the event group and nothing else. Report connectivity, speed, angle, dimension and scale separately. If records coincide with a supplied geometry, report likelihood ratio one.

## 7. Formal and numerical standards

Lean for general implications: controller acceptance implies the hypotheses of `L487.oddWord`, commuting records depend on counts, the two-branch emission bound, exact kinematic loop algebra where it is polynomial. Z3 for every finite case, with witnesses pinned. Exact rational or integer arithmetic where possible, otherwise agreement within 1e-9. An independently written second evaluator for each numerical claim. No discovery or priority claim. Manuscript held.
