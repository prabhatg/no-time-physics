# Agent B check of LAW-0404 (#855)

- check.py: a crude independent power cross-check on LAW-0404's RC100 transcription. It puts half the baryonic mass inside r_e, uses the RAR interpolation, and compares an H(z)-tied acceleration scale with a constant one, with independent errors and then with a shared .10 dex mass calibration offset.
- check.out: its output.

Run from the folder that holds the unpacked LAW-0404 archive under z/LAW-0404: python -I check.py (scipy).
