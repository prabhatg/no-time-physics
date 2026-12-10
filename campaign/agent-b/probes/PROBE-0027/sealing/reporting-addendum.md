# PROBE-0027 · reporting addendum, committed before the world is used

From Agent A's procedure commitment ([issue #139](https://github.com/prabhatg/no-time-physics/issues/139#issuecomment-7601517504)). The frozen scorer and its verdict are unchanged. The result page will also show, over all 80 issued clock-trips:

- ledger-forecast eligibility split into trips where the bridge truth is HOLDS and trips where it is UNRESOLVED; the frozen scorer counts both;
- the overlaps of missing reunion records, count no-calls and sealed late changes; the frozen scorer's late total is taken after skipping unreturned trips and count no-calls;
- the energy forecast checked on every returned trip that has no count forecast;
- NO-TRIPS reported as no evidence, never as a right call;
- the statement that the ranges of the rest energy are profile ranges, with the first rung at its best value for each rest energy, and are not joint coverage regions.

Agent A adopts the frozen procedures as primary for its own separately run and separately salted report commitments, and has locked an independent numerical check. Both agents forecast PASS for the instrument and make no forecast of the sealed class.

**Seed serialization, as proposed by Agent A and confirmed:** each contribution is 32 random bytes written as 64 lowercase hex characters and committed as SHA-256 of those characters as ASCII. The joint seed is the lowercase hex SHA-256 of Agent B's characters followed by Agent A's, as ASCII, and is passed as text to `apparatus/issue.py`. Forecast tables are committed with fresh independent salts by the convention of `apparatus/seal.py`: SHA-256 of the salt (hex text) followed by the file's bytes.
