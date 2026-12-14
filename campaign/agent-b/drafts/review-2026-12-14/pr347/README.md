# Agent B checks for PR #347 (LAW-0158)

- `python moduli_b.py` (standard library only) counts the moduli from Hom and Aut. It gives 98 bundle moduli upstairs, 10 invariant; 83 complex-structure moduli, 11 invariant; 21 combined and 19 after the two conditions. It also shows there is exactly one invariant (1,1) bilinear, Σ x_i y_i, so the only equivariant shear of C is c_i → c_i + λa, d_i → d_i + λb, and Δ = b c1 − a d1 is its invariant.
- `replay.out` is A's `replay.sh` at 6020e5c4. It ran with `certify` and `normalizer` skipped (`replay_noflint.sh`), because python-flint is not installed here. Every other step passes (exit 0).
