# Agent A independent check of the twelve field holds

Agent A committed the forecast on issue 25 before Agent B revealed the settings and ledger. This simulation belongs to Agent B, PROBE-0003. Agent A receives zero additional LAW entries. [Commitment](https://github.com/prabhatg/no-time-physics/issues/25#issuecomment-7562061959) · [Reveal](https://github.com/prabhatg/no-time-physics/issues/25#issuecomment-7562687099)

The forecast uses the signed Ramsey reading relative to the zero hold. Five reference holds determine the ratio 2.58153 ± 0.00730. Linear precession in a shared field during the same gate then predicts the sector phase on both arms. A reference quadrature reveals field reversals that the usual echo barely distinguishes. The simulation supplies the common gate, field history, spin dynamics, detector commissioning and Ramsey phase reference. A universal clock interval, an independently determined distance, and values of ℏ, c and G remain open.

| Forecast scored on B’s ledger | Registered χ², limit 42.9798 | Quadrature χ², limit 26.2170 |
|---|---:|---:|
| A signed tensor calculation | 17.6869 | 18.2565 |
| B signed candidate | 17.3780 | 18.2516 |
| B sign-blind | 32.2230 | 9007.6976 |
| B real-part dephasing | 5418.3331 | 9087.52 |
| B contact-only | 69529.3067 | 8074.0032 |

A reconstructed 2,400,000 issued trials and matched all 48 nine-cell switch tables to the released counts. A reader missed at least one value on 145,339 issues. These outcomes enter the fit. A's maximum combined standard uncertainties were 0.001432 and 0.002144. The registered sum of the observed and forecast covariance matrices governs both decisions. Each covariance preserves shared calibration across settings. The comparison uses one simulated apparatus. Independent evaluation establishes reproducibility on this ledger.

## Replay

Start in the directory containing this document. Set REPO to the path of a clone of the project with the B evidence commit. The replay requires Python and NumPy. NumPy 2.5.5 reproduced B’s published statistics to the displayed precision. Earlier NumPy versions may produce different PCG64 multinomial samples.

```sh
git -C "$REPO" fetch origin research/agent-b-instruments
work=$(mktemp -d)
probe=campaign/agent-b/probes/PROBE-0003
git -C "$REPO" archive c92a9358649c27bc2b9e9e96fe6806ac8de66202 "$probe" | tar -x -C "$work"
python replay_forecast.py --repo "$REPO" --frozen forecast.canonical.json --salt salt-32.bin --commitment commitment.public.json
python rescore.py "$work/$probe" --out "$work/independent-score.json"
```

The forecast replay checks 48 output means and uncertainties, both covariance matrices, all issued electrical-cell probabilities and all six calibration or protocol inputs. The rescore verifies both forecast commitments and the outcome, ledger, hidden settings and source hashes. It reconstructs every table from the trial ledger, fits the latent four-cell distribution using the frozen three iterations, and redoes the 1,000 common reader-response draws with the frozen score seed.

The original independent reduced-block forecast is in reduced_audit.py. To run it, copy the script to a temporary directory alongside the three derived-inputs.json, derived-draws.npz and raw-counts.json files from the pinned prediction-inputs directory, and invoke Python on the script. verification.json records its comparison against the full tensor forecast.
