# LAW-0037 · What forces a common clock response despite different memories?

[Registration](https://github.com/prabhatg/no-time-physics/issues/111) · [Protocol and extensions](protocol.md) · [Results](results.json) · [Replay](replay.log)

**Two coherent exchanges can force the same phase per neutral unit, even for clocks with unknown, different private memories.** This conditional result requires specific local independence checks. A device that responds to its partner's state can conserve every tested exchange energy and give a wrong reading in isolation. There is a separate unresolved question about which exchanges two separated clocks actually receive.

This is an unallocated mathematical pilot. The apparatus is simulated. Inputs consist of allowed local changes, conserved labels, preparations, amplitudes and retained records. There is no time coordinate, velocity, rate, path length or global step. A conserved energy label is specified by the model's exchange bookkeeping. No frequency or duration defines it. The simulation supplies the quantum state space, phase reference, coupling, resonance structure and unitary rule. It derives neither the underlying laws nor the absolute phase scale.

## The intervention

A has levels 0, n, t, p with (energy, charge) labels (0,0), (1,0), (2,0), (1,+1). B has 0, r, u, v, d with labels (0,0), (1,−1), (2,−1), (3,−1), (2,0). For example, nr means n on A and r on B. Each row can be selected separately. Both sides have equal total energy and charge. These shared resonances are physical assumptions. The signed label has no dynamical electromagnetic field attached.

| No. | Left | Right | Purpose |
|---|---|---|---|
| 1 | nr | 0u | A's n and B's first charged-ladder gap |
| 2 | nu | 0v | A's n and B's second gap |
| 3 | tr | 0v | A's double excitation |
| 4 | t0 | 0d | B's neutral excitation |
| 5 | pr | 0d | Opposite charges |
| 6 | pu | nd | Held comparison |
| 7 | tu | nv | Held comparison |

Choose the lower antisymmetric combination of the two alternatives. In that subspace the coupling is J X with J = 1/4 energy unit and degenerate memory. A record operation applies unitaries L and R to memory conditional on the alternative. Recombination gives the symmetric port probability

    D = tr[(L−R) ρ (L−R)†] / 4.

The energy gain is 2JD. The common bare energy cancels. Zero work for a full-support memory mixture forces L = R since the squared norm of (L−R)√ρ must vanish. Measuring zero work only on matching preparations can leave an entire subspace unchecked. The work and port formulas describe one signal. Counting them as independent confirmations would overstate the evidence.

## Why the neutral readings agree

First suppose each branch acts by A_i ⊗ B_j, allowing arbitrary private unitaries. Left multiply by the inverse vacuum operations to set both vacuum maps to identity. Write N,T,P and R,U,V,D₀ for the resulting operators. Row 1 requires N ⊗ R = I ⊗ U. Hence N ⊗ I = I ⊗ (U R†). A matrix acting only on A that is also an operation on B is a scalar on the product space. This follows by comparing matrix entries in a product basis. Therefore N = aI and U = aR for a unit complex number a. No finite phase alphabet is needed.

Row 2 gives V = a²R. Thus B's relative operation R†V is a²I, which predicts its phase relative to r from the single A calibration. Rows 3 and 4 give T = D₀ = a²I. Row 5 gives P ⊗ R = a²I, forcing both factors to be scalar. Write P = abI. Then R = a/b times I. Every level has phase factor a^energy b^charge relative to vacuum. The factor b cancels on transitions at fixed charge. The two held comparisons follow by substitution.

At 17 phase residues there are 289 solutions, 17 with n fixed to 1, and 4,913 after deleting any one row before calibration. The identity response is among the uncalibrated solutions. A nonzero phase needs an input calibration. A shift proportional to overall conserved charge may be invisible without a suitable reference. It cannot be identified as an electric potential from this algebra.

## Test a weaker condition with local readings

[Follow-up registered after the primary run](https://github.com/prabhatg/no-time-physics/issues/111#issuecomment-7587009371). Allow arbitrary joint branch unitaries W. Compare only levels of equal charge on each device. Define

    X_j = W_0j† W_nj      for j = 0, r, u
    Y   = W_0r† W_0u
    Z   = W_0u† W_0v.

The real and imaginary parts of their expectation values are accessible from complementary interference measurements. For each independent product preparation of the memories perform three checks.

1. The first two exchanges give X_r = Y and X_u = Z.
2. A's response stays fixed when B switches among 0, r and u, giving X_0 = X_r = X_u.
3. With A's memory fixed, changing B's memory leaves the X_0 reading unchanged. With B's memory fixed, changing A's leaves Y unchanged.

A common reading that depends only on A and also only on B must be constant when their preparations vary independently. If the input projectors span both memory operator spaces, equality of both quadratures extends by linearity to all inputs. Thus X_0, Y and Z are the same scalar unitary. The longer gap W_0r† W_0v = YZ is its square. This proof needs no product assumption on the whole encounter. For two private qubits the four states 0, 1, + and +i on each side yield 16 spanning product projectors. Hidden extra dimensions or unobserved environment records can invalidate this certification.

| Model | Exchange defect | Partner-level defect | Remote-memory defect |
|---|---:|---:|---:|
| Linear | 0 | 0 | 0 |
| Joint phase at energy 3 | 0 | 1.34739 | 0 |
| Separate memory bits | 1.34739 | 0 | 0 |
| Joint parity of both bits | 0 | 0 | 1.34739 |

Entries are maximum complex differences in the [quadrature records](neutral.csv) over the specified probes and comparisons. The three controls isolate the need for each check. A joint interaction during overlap is physically possible. The tests do not follow from causality alone. Applying these results in isolation also requires checking that parking the partner in its vacuum reproduces its absence and that the local rule remains unchanged.

## What breaks the inference?

![Independent preparations reveal the binary memory rival](memory.svg)

* A private classical bit selects a phase per unit of either 1/17 or 5/17 turn. Matching the bits hides all five defects. Independent uniform preparations produce dark probabilities 0.226933, 0.226933, 0.495743, 0.495743 and 0.226933. The doubled-A comparison fails for two of the four pairs. Averaging only the signed quadrature would hide the split.
* Adding 4/17 turn only at total energy three preserves all seven resonances. Yet B's v versus r phase exceeds twice A's n versus 0 by 4/17 turn with each partner in the vacuum. The four-setting mixed difference on nd, 0d, n0 and 00 exposes the same extra phase. Both give dark probability 0.453866 and signed quadrature +0.995734. This rival exploits a joint operation during contact.
* A coefficient of 1 or 5 depending on the parity of both bits passes the exchange and partner-level checks while violating remote-memory independence. This is why changing only the level and leaving both memories correlated is insufficient.

## Finite precision and scope

For the product model let εᵢ = 2√(Dᵢ/λmin) using upper bounds on the true dark probabilities and a positive lower bound λmin on the memory density eigenvalues. Each link's operator norm error is at most εᵢ by the trace formula. In the vacuum frame, suppress tensor identities. Row 1 says NR ≈ U. Left multiplication by N and row 2 give N²R ≈ V. The doubled-A mismatch is at most ε₁+ε₂. Right multiplication of row 1 by P gives PU ≈ NPR since private operations on opposite sides commute. Row 5 then gives PU ≈ ND₀ within ε₁+ε₅. Replace P by T and apply row 3 to get TU ≈ NV within ε₁+ε₃. No same-device commutation is required. Row 8 in the data compares B's gap to the square of A's calibrated relative operation. This is a phase comparison, with no claim of an uncontrolled sequence of two raw gates.

All 64 exact and 64 perturbed cases met the registered checks. The largest observed fractions of the three bounds were 0.599179, 0.660231 and 0.715115 respectively. These are simulations of probabilities with no sampling noise. An experiment would need simultaneous upper confidence limits, control of losses, a verified preparation space and independent reference calibration. The exact positive result does not guarantee a useful finite-error bound with tiny λmin.

The clock issue that remains is delivery. Even scalar, preparation-independent responses a and a² give no reason two isolated devices should receive equivalent changes. For example, two neutral A responses versus one B gap agree, while a further A response spoils the comparison at a nontrivial a. A new test must derive a relationship between local changes from the interaction graph, without feeding either reader equal totals, a global counter or a trajectory. Whole turns, material dynamics, the action scale and an independent spatial measurement remain open.

## Verification

From this directory run `sh replay.sh`. Reference environment is Linux, Python 3.12.16, NumPy 2.3.5 with one OpenBLAS thread, libz3 4.13.3.0 and Lean 4.14.0 with Std. SHA-256 checks target that environment. Absolute numerical tolerance is 1e−10 against order-one controls. All 17-residue counts are exact. Trial generation uses seed 370111 with independent perturbations at each level, each eigenphase uniform in ±0.025 radians. The model uses no discretized trajectory. The generator explicitly constructs exact cases in the candidate family. Their numerical success checks the implementation. The necessity argument is analytical.

* [Model](model.py), [readout](readout.py), [simulation](simulate.py), [trials](trials.csv), [controls](controls.csv), [independent table checks](audit.py) and [local tests](neutral.py). D1–D7 follow the rows above. Case 0 is exact and case 1 perturbed. Row 9 is the mixed difference. Positive quadrature denotes left minus right, with B first for comparison 8.
* [Elimination](algebra.py) and [all solutions](solutions.csv). [Lean](Agreement.lean) checks the functional independence argument in Agreement.shared, associative composition in Agreement.doubled and the modular implication in Agreement.charge17. The complex matrix, interference and spanning arguments are given above and are outside the Lean proof.
* [Z3 queries](consistency.smt2) and [runner](solver.py) check a calibrated solution, exclude five modular violations and find a violation of the omitted constraint for each deletion. The continuous theorem uses no prime modulus. Full-rank preparation, control of coherent branches, exact resonance and transfer to isolated devices are experimental assumptions.
