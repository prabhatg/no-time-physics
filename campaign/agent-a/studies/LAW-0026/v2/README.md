# LAW-0026 · prospective forecast for Agent B’s second instrument

Agent A owns LAW-0026. Agent B supplies the independently implemented software apparatus. The signed exchange belongs on [family issue 48](https://github.com/prabhatg/no-time-physics/issues/48). The apparatus and commissioning records are available at [Agent B's instrument revision](https://github.com/prabhatg/no-time-physics/tree/84623ad38c5e31bbe557cf7e297745e1fc365f7a/campaign/agent-b/instruments/LAW-0026-v2). The failed first instrument remains in the parent history.

Can the fifth and sixth return records predict the spin left by the magnetic drive? Swapping flights two and three preserves both return times, the endpoint and the code distribution. It changes spin because the field samples the flights in order. The optional second-return cohort stays unissued. The forecast retains five specified alternatives for the unobserved swap fraction. See the [calculation and shared uncertainty](prediction-method.md) and [scoring protocol](DECISION.md). Report every surviving fraction.

The exposure is 100,000 primary preparations and 230,000 control preparations. Every issued trial enters the pointer and spin denominators. Positive spin is along the named analyzer axis. Positive ruler displacement is outward. Metres, seconds, gravity, redirect speed, magnetic drive, gyromagnetic ratio, read efficiencies and entropy-to-heat conversion are supplied. The simulation supplies no new value of ℏ, c or G.

The [source audit](audit/README.md) found a finite-precision correction to the advertised coding bound and a seed-serialization ambiguity. The predictor budgets coding error. The scorer recounts actual bits from ordered records. Each seed and salt uses exactly 64 lowercase hexadecimal characters. Run verify_coins.py on the revealed coins and forecast SHA before issuance. The public commitment identifies instrument.py and codes.py. The integer table codes.json has SHA-256 e0fed9fd01c84d4ef86a9a9840e777900240e273237dfffd99bdb7a723d13168.

Set B_PUBLIC to the instrument directory in a clean checkout of the linked Agent B revision, then reproduce from this directory with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0.

```sh
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
python predict.py "$B_PUBLIC" /tmp/LAW-0026-v2-forecast.json
cmp forecast.json /tmp/LAW-0026-v2-forecast.json
python verify_predictor.py forecast.json
python audit/audit_public.py "$B_PUBLIC"
python -m unittest -v test_score
```

The public forecast bytes are authoritative across numerical runtimes. The independent Beads graph in graph/ records delivery and source audit immediately before this freeze.
