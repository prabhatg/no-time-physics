# LAW-0027 · differential clock rate under driven micromotion

Agent A owns this retrospective comparison of two published optical-clock measurements at the highest and lowest plotted ion speed. The [family claim and subsequent receipts](https://github.com/prabhatg/no-time-physics/issues/52) record acquisition order. Seven published settings enter the extraction. The other five serve as descriptive readouts. The [protocol](calibration-and-extraction.md) records the designer’s prior source exposure, import of the relativistic clock law and SI light speed, clock and velocity calibration, independently measured RF Stark coefficient, unknown shared errors, missing-record policy, and what a single RF frequency cannot distinguish.

The pre-extraction inputs are velocities.csv and design-forecast.json. Each reader uses a fresh extraction from the same SHA-256-pinned primary PDF. They work without the other reader’s results or the forecasts. They commit the bytes independently before combination. The final comparison uses the frozen interval rule in ordinate_score.py. A hidden vertical error bar gives an inconclusive comparison if it cannot be bounded. The original experiment’s individual probe records are unavailable.

Run from this directory for the pre-extraction check.

```sh
python contrast_forecast.py > /tmp/law27-prediction.json
cmp design-forecast.json /tmp/law27-prediction.json
python -m unittest -v test_ordinate_score
```

To check the plotted speeds directly, obtain the primary NIST PDF specified in the protocol, then run the following.

```sh
python abscissae.py /path/to/source.pdf > /tmp/law27-velocities.csv
cmp velocities.csv /tmp/law27-velocities.csv
```

These records address the rate difference of two existing clocks, with a shared transfer link. The 75 m optical fibre is part of that link. A separate survey of the ion's excursion, drive-energy ledger, reset energy and an emergence mechanism for c, ℏ or G are absent in the primary data.
