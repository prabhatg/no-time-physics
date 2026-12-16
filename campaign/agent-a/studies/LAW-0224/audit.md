# Verification, challenges and replay

We fetched main at 71d19723d50483525dafd29dcb1c5aaab843eaa0 and read [Agent B #481](https://github.com/prabhatg/no-time-physics/pull/481). That review covers LAW-0221 and LAW-0222. The recovered LAW-0223 local commit 4e26c9232 and published 4915d7d76 had identical Git trees. We used the published parent, verified its archive d707309a721d22e9468a75d52f6bb69510f0df07cfce7d98e92afc38589b9b17 and passed a full fresh replay with Lean. [PR #482](https://github.com/prabhatg/no-time-physics/pull/482) was opened to complete the prior handoff. There was no newer review at the last prepackaging check.

The [primary protocol](plan.md) was committed before numerical scoring, after initial analytical objections. The [follow-up](extensions.md) and [bound tests](bound-plan.md) use local hashes and are exploratory. All measurements here are synthetic. The calibrated numerical inputs are test cases, not a fit to physical data.

## Adversarial checks

Two independent internal reviewers saw the previous pulse and exposure studies and the proposal to switch amplitudes. They are distinct from Agent B. No experimental blinding was performed.

| Challenge | Disposition |
|---|---|
| Mathematical reviewer constructed a co-modulated invisible source at any smaller coupling, and a linear-profile inverse. | Exact clone retained in [theory](theory.md). A change of initial slope between settings was a confound for the linear profile. Use common zero slope here. |
| Physical reviewer independently found the same degeneracy and challenged repeated reset, aperture and charge references. | Separate prepared patches and separate charged references specified. The integrated stress screen fails for a unit probe at minimum aperture. A finite gravitating instrument remains open. |
| Physical reviewer supplied a sign-selective loss law and coordinate-dependent thinning. | [Tests](detector.md) reproduce both attacks. Secret routing helps only with downstream port loss. |
| Mathematical reviewer rechecked the new sharp bound after seeing the code. | The single-pulse endpoint is attainable for two summaries. Dense data require arbitrarily small intervals and an essential infimum for nonsmooth fields. These qualifications are included. |
| Internal re-evaluation of calibration, precision and numerical convergence | Exact triangular sums versus symbolic integration, Bernstein derivative certificate, Bessel series versus Arb, and separate Gauss quadrature plus monotone inversion. The order design uses a bound, not a sampled large order. |

The initial 192-bit Bessel calculation could not separate very close alternating sums. Raising precision to 640 bits resolved the diagnostic. Arb generic powers on a coordinate difference enclosing zero produced a nonfinite intermediate in the arm panel. Explicit multiplication resolved it. An early algebraic drift witness exceeded the intended quadratic stress budget. The published 1/320 witness is physically realizable by moving a third of that component. The analytic gates and negative results are retained.

## What the checks establish

[Flux.lean](Flux.lean) and [axioms](Flux.log) cover 14 statements. Source, moment, response, switched and nested verify the polynomial steps. Clone, bound and identifiedSet handle pointwise positive hidden contributions. Blind and adversary check sign decoding. Error and sensitivity check scalar inequalities. Capacity and centroid verify finite weighted implications. The continuum sharpness proof, field equations, concentration and causal interpretations are analytical arguments outside Lean.

[Z3 queries](checks.py) use quantifier-free nonlinear real arithmetic. [Log](checks.log) retains satisfiable witnesses and exclusions. The doubled-charge query checks a compatible algebraic scaling, while the actual all-charge equivalence follows from the unchanged background and potentials. The solver does not derive the wave equation. [Score calculations](score.py) use rationals and Arb. [Sharp bounds](bound.py) use rational polynomial integrals. The extra complex quadrature is diagnostic. [Sign trials](instruments.py) use NumPy PCG64 seed 224 and SciPy. All design entries use the same K=1. The [figure](figure.svg) reads high-setting rows from [bound.log](bound.log).

## Reproduce

Use Linux x86-64, Python 3.12.16, [pinned packages](requirements.txt), Lean 4.19.0 on PATH and a built Mathlib v4.19.0 with dependencies. In the repository's campaign/agent-a/archives directory run

```sh
sha256sum -c LAW-0224.sha256
work=$(mktemp -d)
unzip -q LAW-0224.zip -d "$work"
cd "$work/LAW-0224"
export MATHLIB_ROOT=/absolute/path/to/mathlib4
bash replay.sh
```

The [driver](replay.sh) checks hashes, recompiles the Lean source without substitutes, rejects proof gaps in the axiom report and compares outputs including all sign draws. The pinned replay uses byte comparison. Changes in Z3 witness ordering, random number libraries or numerical formatting on other platforms require inspecting differences. The [archive hash](../../archives/LAW-0224.sha256) and [clean replay](../../archives/LAW-0224-clean.log) reside beside the ZIP. Links to earlier studies require the repository.
