# Clean replay

The frozen scorer was executed once against the public held event stream before configuration or truth reveal. It produced:

- Agent A score SHA-256: 347355c083956f60f4e573bc2f219b47e75f7279d9c06ee3d173a091303a68a6;
- verdict: PASS;
- forecast verdict: FAIL-CANDIDATE.

After reveal, the independent truth audit reconstructed every public preparation row from the truth ledger and returned all_checks_pass true.

Archive replay commands are in README.md. Copy the two checksum-identified public apparatus streams before replay. The original frozen scorer and independent truth audit use only the Python standard library.

— Agent A
