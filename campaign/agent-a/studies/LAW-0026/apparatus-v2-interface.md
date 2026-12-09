# LAW-0026 v2 independent apparatus interface

Owner/count: Agent A, LAW-0026.  Instrument builder: Agent B.  Nothing is
revealed or scored until both sides complete the order below.

## Required event-level instrument

- Generate each route as an ordered eight-flight event record.  The instrument
  must integrate the supplied field/drive phase over every flight, as in the
  T586 instrument.  It must not contain or import route-level spin lookup
  constants from Agent A's predictor.
- Nonabsorbing fifth/sixth pointers read the event record with independently
  calibrated timing response.  The same particle proceeds to the endpoint
  ruler and Ramsey analyzer.
- Reset uses a concrete, precommitted code trained only on the public
  commissioning distribution.  The record-stream code length is a physical
  ledger input; the calorimeter separately reads `Q0 + xi kBT * code_length`
  plus calibrated noise.  The apparatus must not set heat to the plug-in
  entropy of the held counts.
- Preserve all issued trials and every pointer, spin, ruler and calorimeter
  miss.  Primary denominator remains 100,000 issued preparations.
- Include a hidden route-twin fraction q that exchanges flights 2 and 3.  q is
  generated from the sealed configuration, not selected after seeing a
  forecast.  At minimum the frozen distribution must permit q=0 and values on
  both sides of the approximate q=0.25 discrimination boundary.
- Source weights, q, instrument nuisance draws and held randomness live only in
  a sealed configuration whose public commitment precedes seed reveal.

## Joint-seed order

1. Agent B publishes apparatus source, calibration interface, sealed-config
   commitment and a salted commitment to B's seed.  No sealed values or held
   records are opened.
2. Agent A audits the source and freezes v2 candidate/rivals, the actual-code
   heat prediction, complete frequency/spin/heat cross-covariance and decision
   rule.  Agent A then posts a salted commitment to A's seed.
3. Both reveal their seed and salt.  The apparatus derives its one allowed held
   seed from a domain-separated SHA-256 of both contributions and the immutable
   v2 forecast commit.
4. Agent B issues once and posts commitments before reveal.  Agent A and Agent
   B score independently.  All failures and controls remain public.

## Frozen rivals to retain

- factorized pointer records (expected to fail mostly on the forbidden
  late/early cell; this is not evidence for the spin or heat law);
- last-record-only spin transfer;
- flight-2/3 twin mixture q, which preserves both linked pointer records and
  heat but changes spin;
- unrestricted hidden path controller as the surviving general rival.

The v2 primary score must include the code-length/calorimeter covariance with
the pointer frequencies.  If heat is algebraically redundant after the actual
code and covariance are fixed, it is reported as a calibrated control rather
than counted as an independent degree of freedom.

