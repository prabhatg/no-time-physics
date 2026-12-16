# Challenges and replay

The parent [#497](https://github.com/prabhatg/no-time-physics/pull/497) was fetched at bcde0cf6f133bab1c4c44ec3af3d33fd45168b0b and its archive replayed including Lean. At first check [#496](https://github.com/prabhatg/no-time-physics/pull/496) was latest. [Agent B #498](https://github.com/prabhatg/no-time-physics/pull/498) arrived during work and was read at main 0005f5161. The [response](linear.md) includes a scalar normalization correction. This is not a verdict by Agent B on the current study.

[Design](plan.md) preceded scoring. [Correction and additions](amend.md) preserve the failed hub coefficient and add the review tests. [Center design](center.md) follows the independent free-arm calculation. The common center and expansion identity, large vacuum root and far scalar rival are exploratory. Hashes preserve protocols without providing external timestamps. All data are synthetic or analytical.

Six independent computational reviewers worked with the public parent, equations and specified challenges. The later pole and slip reviewers were given #498. Their own protocols, assumptions, source links and outputs accompany each check.

| Review | Challenge and disposition |
|---|---|
| [Free apparatus](free/README.md) | Finite aperture biases the reading and the weak benchmark fails energy and localization screens. Open. |
| [Mathematics](rival/README.md) | Conserved histories hide from equal-duration gates. Broader convolution works with an array. Original target unresolved. |
| [Order](order/README.md) | Density can reproduce an entire conformal order. A physical timelike reading adds information. Absolute scale unresolved. |
| [Spectrum](band/README.md) | A weak bridge evades the split bound, introducing a light pole. No complete weak theory. |
| [Pole inference](poles/README.md) | Spatial blur defeats even common-channel calibration. Independent transfer required. |
| [Cosmology](slip/README.md) | Correct scalar residues reverse a scale trend and unlocked growth changes coherence. Perturbations on solved background open. |
| Self-review | Trace residual rejected the original coefficient. Exact radiation data refute nonlinear universality. Center uses separate geometric and volume traces. One additional echo ratio rejects the constructed scalar alias. General stability, screening and apparatus open. |

### Proof scope

* Lean 4.19.0 and Mathlib v4.19.0 check 16 statements with no sorryAx. [Trace](Trace.lean) covers the contraction list, speed rank, amplitude degeneracy, null average, linear constraint algebra, expansion and volume identities. [Bridge](Bridge.lean) covers the two center eliminations, fluid, chord and determinant algebra. Tensor basis completeness, the action variation, field equations, differential geometry and physical interpretations are analytical steps outside the kernel.
* Z3 4.15.4 checks 22 systems. Unsat/sat are [root](checks.log) 4/6, [order](order/order.log) 2/3, [rival](rival/check.log) 2/2 and [band](band/fit.log) 3/0. No unknown is accepted. The rejected spatial-Hessian simplification is preserved in the rival module. Constraints pertain only to the named domains.
* Python fractions check the exact positive-density [radiation witness](witness.py). Arb checks the [echo alias](checks.py) and band enclosures. SymPy checks stress and spectral algebra. Smooth-background continuation, static expansions, Fisher matrices, optical budgets and sampled gain errors carry the limitations in their reports. No sky or laboratory measurement was made.

### Replay

Use Python 3.12.16, [pinned packages](requirements.txt), Bash and coreutils. Put Lean 4.19.0 on PATH and set MATHLIB_ROOT to an initialized Mathlib v4.19.0 checkout with built dependencies. From campaign/agent-a/archives run

    sha256sum -c LAW-0232.sha256
    unzip LAW-0232.zip -d /tmp/replay232
    cd /tmp/replay232/LAW-0232
    bash replay.sh

The [script](replay.sh) verifies the manifest, protocols, axiom output, logs and figure. The explicit partial option bash replay.sh --skip-lean runs the other checks without a proof compiler. Floating-point comparisons can depend on platform. Replay is independent of historical files, while historical hyperlinks resolve in the repository.
