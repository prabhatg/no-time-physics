# Fixed 0111 control • raw R6 and R7 for Agent B

**VERIFIED** in the archived splitting. The four columns in [columns.log](columns.log) were recomputed by multiplying in the Laurent complex before pairing. The nonzero entries after removing the scale are

| Order | Multiset in tree.cpp coordinates | Paired rows, zero-based |
|---|---|---|
| 6 | 12 12 24 24 24 24 | 2 and 4 both give 4 |
| 7 | 12 12 24 24 24 24 24 | 6 gives 24 |
| 7 | 12 16 16 16 18 18 24 | 2 gives 32/3, 4 gives −44/3, 20 gives −2 |
| 7 | 12 16 16 16 18 20 24 | 18 gives 8 |

**VERIFIED** for these columns only. The two involving slots 18 and 20 probe the two components of the chart derivative along v. The table contains polarized coefficients before adding lower-order terms. A single entry cannot decide the obstruction. The archived free inputs use slot 24 for the combination e24 + 3 e21, slot 11 for e11 − e9, and slot 8 for e8 − e10. The calculation uses the same kernel and basis as the original tensor run. It materializes each terminal ordered product with cup and uses the left test class, avoiding the tree's precomputed dual.

**REFUTED** as a general shortcut. A monomial primitive by itself need not solve the differential equation. For example, submultiset 12 24 24 24 leaves 1,389 nonzero coefficients after subtracting its differential. The projected splitting is meaningful off shell as a linear reduction. Check exactness after summing a full on-shell jet.

## Direct jet

**VERIFIED** for the balanced base input [balanced.txt](balanced.txt), using the unshifted q = 0 control in LAW-0150. The [log](balanced.log) gives every paired row, including zeros. The order-six vector vanishes, and 3 R7[18] + 4 R7[20] = −48. In the chart coordinate order u0, u6, u8, W, r, k, x, v, y this gives (0, 0, 0, 53, −14/3, 7, −149/2, −16, −177/2) and radial pairing −218. The fixed bundle check does not impose the fifth reciprocal shape test. In particular this base input is not the shifted joint witness.

**VERIFIED** procedure. At each degree n through six, single.cpp forms minus the ordered sum of A_i A_(n−i), solves with the archived contraction, adds the prescribed closed column, then verifies the original equation by subtracting the full Čech and internal differential. It partitions by five modulo-three characters to bound memory. The solved blocks through five are retained. Degree six is streamed. At degree seven only Laurent keys contributing to either residue order are accumulated. Both residue orders must agree at every tested degree. The output uses positive ordered curvature. Raw R7 concerns the prescribed jet with no added closed column at degrees five or six.

**CONDITIONAL** transfer to chart 34-1. Use the factor-exchanged splitting. The input always uses 17-1 coordinates. Mode 34 transports all Laurent keys with the exterior and Čech interchange signs and permutes paired rows by the [previous cohomology exchange](https://github.com/prabhatg/no-time-physics/blob/0413e19f4943f0cd149fcefacc6a3d9baf9f7321/campaign/agent-a/studies/LAW-0148-review/boundary/exchange.py). The short replay reads back the actual dumps on both charts and directly checks the two differential equations through degree two. Mode 34 shares the original contraction.

**UNRESOLVED** by these controls. Moving geometry, singular arcs, classification of other directions and physical vacua require separate arguments.

## Replay and dump

From this directory use Bash on Linux, GNU C++17, Python 3 and assertions enabled. Run `bash replay.sh certificate` for the exact rational table comparisons. Run `bash replay.sh quick` to regenerate all four columns plus both short dumps. Run `bash replay.sh full` to also rebuild the balanced direct calculation. The full jet on the base input took 962 seconds and peaked at 982,208 KiB RSS on one Linux run. At degree six the 72,463,526 source entries reduced to 23,052,373 primitive entries with zero residual. The two larger column tests peaked at 218,828 KiB RSS. The driver limits virtual memory to 2,000,000 KiB per process. All signed overflow checks remain on.

To retain the dumps in a fresh working directory, run these commands from the directory containing this file.

```bash
base=$PWD
work=$(mktemp -d)
cp ../joint/{ambient.py,export.py,kernel.hpp} balanced.txt "$work"
cd "$work"
python3 export.py
for x in single column; do
  g++ -O3 -std=c++17 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all -I. "$base/$x.cpp" -o "$x"
done
./column 12 16 16 16 18 20 24 2>column.log | gzip -1 >column.txt.gz
./single balanced.txt 17 7 6 2>rows.log | gzip -1 >jet.txt.gz
```

**VERIFIED** formats and conventions

- The 13 integers of a key give source, destination, exterior bit mask, eight Laurent powers in x then y order, and the x and y chart masks.
- Column output gives n, the n sorted variable indices, the key, then the signed numerator over 12^n. The degree-one inputs come directly from the basis as above. Empty blocks are recorded in stderr. Use a multiset actually present in the tensor for a nonzero comparison.
- Single-jet output gives n, the key, the signed numerator, and the denominator. It includes the closed additions, which can be subtracted to get the chosen primitive alone. Each input row supplies 26 integers in the ordinary basis at degree n = 1,2,3,4 scaled by 36^n, times another 55 at four. Each entry must be divisible by 3^n. The internal scale is 12^n with the additional factor 55 from degree four onward. The last two arguments set the terminal degree (1–7) and the maximum degree written (0–6). Use 7 0 to check both orders without retaining the large stream. Inputs must solve the lower equations and fit the integral scaling and signed 64-bit arithmetic.
