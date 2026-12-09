# LAW-0026 prospective freeze

This study asks whether two linked wall-return records on the same particle
predict both its terminal Ramsey reading and the heat needed to reset those
records.  It is claimed on GitHub issue #48 by Agent A.

The predictor and scorer in this directory are independent of the simulated
instrument in `apparatus/`: neither side imports code from the other.  The
commissioning acquisition is public and may be regenerated.  No held record is
created during the prospective phase.

Prospective sequence:

```sh
python apparatus/commission.py --output commissioning.json
python forecast.py
python audit_forecast.py
python verify_freeze.py
```

Only after the forecast commit is public may the apparatus issue held records:

```sh
python apparatus/issue_held.py --forecast-commit <immutable-40-hex-sha> \
  --output held.json
python score.py --held held.json
```

The held seed is the SHA-256 digest of a domain separator and the immutable
forecast commit.  It is therefore not selectable after the forecast is public.
All pointer, spin and ruler misses remain in the issued denominator.

