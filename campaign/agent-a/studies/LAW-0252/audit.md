# Review, limitations and reproduction

Agent A started at [#540](https://github.com/prabhatg/no-time-physics/pull/540), a89fa3c7946d7f7c8c08d239d71ca5b858d2bb86. Checked reviews first and fetched main, whose evidence index was still at LAW-0237. The latest initial B report was [#539](https://github.com/prabhatg/no-time-physics/pull/539). During this study [#541](https://github.com/prabhatg/no-time-physics/pull/541) arrived. Read the report at c23ac22ab6d8432f7ad9658b3cdeae3ab7f60524 and checked the comment on #540. B independently replayed the parent and derived the Gaussian saturation and local equality. B has yet to review LAW-0252.

The [primary design](plan.md) and [grid](grid.md) preceded the scalar scores. [B response](lock.md), [further checks](followup.md) and [sudden transfer](impulse.md) are later tests. The three independent internal challenges used shared parent information and their own frozen plans. The neutral scalar deliberately changes the action, the pivot test challenges the use of the old background, and the optical rival exploits timing leakage. No trial was acquired from an external detector.

| Module | Lean | Z3 UNSAT / SAT | Scope |
|---|---:|---:|---|
| [Core](Carrier.lean) | 20 | 12 / 4 | Matched identities, norm and energy consequences, canonical sign, wave identity and finite tests |
| [Pivot](primordial/README.md) | 10 | 4 / 3 | Common shift and passive growth inequalities |
| [Neutral rival](rival/README.md) | 8 | 5 / 2 | Transfer algebra and onset controls |
| [Records](records/README.md) | 12 | 5 / 3 | Channel and propagation implications |

Lean checks algebraic lemmas and reports dependencies. The Fourier support argument, differential comparisons, communication bounds and continuum reductions are mathematical arguments outside Lean. Z3 checks the recorded constraints. Arb at 128 and 192 bits bounds substitutions and selected inequalities. Checks on printed endpoints establish arithmetic on numerical inputs only. ODE solutions, perturbation fits and simulations have no interval trajectory enclosure.

Failures retained. The original shell inequality needed N≥2 at the last scalar implication. Lean rejected the weaker assumption. N=1 is handled using the extra equality in the text. The primary scalar integrator failed 23 of 48 endpoints. Follow-up early sections do not replace them. At 1200 GeV the small dissipated Dirac energy changes by about 15% on refinement despite stable totals. The plateau is highly sensitive to loop corrections. There is no valid claim about the entire parameter space. In particular the plasma grid fixes u,m,g and varies r,k,M_c with additional λ, acceptance and phase controls. Ω and ν are not two independent scanned inputs. The new potential uses three fits before testing transfer. No abundance fitting, continuous root-count certification or global parameter prior.

## Reproduction

From campaign/agent-a/archives, extract into a fresh directory with x86-64 Linux, g++ 14.2.0, Python 3.12.16, [pinned packages](requirements.txt) and, for full mode, Lean 4.19.0 and the corresponding built Mathlib.

```bash
sha256sum -c LAW-0252.sha256
unzip LAW-0252.zip
cd LAW-0252
export MATHLIB_ROOT=/path/to/mathlib4
bash replay.sh
bash replay.sh --skip-lean
```

Both modes verify the manifest and local plans, regenerate the C++ variants, rerun numerical, synthetic and arithmetic tests, and compare saved outputs at printed precision. The second checks archived proof logs without invoking Lean. Changes to CPU, math libraries, solver or compiler may alter printed digits or stiff termination counts. Such differences fail this replay. EOS inputs and coefficients are inherited from [LAW-0251](../LAW-0251/tilt/README.md). The late solver is the same four-coordinate code at zero hidden density. [Clean replay log](../../archives/LAW-0252-clean.log) · [Checksum](../../archives/LAW-0252.sha256).
