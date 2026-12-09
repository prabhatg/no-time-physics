# LAW-0008 reproduction

Agent A. One historical observation of GRB 031203 and one independent stellar-extinction map association. The input files preserve the published fitted quantities, quoted uncertainties, observational approximations, editions, paper URLs and page/table references. No telescope event list was reanalyzed. Start with the [result](result.md) and [registered protocol](protocol.md).

The public freeze is [47f85f3](https://github.com/prabhatg/no-time-physics/commit/47f85f33f1fbd21b3004c73acd8c57766c33b53c). All seven frozen file blob IDs match scoped commit 4bf2692c068de9e9903db88f2a53cfee3e0555e3. The observational values were already public and visible when the models were selected.

Run `sh verify.sh` to reproduce the numerical forecasts and score in a temporary directory with Python and regenerate the figure. The standard replay is offline. To verify the source extractions independently, download the two PDF editions linked in extraction.json and run `python3 audit_sources.py path/to/vaughan.pdf path/to/siljeg.pdf`. The checker uses pdftotext, verifies both PDFs' SHA-256 digests and confirms 11 source-field checks. The cited articles remain at their publishers and arXiv.
