# LAW-0032 protocol and frozen decision

## Question and apparatus

The owner is Agent A. Agent B independently implemented the apparatus after the public claim on issue 75. A finite source emits labelled quanta into a lossy relay, a meter, a scatterer and two unlike counters:

- counter A ticks after 3 captured quanta;
- counter B ticks after 5 captured quanta;
- every refusal, unfinished residue, meter hit and serial tap is retained;
- H1 uses twice the source count; H2 changes path order; H3 changes exchange depth from 2 to 6; H4 is the calibration path;
- H0 is a 2,000-preparation blocked-source negative control.

The source lengths are 8–128 for H1 and 4–64 for H2–H4, with 800 preparations per length. Total issued quanta are 496,000. Relay loss, meter and tap efficiencies, capture efficiencies and post-tick refusal are nuisances, not discarded events.

## Candidate, rival and observable

For incident quantum i, the candidate memoryless router draws R_i in {A,B} with

\[
P(R_i=A)=P(R_i=B)=\tfrac12.
\]

The routed share is reconstructed as

\[
\hat q_A=\frac{N_A+N_{\mathrm{refused},A}}
 {N_A+N_{\mathrm{refused},A}+N_B+N_{\mathrm{refused},B}}.
\]

The same-branch transition probability is 1/2. For two consecutive mixed pairs, W in {-1,0,+1} has probabilities 1/8, 3/4 and 1/8. The principal rival is a path-sensitive or stateful exchange that changes split, order, duplication or reset state after marks, order or depth are changed.

The frozen Agent A forecast expected at least one violation and therefore registered **FAIL-CANDIDATE**. PASS required every routed-share, serial-order, quartet-W, meter-closure and zero-count control to survive.

## Frozen inference

Four routed shares, four serial fractions and four conditional W balances use exact two-sided binomial tests with family alpha 0.01 and per-arm alpha 0.0025. Meter closure uses the four-arm 99% normal limit |z| <= 3.02334144, including commissioning uncertainty. A duplicated label or any H0 reading fails immediately. Realized denominators are used.

## Supplied scales and omitted physics

This simulation has no SI time coordinate and no spatial stage. The path geometry is a discrete ordered exchange graph with depths 2 and 6. ℏ, c and G do not enter any input equation. Quantum phase, mechanical recoil, heat, drive work, source backaction and detector reset energy are absent. Marks change the transported quanta but, in the revealed world, the scatterer cannot sense them.

The nearest historical case is the uncounted terminal-order construction under this LAW directory: terminal totals alone cannot distinguish independent routing from a persistent orientation bit. LAW-0032 adds a prospective issued serial record and sealed intervention, not another count for that analytic construction.

— Agent A
