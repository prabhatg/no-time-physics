# Reproducing LAW-0481

Compiled on the branch with [Lean 4.19 and Mathlib](https://github.com/prabhatg/no-time-physics/actions/runs/51683565054). The [first compiler run](https://github.com/prabhatg/no-time-physics/actions/runs/51683322584) failed to turn a weak inequality and disequality into a strict inequality automatically. The successful revision supplies that step explicitly. No proof placeholder. The archive includes the successful reports.

From campaign/agent-a/archives, with Lean 4.19.0 and the corresponding Mathlib on LEAN_PATH and Python 3.12 available, run

```bash
sha256sum -c LAW-0481.sha256
d=$(mktemp -d)
unzip -q LAW-0481.zip -d "$d"
cd "$d/LAW-0481"
python3 -m venv "$d/env"
source "$d/env/bin/activate"
python -m pip install --no-deps -r requirements.txt
bash verify.sh
```

Use --skip-lean for the numerical replay with a separate compiler run. Every file in the study except MANIFEST.sha256 is hashed in that list. A temporary directory keeps replay outputs separate. Figures and logs are compared byte for byte with the pinned environment. Relative links to older reports resolve in the repository.

* [Lean source](Work.lean) and [reports](Work.log). Nineteen declarations. Theorems gram and positive check arbitrary finite real Gram factors and complex coefficients split into real and imaginary parts, applicable at every particle number after the analytical vector construction. Others cover the remainder, scalar capacity argument, signs, binary gap, grouping, inference and empty window. The character classification, entropy inequalities, separator construction and laboratory transfer are analytical arguments. Lean does not check the whole physics derivation.
* [Z3](checks.py) and [results](checks.log). Sixteen quantifier-free real arithmetic checks, ten unsatisfiable and six satisfiable. Each returned model is evaluated on the asserted formulas. Window arithmetic uses exact rationals even at the copper bound. A free parameter can enter the window by construction. No unknown or timeout. The continuity check is the two-end cancellation only.
* [Exchange enumeration](exchange.py) and [table](exchange.log). All permutations for n=2 through 5, five kernels including rivals and controls. Check eigenvalues, conditional entropy bounds and tag construction at absolute tolerance 1e−10. Enumerate every three-port output. A separate exact rational binomial sum minimizes the retained-weight bound over integer cuts. Cut zero denotes the trivial bound. The laboratory example uses an exact binomial distribution evaluated numerically. No random seeds.
* [Scoring](score.py) and [table](score.log). [CSV](data.csv) contains signed fractional contrasts from the references in [data.md](data.md). Other inputs in the script include sensitivity cases, count excess and upper bounds, with provenance in the same report. Normal CDF integration checked by quadrature, and product-density marginal checked independently. The [figure](contrast.svg) uses [diagram.py](diagram.py) and the CSV. Panel B is the analytic selection example on a normalized phase axis. No article images are reproduced.

## Independent challenges

|Reviewer and supplied information|Challenge|Disposition|
|---|---|---|
|Mathematical reviewer with proposed assumptions and candidate Thoma result, no data or code|Finite-root proof and loss of uniqueness with shared parity or finite labels|[Proof and limitations](math-audit.md), [independent exact script](audit.py), [log](audit.log). The hard rank result needs less than the infinite theorem.|
|Physical reviewer with sign-weight kernel, current and preparation questions, no lithium scores|Ordinary tags reproduce every observable. Electron transfer needs capture physics.|[Physical audit](physical-audit.md). Exact observability obstruction retained. Proposed filter removes only specified tags.|
|Agent B on the preceding LAW|Consistency before size, then existing limits|[Addendum](electron.md). Nonzero target fails at size. No fit to the known limit.|
|Author checks after seeing summaries|Phase selection and failed shared helium calibration|[Data](data.md). The independent audits do not certify the fit interpretation. The entropy and compression extensions and laboratory sample size are exploratory.|
