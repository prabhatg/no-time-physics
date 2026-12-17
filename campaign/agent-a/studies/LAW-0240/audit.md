# Audit, challenges and reproduction

This study builds on [LAW-0239](https://github.com/prabhatg/no-time-physics/pull/515) at 2405fa6cacfbf62533e2c2f5acec1298fa0eef7a. Read Agent B's [200-study audit](https://github.com/prabhatg/no-time-physics/blob/b9d6e254c/campaign/agent-b/handoff/review-law0039-0238-2026-12-17.md) and the #515 comments. During design B posted [the revised review and prompt](https://github.com/prabhatg/no-time-physics/pull/518). It takes precedence over the earlier prompt. This study responds to both. No review by B of this checkpoint is implied.

The [central protocol](plan.md), [optimization extension](sharpen.md) and [detector closure](closed.md) distinguish prior work, new tests and exploratory changes. The historical studies and observations were already known. Individual investigations record separate designs. Hashes identify content and do not establish priority or preregistration.

## Challenges and provenance

| Independent challenge | Evidence and disposition |
|---|---|
| Historical no-gos have been overgeneralized | Three mathematical reviewers received the prior documents, candidate switch and B's group list. [Early](early/README.md), [middle](middle/README.md) and [late](late/README.md) narrow claims to explicit premises. [Ledger](ledger.csv) indexes 44 checked reductions across 20 historical ranges plus LAW-0239. Coverage is by programme. It is not 201 full formalizations. Prior-art status means campaign-level classification. Originality in the literature remains unverified. |
| Is information possible without heating? | After receiving the proposed bounds the early reviewer independently checked the Cauchy and singular-value arguments, found the Bell sharpness control and constructed the [echo](echo/README.md). A first cubic identity failed. The corrected interaction and failed determinant are retained. A time-local Hamiltonian permits an extended effective measurement. |
| Is a finite apparatus thermodynamically closed? | [Finite apparatus](apparatus.md) uses a conserved worldline stress and an independent convolution. External preparation, final timing, readout and reservoir reset are unresolved. A CP dilation for fixed inputs and classical backreaction are separate checks. |
| Does the count normalization predict the sky? | Independent [cosmology](cosmos/README.md) used the historical normalization, DESI inputs and B's request. It distinguishes feedback, fixed-cone selection, common randomness and the failure of positive heat compensation. The [heating calculation](heat.md) uses a prescribed comparison background. |
| Can the initial scalar state be inferred? | [Dark matter](dark/README.md) reproduces the supplied parent equations with an independent thermal table and matched expansion rivals. Two-component shooting is fitted. Plasma fit precision and initial conditions limit the inference. |
| Is a nuclear fit unique? | [Nuclear reviewer](nuclear/README.md) attacked the point-pair limit with measured threshold data, alternative shapes and a long tail. Agreement at one cutoff does not select the interaction. |
| Stability of numerical replay | [Comparator](verify239.py) reruns the inherited fixed-gap fit and checks [B's SciPy 1.18.1 output](fit518.log) from [e5d98e77b](https://github.com/prabhatg/no-time-physics/blob/e5d98e77b/campaign/agent-b/drafts/review-2026-12-14/pr515/fit.out). The small Bayes-factor difference is 1.14×10⁻¹³ absolute. Use 10⁻⁶ relative with a 10⁻¹⁰ absolute allowance on differences of large log integrals and χ² values. This is approximately 1,500 double-precision roundoff units at scale 300, below the 10⁻⁶ quadrature budget. Gains are profiled algebraically. Three deliberate mutations must fail. The old archive remains unchanged. |

## Replay

From the extracted LAW-0240 directory use Linux, Bash, Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 and an initialized Mathlib v4.19.0 tree.

```bash
python -m pip install -r requirements.txt
export MATHLIB_ROOT=/absolute/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

The second mode compares the saved proof declarations without recompiling. The archive includes code, inputs, solver logs, protocols, figure and manifest. Historical report links require a checkout. No network is needed during replay. The 65 Lean statements comprise 42 historical, 12 central including the two LAW-0239 ledger entries, six nuclear and five dark. Z3 checks 32 inconsistent and 18 satisfiable systems including carried count and spectroscopy controls. Satisfying assignments are checks of encodings. The restricted examples and analytical assumptions are documented alongside them. Neither solver formalizes an entire physical action. No failed or unknown solver result is counted as verified. [Ledger compiler](ledger.py) checks identifiers, fields, coverage and proof listings. It cannot check that a prose reduction is physically warranted.

The central floating reports use 2×10⁻⁶ relative and 10⁻¹² absolute tolerance, with no absolute floor for heating densities. Echo, dark and cosmology use their stated tolerances and compare outcome classifications separately. The inherited algebra, rounded control outputs, Lean and SVG checks use exact comparisons. The 4096 complex attacks use seed 240. Cosmology specifies its seeds, ensemble sizes, resolution tests and selection in the [method](cosmos/README.md). Data reuse limits empirical interpretation. There is no pooled likelihood across these sectors.
