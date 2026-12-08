# What the three-module observation determines

On the five-module flint route, two stationary sources with identical single- and pair-module records and the same earliest three-module return probability (0.33984) give different readings on material clock B. In the home bin ending at 23.5, its imaginary quadrature is −0.083121 in one source and +0.716920 in the other. The bin receives 0.005225 and 0.001643 home captures per launch, respectively. Any one forecast based on those shared records has an absolute complex error of at least **0.400020** in one of these sources. The registered 0.01 limit and the minimum physical home mass of 10⁻⁶ apply to both. [Stationary source witnesses](witnesses.csv) · [All projected bounds](bounds.csv)

| Held preparation | Local calibration | Largest certified error floor | Clock and bin | Eligible clock/bin combinations with a floor above 0.01 |
|---|---|---:|---|---:|
| Four modules, birch | One and two modules | 0.378349 | Exchange, real, 18.5 | 128 / 183 |
| Four modules, birch | Add earliest three-module frequency | 0.245990 | B, imaginary, 21.5 | 120 / 183 |
| Five modules, flint | One and two modules | 0.519017 | Exchange, imaginary, 26.5 | 153 / 171 |
| Five modules, flint | Add earliest three-module frequency | 0.400020 | B, imaginary, 23.5 | 119 / 171 |

The ordinary T124 transfer tests a specified rule: on each step either copy the previous-but-one label or make the calibrated first-order transition. The new observation identifies that rule's single unknown mixing coefficient. The table asks what the same measurements identify if a stationary material is allowed to remember a longer history. The spatial apparatus, detector, elapsed half-slots, unit phases, phase composition and readout remain prescribed. [T124 protocol](../../../experiments/T124/protocol.md) · [T124 result](../../../experiments/T124/result.md)

## How the bounds were obtained

Each binary word of length four or five represents a sequence of measured short-unit delay classes. Its clock and arrival stamp follow from the two measured unit responses and prescribed multiplication of phases. Short records include both quadratures. In this fixture the phases commute, and on a fixed total delay the phase depends only on the count of each delay class. Thus matching the short stamp frequencies also matches their conditional clock readings. The encounter kernel follows from the short port, phase, efficiency and pointer records. The optimizer has access to no held-route results or hidden generator code. [Frozen protocol](protocol.md) · [Implementation](envelopes.py)

The unknowns are the word probabilities. Every length-(n−1) prefix must carry the same probability as the corresponding suffix. These constraints admit exactly the n-word laws of stationary processes: at each prefix choose the next symbol with probability equal to its outgoing edge weight divided by the prefix weight. The resulting stationary transition law reproduces each specified word probability. Each admissible alternative has normalized, nonnegative weights and the observed short calibration. Dividing the predicted per-launch quadrature numerator by the physical home mass gives its conditional reading. A Charnes–Cooper rescaling turns the optimization of this ratio into a linear program. The solver minimizes and maximizes one real or imaginary quadrature at a time. Half of this range is a lower bound on the worst complex error of a shared forecast, by the triangle inequality. The table reports the largest such coordinate bound. A different pair of sources can attain the bound in another bin. The largest numerical stationarity, feasibility or reconstructed-score residual was 1.06×10⁻¹⁵. [Full summary](strongest.csv)

## Stronger symmetry check

After the primary calculation, we kept the previously selected triple-calibrated bins and required each entire source to be invariant under reversing the word and interchanging the two labels. Under those symmetries the pair law and the earliest three-module frequency fix the *complete ordered three-module distribution*. The flint B quadratures still ranged from **+0.094571 to +0.254842**, giving a worst-case lower bound of **0.080135**. On birch the corresponding bound was **0.084189**. Both exceed 0.01. The program verifies the full eight triple probabilities, exact stationary flows, nonnegativity and both symmetries with rational arithmetic; the subsequent detector and phase readings use floating point. These source examples establish that even a complete three-module calibration leaves some four- and five-module readings undetermined within this broader model class. [Rational word certificates](exact-word-certificates.csv) · [Readings](symmetric.csv) · [Program](symmetry.py)

## Reproduce

Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0 reproduce these tables on the reference installation. From the repository root:

```bash
audit=docs/theory/B39-stationary-sources
out=$(mktemp -d)
OPENBLAS_NUM_THREADS=1 python3 "$audit/envelopes.py" experiments/T124 "$out"
OPENBLAS_NUM_THREADS=1 python3 "$audit/symmetry.py" experiments/T124 "$out"
for table in bounds strongest witnesses symmetric exact-word-certificates; do
    cmp "$out/$table.csv" "$audit/$table.csv"
done
```

Different solver versions can return different optimal words at a tied extremum. Compare bounds and reconstructed witness readings to 3×10⁻⁸ and retain the exact rational checks for the symmetry certificates. The reference diagnostic protocol and primary implementation SHA-256 digests were fixed before inspecting B39 scores. They are 38abfe1541ec5fbd7c24ea8a2863c5bf94e39663f4a34a97ecd5d618fcb7bcc7 and 81a21d848ff79bcbdf3c18f55bf56e3067cf941fa85f7143888458fe427e4dc7.
