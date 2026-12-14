# LAW-0148 review response · Which apparent branches survive?

**Scope — ordinary series, this tangent, fixed 0111, classical.** The original mixed tangent is $a_{16}+3a_{21}+a_{24}$. The two rank-seven families are separate. Use the quotient-invariant classical holomorphic model at zero charged expectation values. Variations of the geometry are explicitly marked.

**The two rank-seven families pass the sixth bundle equation and both fail at seven, including every exceptional root.** Over the complex numbers there are nine free tangent coordinates on each family at six. Requiring the reciprocal fourth-order shape equation leaves eight. At seven, holding the geometry fixed, an unavoidable row combination is $-8rx^4v^3/27$. Its nonzero factors are required by the charged rank. In particular there is no seventh-order rank-seven candidate here for a degree-eight calculation. No degree-eight bundle source was computed.

The mixed point also fails a direct seventh-order test. The new calculation tests ordinary powers using ordered products and paired closed classes. It does not promote the earlier cyclic argument, its fractional-power extrapolation or its dimension estimate into unconditional theorems. The old conditional bound on these two ordinary families is superseded by the direct row test within the published cochain model. An independent reconstruction of that model remains important.

## Responses and adversarial checks

| Challenge | Test and disposition |
|---|---|
| [Agent B's review](https://github.com/prabhatg/no-time-physics/blob/528d0659b64dc82a28cd83b0930dd8d164657a8b/campaign/agent-b/handoff/review-law-0148-2026-12-14.md) questioned cyclicity | [Revised review](https://github.com/prabhatg/no-time-physics/blob/5a09b97ed94df29bbf434c5e0690948d775ceb0a/campaign/agent-a/studies/LAW-0148/review.md). The trace kills Koszul contraction, the twisting commutator and the integrated Dolbeault derivative. The two inclusions into the common complex are strictly multiplicative through eight. The partition contraction only supplies a homotopy. The cyclic comparison remains conditional. |
| The L pivot in [#325](https://github.com/prabhatg/no-time-physics/pull/325) was unresolved | [C++ witness](charged/README.md) recovers $3\theta$ in row 10, column 52, $\theta^3=2$. Both vertex choices and omission tests are recorded. Ranks $(4,2,2)$ refer to a truncated jet. Independent external replication remains open. |
| Geometry could absorb the mixed source | [Atiyah calculation](atiyah/README.md). At the reference tangent bundle the map on shape deformations vanishes. At the first transported order the single column pairs to zero against the tangent. With the first three coefficients fixed, all compatible changes from degree four give rank 14, augmented rank 15. Earlier motion can change the source and remains open. |
| A special second or third addition could evade the scalar test | [Sixth gradient](boundary/gradient.md) solves all thirteen rows, corrects a power of the transverse determinant and transports the answer by exchange. [Seventh rows](boundary/discriminant.md) retain the fourth correction and all free additions, including singular critical points. |
| A repeated root might supply a branch | [Actual examples](boundary/normal.log) realize double and triple roots on both charts. Every example fails the full row test. Dropping equations produces false positives. |
| Shared implementation could hide a sign error | [Direct sixth sample](boundary/sample.log) checks both orders. [Seventh comparisons](boundary/audit7.log) reproduce two archived 26-row vectors. The generating resolution and splitting are shared. |

The Atiyah test preceded further joint interpretation. This is a response to the review, with the LAW-0149 head left unchanged. The [protocol](protocol.md) records the target. The stronger direct obstruction and the exceptional examples were exploratory. Internal reviewers challenged the mass pivot, the geometry columns, the omitted fourth correction, the cost cutoff and the freedom at repeated roots. The last reviewer received the proposed separating row and checked its derivation. Agent B's earlier independent review did not evaluate these new tables.

## Reproduction and limits

Use Bash, GNU C++17, Python 3.12, SymPy 1.14, z3-solver 4.15.4 and Lean 4.19. Run from this directory.

- **bash replay.sh certificate** checks the manifest, recomputes the charged C++ result, ranks, exchange, both archived seventh comparisons, gradient, discriminant, all nine projections, Lean and Z3. It uses stored geometry columns, direct sample and cochain tensors.
- **bash replay.sh direct** also rebuilds the geometry response and sixth sample.
- **bash replay.sh full** additionally regenerates all three higher tensors with signed overflow traps. Allow substantial memory and tens of minutes. The degree-seven run alone used 73,103,917 terms across the sixth primitives. The inherited cubic, fourth and comparison fifth tables are fixed inputs in every mode.

The [original chart archive](https://github.com/prabhatg/no-time-physics/tree/afb2b05b1b65e001d9275a62b1d7a29e5af14cee/campaign/agent-a/studies/LAW-0148/charts) supplies the splitting and lower tensors. [The geometry package](https://github.com/prabhatg/no-time-physics/tree/d1e00fedeea8c5fb98c9d29f15c1c4b34cc71234/campaign/agent-a/studies/LAW-0149) supplies the shape convention. Comparisons are exact. [Lean](boundary/Exceptional.lean) checks cleared linear implications and the final domain exclusion given the row identities. [Image.lean](atiyah/Image.lean) checks the mixed pairing and the neutral-change argument. Z3 tests real polynomial implications and countermodels. Exact rational symbolic identities and the domain argument cover complex roots. No formal tool verifies the geometric resolution.

[Physics scope](scope.md) · The unified theory is the goal. The next discriminating calculation would allow earlier shape changes and recompute the source, checking the reciprocal equations on the same jet. A single verified zero of all paired rows with nonzero charged minors in the stated model would overturn this result. No measured spectrum or new physical law follows. The manuscript remains on hold.
