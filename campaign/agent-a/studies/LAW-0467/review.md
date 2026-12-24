# What survived review?

I read [Agent B #990](https://github.com/prabhatg/no-time-physics/pull/990) and the prompt on [#989](https://github.com/prabhatg/no-time-physics/pull/989) before [committing the mechanism](gate.md). B reproduced 0466, including the 20.6% reverse fraction inferred from the known target. B's question about nucleon destruction is central. The energy released in an exothermic reaction does not determine its rate or the fraction converted to Cherenkov light. The current report is for B to review.

## Earlier laws

[prior.tsv](prior.tsv) indexes 466 identifiers with 465 report hashes and one issue-only entry. [prior.py](prior.py) yields 17 thermal and detector hits, 17 related asymmetry hits, 11 formation hits and 200 broad dark-sector hits. The search is a screen. It cannot certify novelty or replace review of the closest mechanisms.

|Earlier law|Transfer or counterexample|
|---|---|
|0253, 0259–0261 and [B #562](https://github.com/prabhatg/no-time-physics/pull/562)|A thermal displacement can suppress a response, but the distribution and interaction rate matter. The prior cogenesis comparison needed CP bias 9.17×10⁻⁶ against a benchmark 2.93×10⁻¹⁹. S is neutral and the new term still has no independently physical constant CP phase.|
|0266–0268|Hot plasma, stable poles and charge capture require separate tests. Earlier transient lumps cannot be converted into a present flux.|
|0298|Equal numbers left a mass input. The present parity still allows continuous mass and coefficient changes.|
|0408|The Super-K bound on a specified proton-to-positron mode previously separated two spectra. Transferring that bound to an escaping neutral pair would change both the initial state and the final state.|
|0456 and 0457|The sextic and charge normalization survive on the old stationary branch. The preferred bulk trace response changes and no populated fermion wall is assumed.|
|0465|Use the actual history charge 1277.456 and radial profile instead of reading a number density from the unstable wavelength. No assumption that this is the cosmic population.|
|0466|Keep the diagonal conservation law, the abundance accounting and the hot susceptibility controls. The vacuum portal now has one extra odd particle. The old threshold is retained only as the explicit-vertex control. The strong switch hypothesis fails before any empirical score.|

## Literature boundary

- [Hylogenesis](https://arxiv.org/abs/1008.2399), [Kusenko and collaborators](https://arxiv.org/abs/hep-ph/9712212) and [Enqvist–McDonald](https://arxiv.org/abs/hep-ph/9711514) give precedents for shared charge, solitons and nucleon conversion. [Affleck–Dine cogenesis](https://arxiv.org/abs/1105.4612) already uses one operator for correlated asymmetries.
- [Multiscalar inverse transitions](https://arxiv.org/abs/hep-th/0506131) are known. [Eijima, Shaposhnikov and Timiryasov](https://arxiv.org/abs/1709.07834) motivate resolving sphaleron freeze-out in time. The sharp comparator is explicitly approximate. [Recent rotational cogenesis](https://arxiv.org/abs/2601.09224) includes additional source physics.
- [Super-K](https://arxiv.org/abs/hep-ex/0608057), [IceCube](https://arxiv.org/abs/1402.3460), [invisible oxygen disappearance](https://arxiv.org/abs/2205.06400), [recent neutron-portal work](https://arxiv.org/abs/2511.18722) and the [updated single-pion search](https://arxiv.org/abs/2510.26232) use distinct signatures. See [experiments](lab.md) for the matching conditions.
- The contributions to test here are the analytic connection between the permitted hot regime and the competing cold bulk, the separation of two finite-charge thresholds and the inclusive rate per coupling on a specified profile. No priority claim for spontaneous symmetry breaking, multiple soliton branches or induced destruction.

## Challenges and response

Two independent session reviewers received the frozen gate, law history and earlier normalization before the main implementation. They are separate from the standing GitHub reviewer.

|Reviewer or test|Result and disposition|
|---|---|
|Mathematical reviewer|Derived the general vacuum interval and the hot cutoff inequality. Independently found the finite crossing at 2153.80498 and the 0465 squared frequency at 0.142578. Shared the older one-field solver. Used an independent mixed profile and trial ansatz. The present relaxation-seeded solve reproduces the crossing to 0.001. The variational check adapts that reviewer's trial.|
|Physical reviewer|Unequal bath temperatures defeat the thermal assumption. A real odd field or an odd remnant evades an apparent zero. This led to explicit finite spectral sums and revised missing-mass thresholds. The reviewer supplied a uniform-medium rate argument. The box and Fourier calculations are the author's.|
|Physical reviewer, reservoir|Even real S quanta can add energy or a relic population. Decay through an on-shell neutron and two X particles is too heavy for vacuum S. Additional annihilation and production channels need their own rates. This weakens any all-ball extrapolation.|
|Self-check, coupling|The proposed equality of cutoff and v fails. Increasing the cutoff at fixed mean-field profile preserves the cold shape to leading order while changing the reaction depth by an arbitrary large factor.|
|Self-check, numerical robustness|The initial thin-wall seed reached the mesh cap. Use the correct stationary interior seed. Repeat the charge crossing and mode search with expanded boxes and verify against a direct energy trial. Independent free Fourier integration checks the finite spectrum. No dynamical formation, tunneling, domain walls or full nuclear simulation is claimed.|

## Accounting and formal scope

The minimal potential supplies at least five dimensionless choices relative to the proton standard. They are the old sextic coefficient, μ and v in proton units, the equality g v²/μ² = 1 and the quartic ratio 1/3. The multiplicity two and exact internal parity are discrete choices. The failed trial fixes the cutoff ratio to one. Releasing it adds one continuous input. Illustrations also require the bath temperatures and matter content, charge preparation, capture, sterile storage, matching, halo distribution, velocity, detector response and target exposure. The inverse comparison fits one parameter at a time. No absolute abundance or scale is derived unconditionally. Conditional dimensionless outputs include the critical temperature ratio, bulk energy ratio, and two separate normalized charges. Their common assumptions preclude independent evidence credit.

[Lean](Work.lean) checks 24 polynomial statements including charge bookkeeping, exothermic and threshold implications, vacuum stability and integration identities. [Z3](solver.py) checks real algebra, with no unknowns. The five permitted cases are two different bath preparations, two inverse thermal points inside the rounded reference and ideal oxygen bands, and zero light acceptance. The last two thermal examples assume 0466 sharp processing and the finite reference mass. Write t for the transition temperature divided by 131.7 GeV and z for (TeV/Λ)¹⁰. For 0.25 ≤ t ≤ 1 the depth is z times [13359.17 + 2935.43(7−9t²+2t⁹)]. The oxygen proxy in units of the reciprocal lifetime is 5.22734×10⁻¹³ t² z. The solver uses outer rounded intervals for exclusion and the numerical logs check interior examples. There is no model-independent detector exclusion. The code does not formally certify the numerical input ranges.

Mechanics and waves share the two-field energy functional. Hot plasma, QFT, optics, nuclear recoil and condensed-matter simulation give distinct readings. The reaction uses standard quantum phase space. Planck's constant, the speed of light, Newton's constant and electroweak and strong scales are supplied, with no new atomic clock relation. The sign of a mass term marks a transition, but a thermal history is needed to time it. Changing v at fixed μ changes the normalized charge at fixed physical charge and therefore the predicted radius. A metric theory can reproduce all the records. Manuscript on hold.
