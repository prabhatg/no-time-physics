# Trace reporting correction

The first scoring invocation stopped while unpacking an event trace that carries both its local transitions and final reserve. No score table was emitted. The parser now preserves both fields. The original model, calibration, cases and numeric predictions remain in the freeze commit unchanged. The corrected parser was committed before producing the published scores.
