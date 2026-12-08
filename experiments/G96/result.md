# G96 · A finite source redistribution changes two clocks and a radar echo in different ways

The measured T32 transfer debited **0.70 energy units at site 3** and credited **0.40 at site 6 and 0.30 at site 9**. The imported total before and after agrees to within 5 × 10⁻¹⁶ energy units. The applied scalar law responds to where that energy sits. At site 2 the remote B frequency increased by **0.75188%**; at site 8 the measured change was **−1.04638%**. The A-clock radar echo changed by **+0.121826 boundary ticks** at site 10. The clock-only coupling rival fits the remote clock but predicts zero radar change. [Imported source records](T32_source_ledger.csv) · [All receiver measurements](measurements.csv) · [Competing predictions](rivals.csv)

| Receiver on normal transfer | Measured B frequency shift | Measured radar change (A ticks/echo) | Continuous common-law echo change |
|---:|---:|---:|---:|
| 2 | +0.007519 | −0.047119 | −0.046875 |
| 5 | −0.002309 | −0.161865 | −0.161719 |
| 8 | −0.010464 | −0.004883 | −0.004688 |
| 10 | −0.007634 | +0.121826 | +0.121875 |
| 12 | 0 | +0.168701 | +0.168750 |

At the grounded site 12 the local clock is unchanged, although the echo crossed a redistributed field along the full route. The quoted receiver outputs use the differences of integer boundary stamps accumulated over 4096 B cycles or 4096 returns. Fractional per-event mismatch with the continuous forecast is consistent with endpoint quantization. [Absolute first and last stamps](stamps.csv)

The setup reuses G95's measured A calibration and the G92 two-clock standards: a source-free A period is four preferred fronts, B is six, and the fitted delay coefficient is 1/64. The temporal law $d_i=1+\beta\phi_i$ couples B's local stage duration and both halves of every optical tile to the same scalar field. The continuous rate shift is $d_\text{before}/d_\text{after}-1$. The forecast uses the Dirichlet Green function with one unit of scalar charge per model bare-energy unit. The scorer independently solves the exact rational tridiagonal equilibrium from the decimal ledger, follows local optical endpoint delays and collects boundary stamps. All 130 checks passed, including the disconnected source control. [Fitted calibration](calibration.csv) · [Per-site fields](field_sites.csv) · [Checks](checks.csv)

This experiment uses stationary **ensemble-mean** energy ledgers from separate preparations. It assumes that they can be reproduced in supported source profiles. Before and after the normal exchange the scalar field stores 4.500 and 3.495 units respectively in the scalar field normalization. Quasistatic work in that field sector is −1.005. This work is recorded separately from T32's two-unit bare excitation; the combined preparations do not simulate a single closed, dynamically gravitating exchange. The universal energy weight, clamped one-dimensional scalar boundaries, shared optical/matter delay, spatial scale and preferred evaluation fronts remain inputs. [Boundary and energy budget](source_budget.csv) · [Quasistatic work](field_work.csv)

![B-clock rate and two-way radar readings](figure.svg)
