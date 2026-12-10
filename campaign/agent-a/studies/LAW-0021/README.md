# LAW-0021 simulation and original records

Start with result.md and protocol.md. Reproduce the simulation in a clean extraction with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

```sh
sha256sum -c SHA256SUMS
python replay.py
git clone history.bundle scoped-history
git -C scoped-history log --oneline
```

The scoped prediction commit is b0bdf95e73159fcfdd80a9b672b06bd64c795353. The independent evaluator and seed commitment were also published before scoring. The scoped scoring commit contains the electrical ledger checksum and every other scored file. The original archive additionally contains the full 1,727,808-byte issued record file, embedded once as raw/issued.npz. Its SHA is in raw/raw-receipt.json and SHA256SUMS. replay.py checks all thirty raw cell tallies and compares the reproduced ledger byte for byte. The calibration survey recorded spatial histograms as its raw measurement and the field map recorded each calibration read in standards.json.
