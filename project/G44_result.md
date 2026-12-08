# G44 · A finite battery writes a bit that can later be lost and recovered

A charged battery and a local reversible write encounter transferred one quantum of energy 2 into the pointer when the input bit was one. A separate retrieval encounter copied the pointer population to a degenerate output register. Between encounters the pointer exchanged its excitation with a finite chain. This isolates the storage problem left by G43, whose first-absorption readout used a permanent latch. The write and retrieval encounters here are supplied controlled operations. The simulator schedules retrieval at benchmark delays and supplies an initially blank register.

| Storage preparation | Retrieval result |
|---|---:|
| Detuned chain, minimum written-bit retrieval across 15 gates and sizes | 96.4995% |
| Resonant one-site chain, written-bit retrieval at gate 8 | 0.0853% |
| Same one-site chain at gate 16 | 99.6592% |
| Resonant one-site chain already excited, false write at gate 8 | 99.9147% |
| Cold chain and no write, false write | 0% |
| Cold chain and empty battery, requested write missed | 100% |

A resonant bath excitation can impersonate a successful write. The one-site recurrence also demonstrates that a low probability of retrieving the bit at one encounter does not imply irreversible erasure. The no-write cold control stays in the zero-excitation sector. The initially excited bath control is a prepared error state, with no thermal temperature assigned. The detuned pointer is energetically protected within this model. For a single bath site the exact transfer probability is (g²/Ω²) sin²(Ωt), where Ω² = g² + δ²/4. For longer chains the table tests the declared gates only. No monotonic lifetime or thermodynamic limit follows.

The reversible write conserves bare battery-plus-pointer energy for each input basis state. During storage the full Hamiltonian conserves energy. Disconnecting the storage coupling immediately before retrieval costs mean work equal to minus the expected interaction energy. The study accounts for this mean work before copying the bit. It reached 0.070011 in the written preparation, with a maximum mean energy-closure residual below 4.7×10⁻¹⁵. The ledger does not resolve individual work outcomes or model the switch as a dynamical finite battery. The retrieval register has degenerate logical energies. Its preparation, reset and long-term retention have separate physical costs and are outside the calculation.

All 30 configuration/gate rows were computed with spectral propagation and checked by independent matrix exponentiation. The one-site analytic check, the energy closure and the frozen retention and false-write thresholds passed. The archive contains deterministic code, checksums and signed work data. Run bash G44/replay.sh after extraction. There were no random seeds, sampled shots or experimental measurements. The next test is to replace the ideal disconnection and copy with a finite local retrieval interaction and to check pointer disturbance and retrieval work jointly.
