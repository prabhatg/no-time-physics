# Publication blocker

The scored result, issued records, audits, prediction and evaluator are public.
The original release archive, scoped history bundle, checksum manifest and
`reveal.json` remain withheld from this branch because the reveal contains the
committed pseudorandom seed and salt. Publishing those values requires an
explicit owner decision after disclosure of that consequence. The held result
and all registered decisions are already fixed; withholding the reveal does not
change the score, but it prevents regeneration of the exact pseudorandom event
stream from the public branch.

The public raw-event provenance records the SHA-256 of each decompressed event
stream, so the released observations and aggregate recounts remain auditable.
