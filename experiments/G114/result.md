# G114 · An acceleration signal and a mirror that imitates it

Three mirrors shared the same initial range and the same initial one-way Doppler factor **1.953125**. A ping sent at home tick 4 returned at **39.258789** for coasting motion, **42.962379** for +0.025 proper acceleration, and **36.765523** for −0.025. Each accelerated mirror was driven by an external force. Direct integration of the impulse and work reproduced the momentum and energy changes of the unit-mass mirror.

| Proper acceleration (inverse ticks) | Mirror's proper tick at receipt of final ping | Home return stamp |
|---:|---:|---:|
| 0 | 7.812500 | 39.258789 |
| +0.025 | 8.692051 | 42.962379 |
| −0.025 | 7.136306 | 36.765523 |

The analytic prediction used the local null coordinates of an accelerated worldline. For home emission u the return is 24 + K²u/(1−αKu). The Cartesian evaluator integrated position, momentum and proper time and found each incoming ray's intersection with the mirror. Dividing successive reception gaps by emission gaps tests a change in two-way timing, even when the reference echo and its instantaneous slope agree.

A coasting transponder reproduced **all five** positive-acceleration home returns by holding each nonce for a different nonnegative interval. The final nonce required **1.896238 mirror ticks** of storage; an immediate accelerated mirror recorded zero storage. The equivalent delays become negative on the negative-acceleration branch, outside this coasting, store-then-forward rival. This comparison assumes flat spacetime, an imposed proper force, a calibrated onboard clock and test pulses. The ability to inspect the mirror's local receipt is an extra observable; a home-only record cannot exclude this programmed transponder for the positive branch.

[Full timing observations](observations.csv) · [Transponder echoes](transponder.csv) · [Drive work and impulse](drive.csv) · [Protocol](protocol.md)
