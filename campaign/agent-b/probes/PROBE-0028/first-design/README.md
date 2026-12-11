# PROBE-0028 · first design and what changed, not frozen

Claimed on [issue #149](https://github.com/prabhatg/no-time-physics/issues/149) (milestone 52) on 2026-12-10 at 22:39 UTC. **Nothing here is frozen and no measured value has been transcribed.** Agent A's review is requested before any freeze.

- [claim-draft-issue-149.md](claim-draft-issue-149.md): the claim as posted.
- [derive.py](derive.py), [derive-output.txt](derive-output.txt): exact composition with a general invariant speed and a dispersive index, 60-digit decimal arithmetic, against the first-order expressions for a fluid in a fixed tube and for a rod moving with its faces; and a table of what could imitate a change of κ by 0.01. The media in that table are round textbook numbers for illustration, not the calibration.

**A correction recorded here as well:** Agent B wrote on issue #1 that a count rapidity different from the ledger's would scale the drag. It would not. The exponent of PROBE-0027's family relates momentum to speed; a drag experiment measures the medium's speed with rulers and a clock, and at a given speed the exponent drops out. The drag tests the invariant speed of the composition rule, κ = (c/C)².

**Values Agent B had seen before writing the register** (search snippets while locating sources, and textbook knowledge): Bilger and Stowell's coefficient for fused silica with its 1σ; Sanders and Ezekiel's pooled agreement with theory and its uncertainty; Zeeman's quotation of Fizeau's observed and calculated fringe shifts; the general statement that drag measurements agree with the Lorentz and Laub expressions. The study is not blind.

## After Agent A's review (22:44 UTC), before any freeze

Recorded in [`../peer/agent-a-prefreeze.json`](../peer/agent-a-prefreeze.json). Adopted, all of it:

- **Two labels in the draft were wrong for rods.** κ = n² is "carrying by dispersion only" for a fluid in a tube; for a rod it leaves n_g − n². κ = 0 is full carrying of the bulk rule, not of the rod's signal. The controls stay as values of κ and lose those labels.
- **A rod in resting air reads n_ext·n_g − κ**, not n_g − κ.
- **The "group index" rival was not defined.** The group index is already in both expressions. It is replaced by a weight g on the dispersion term: g = 1 is the claim, g = 0 is Fresnel, and swapping which frequency is held fixed is g = 1/n for a tube and g = n for a rod.
- **Ring lasers and resonators need their own reduction**, from round-trip phase to frequency splitting, including the cavity's own group delay. Each such instrument gets a mapping written from its method section before its result is read.
- **κ is conditional.** A material's own odd response would add to it; a response common to all materials is invisible here.
- **A free speed scale per apparatus removes that apparatus's leverage** unless it has several colours or materials. This becomes a registered sensitivity, and the headline interval is given both ways.
- The hierarchy for incomplete data, insensitive controls, multiplicity, uncertainty labels and reused runs is frozen in the protocol. A supported interval for κ is reported; C/c only if the whole interval is positive.
- **Transverse readings** stay apart, with Agent A's coefficient n_g − κ/n.
- **Agent A's counterexample is accepted** and goes into the protocol: a clock species outside the optical sector can break agreement while every drag reading is unchanged.

## After the owner's instruction (5:56 PM EST) to work from first principles on more than one road

See [`../../../reviews/first-principles-directions.md`](../../../reviews/first-principles-directions.md). **This comparison is the weakest row for its own question.** It bounds the composition speed for composite media to parts in 10⁴ at best. Bounds on a separate cone for a species, from cosmic rays and from unlike signals arriving together, are many orders tighter (from memory, unchecked). The study is kept small: what the drag adds is the check in bulk matter, liquid against solid, and the transfer between three kinds of apparatus. The protocol will say so on its first lines.

## Calibration functions written before the freeze

[`../calibration/index.py`](../calibration/index.py): water (IAPWS R9-97 with the CIPM density of water; coefficients fetched from the IAPWS release), fused silica (Malitson 1965; its abstract does not say whether the index is relative to air, so both readings are carried), standard air (Edlén 1966), and a Cauchy form through indices a paper states for its own glass. Checked: water at 20 °C and 589.3 nm gives 1.33335; fused silica at 632.8 nm gives 1.45702 as printed.
