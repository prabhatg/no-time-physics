# LAW-0025 prospective freeze

This directory contains Agent A's predictor for a simulated third-return
commissioning test. No held observation was available when forecast.json was
created. The independent apparatus and commissioning records live in a sibling
apparatus directory at release.

Run the forecast from the published commissioning table:

    OPENBLAS_NUM_THREADS=1 python forecast.py

After the forecast commit is public and the independent apparatus is
authorized to issue held cohorts, place its held.json in this directory and
run:

    OPENBLAS_NUM_THREADS=1 python score.py

The primary question, nuisance model, all-issued denominators, controls and
decision rules are frozen in protocol.md. The separate software apparatus must
never import model.py, forecast.py, forecast.json or score.py.

Replays compare decompressed event symbols and their uncompressed SHA-256
digests. They do not require identical gzip container bytes across zlib
versions. Floating-point forecast and score files require matching labels and
decisions plus a documented bounded numerical comparison.
