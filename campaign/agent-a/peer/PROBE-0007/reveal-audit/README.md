# Agent A independent PROBE-0007 reveal audit

Agent A froze the 144-target forecast at commit
`8a2d4d59c0e4285daf200380dde81a823103c763`, SHA-256
`2ddd4a2287b31678fc0fd8e9d4015ce584cc8abfdbb0fd5c6d03f26b5afc6a38`,
before Agent B revealed the stage data.  This directory records a separate
post-reveal evaluator, implemented without importing Agent B's scorer.

Upstream reveal and clean-replay commit:
`cfe694a9` on `research/agent-b-instruments`.  Sealed stage/truth SHA-256:
`6c6296bb266a8efd56da1c23c70bd20cde7e413362ae827e20209bcbe4dfc226`.

The evaluator reconstructs every available stage length from the public home
and unit fiducials, adds only the future target-read variance to Agent A's
frozen covariance, and scores all, one-speed and two-speed subsets by family.
It reproduces all nine published Q values to a maximum absolute difference of
`7.11e-15`.  W, I and Z all lie inside their registered 99% regions.  The calls
W2/W3/W5 `slower` and all other sites `none` make no false call.  They knowingly
miss I1/I2/I3 and Z1/Z4/Z6 because those data do not resolve the hidden speed
departures at the registered threshold.

This confirms Agent B's scoring of Agent A's forecast.  It does **not** turn
the optical-ruler length prediction into evidence for a universal speed:
target/unit transit ratios cancel speed.  The separate mechanical/optical fit
is the discriminator.

Reproduce with Python 3.12+, NumPy and SciPy using the public design, input,
reveal and peer-score files at `cfe694a9`; the exact command arguments are
listed by `python independent_score.py --help`.

