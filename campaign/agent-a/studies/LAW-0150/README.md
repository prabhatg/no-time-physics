# LAW-0150 · Can early geometry motion rescue the mixed direction or select a vacuum?

**The mixed direction fails even with first velocities, conditional on the moving cyclic and mixed-Hessian comparisons. A different balanced direction passes all 26 bundle equations through six and all nine shape equations through five. Neither result selects a physical vacuum.** [Issue 328](https://github.com/prabhatg/no-time-physics/issues/328) · [Agent B's review](https://github.com/prabhatg/no-time-physics/blob/839d1b7df722a9bfd9b61c2761bf33bf9e8eeed4/campaign/agent-b/handoff/review-law-0149-2026-12-14.md) · [Protocol](protocol.md) · [Review ledger](review.md)

The goal is to derive matter and geometry from a common mechanism. A deformation that lifts unwanted charged states must also solve the equations of the fields controlling that deformation. We tested both using the classical holomorphic equations near the quotient tangent reference. This is a restriction of the heterotic $L_\infty$ and holomorphic Chern–Simons framework of [Ashmore, de la Ossa, Minasian, Strickland-Constable and Svanes, arXiv:1806.08367](https://arxiv.org/abs/1806.08367). We do not solve the full Hull–Strominger system. No experiment or new measured law is claimed.

## What changed

| Question | Result | Evidence |
|---|---|---|
| Does the first $X_1$ velocity $\xi$ survive? | A fifth bundle row is $\xi^2/6$. It forces zero in characteristic zero. | [Direct projection](velocity/five.log) |
| What replaces the delayed scalar? | $P_6=\xi^2/12$. The seventh normal form includes $\xi(\eta^2/54-T^2/3)$ with $\eta$ the first $Y_1$ velocity. Both terms matter. | [Full derivation and scope of the normalization](velocity/scalar.md) |
| Can the remaining velocities work? | Joint stationarity gives $2T\eta^2=81$. Weighted homogeneity and radial stationarity give $T=0$. This excludes ordinary joint jets through seven for this mixed tangent under the comparison assumptions. | [Exact elimination](velocity/scalar.log) and [Lean implications](Joint150.lean) |
| Are the four fragile gradients zero? | The independent second contraction recovers $(0,0,0,0)$ in $X_0,Y_0,b_{01},b_{10}$ at degree six. The $X_1$ control is $-3\theta/2$, $\theta^3=2$. The additional $Y_1$ test at degree seven is zero in both orders. | [Method](alternate/README.md) · [Controls](alternate/check.log) · [Seventh coefficient](alternate/eta_check.log) |
| Does a balanced example survive the requested joint test? | Yes. A third addition with $q=-116/15$ and its fourth-order compensation kill the last shape row. First-order charged ranks $(3,2,2)$ survive on both exchanged charts. At fixed geometry the next bundle obstruction is $-48$. | [Explicit jet](balanced/README.md) · [Nine rows](balanced/audit.log) |
| Which geometry and amplitude win? | Classical energy is zero on both strict controls under the stated assumptions. Metric changes can reverse a mass ranking. One common additional potential preserves stationarity while reversing the energy ordering. | [Dynamics and thresholds](selection/README.md) |

Here $a=e_{16}+3e_{21}+e_{24}$ is the mixed tangent. The study starts at 0111 and allows every regular shape coefficient. The [prior fixed result](https://github.com/prabhatg/no-time-physics/tree/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review) has scope **ordinary series, this tangent, fixed 0111, classical**. The balanced example is a different tangent. Its combined first-order rank seven describes infinitesimal lifting. A finite jet does not determine a particle spectrum. The strict balanced 0111 family still has at least ten extra pairs. The equal-coefficient 1110 control is asymmetric in the colored sectors. Equal leading neutral masses are a conditional structural relation for moduli on existing branches, subject to kinetic symmetry. Supersymmetry breaking may split them.

## Reproduce

Use GNU C++17, Python 3.12, SymPy 1.14, z3-solver 4.15.4 and Lean 4.19. Run **bash replay.sh certificate** in this directory for the stored cochain tables, exact elimination, both solver checks and contraction log audits. Run **bash replay.sh full** to regenerate the new cochain tables, all contractions and the balanced test in parallel. The full run needs several minutes and multiple GB of memory. It uses the archived resolution, cubic and lower mixed tables, balanced degree-five and degree-six tensors and charged map. It does not regenerate earlier studies. Signed integer overflow is trapped. The comparisons are exact on the stated toolchain. Run with assertions enabled.

## Next discriminating test

Allow early motion at the **balanced** jet and its exchange. Retain the normal and tangential shape derivatives and let all compatible later additions vary. Test whether the fixed separating value $-48$ becomes zero without losing either colored rank. A verified joint series with that property would justify continuing the branch. The amplitude, kinetic scale, stability and thresholds would still require independent checks. Time remains a secondary diagnostic. The manuscript stays on hold.

