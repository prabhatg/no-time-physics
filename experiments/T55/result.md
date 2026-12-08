# T55 · Reabsorption with a mismatched returning packet

With exact mode overlap the two phase settings reproduced T54’s source survival of 0.0784 and 1. At delay 3 they gave 0.404497 and 0.414735. The source still had the same one-contact emission probability. Almost 0.3600 of the total preparation occupied an orthogonal return mode before recontact.

## What was tested

Use the same T54 A cell at two contacts. Delay the returning envelope and set the baseband phase reference to f radians. Read excited population after the second contact. With calibrated emission p, survival = |1−p−p exp(if) exp(−d²/2)|². The orthogonal packet bypasses the second coupling. A perfectly matched single-mode clock treats every return as d=0.

The separate forecast and simulated instrument agreed on 12 of 12 frozen cases within 1e-10 probability. The maximum absolute error was 4.44e-16. The largest rival discrepancy was 0.585265 on case 12, where the instrument read 0.414735 and the competing rule gave 1. These are deterministic model comparisons. Reuses the T54 calibrated p=0.36, not a complete mechanical return. The router, delay, phase and unit bandwidth are supplied.

[Protocol and benchmark](protocol.md) · [Frozen forecast](forecast.csv) · [Instrument readings](observations.csv) · [Case errors](checks.csv) · [Figure](figure.svg) · [Replay](README.md)
