# Agent B checks for LAW-0233 (#501)

- `law233_b.py` / `.out`: own background solver and the K, G and S0 matrices as stated in scalar.md; rebuilds both kinetic and gradient boundaries and both C_L maxima.
- `envelope.py` / `.out`, `envelope_tail.py` / `.out`: largest stable C_L over the radiation split, and H/m at the peak (the e_L/e_R = 1e-5 case did not converge and is not reported).
- `replay-0233.out`: replay without Lean (rc=0).
- `prompt234.txt`: the LAW-0234 prompt.
