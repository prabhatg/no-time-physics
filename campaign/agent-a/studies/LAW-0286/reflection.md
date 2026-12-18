# Can the reflection itself be changed?

[Calibration and controls](controls.md) · [Rival checks](rival.py) · [Exact output](rival.log) · [Scalar extension](contact/README.md)

## A positive rival and its price

Let H=G/c be the [ordered-pair matrix](tensor.md). On symmetric distinct pairs C=H/2 interchanges each pair and its complement. Extend by identity on the null space if an invertible involution is desired. Applying this change on one side gives G′=cH²/2. This has rank six and all six nonzero eigenvalues are 2c. An explicit Hilbert realization maps both orders of a distinct pair to √c times the same unit vector in a six-dimensional real space and every repeated pair to zero. Different unordered pairs are orthogonal. Identity transfer is enough for this one calibration geometry. It predicts no dispersion.

Calibrate the uniform pair to 24c in both models. The following ratios use that common denominator. The mixed channel weights the second reading by the first sign coordinate of its leaf. Plus and cross are the axial tensors defined in the [direction test](tensor.md).

| Probe | Original reflection | Independent pair states |
|---|---:|---:|
| Uniform | 1 | 1 |
| Mixed | −1/3 | +1/3 |
| Plus | 8/3 | 8/3 |
| Cross | −4/3 | +4/3 |

Both pay for one scale if c is fitted. They have identical calibration error, and the held-out cross response separates them. The positive model also predicts a ratio of two between the axial plus and cross coefficients. Equal residues would need a further dynamical relation. A positive finite matrix alone does not supply a Hamiltonian that propagates a gravitational wave.

## Why a local linear change cannot do this

Allow different invertible real maps A,B on the four leaves at the respective heights. A change on the reflected side gives (A⊗B)ᵀG. A positive inner product requires symmetry. Its right kernel is the kernel of G, hence its left kernel must be identical. Thus A⊗B must preserve the null space, including every antisymmetric input and every repeated-label input.

For the antisymmetric inputs change both input bases by A⁻¹, which preserves that input subspace. Put J=BA⁻¹. For any two output coordinates k≠l, symmetry of the coefficient matrix of the symmetrized output requires

    eₖ ∧ rowₗ(J) + eₗ ∧ rowₖ(J) = 0.

Choosing a third coordinate forces all off-diagonal entries of J to vanish. The remaining coefficient makes all its diagonal entries equal. Z3 verifies the full linear system independently. Thus B is a nonzero multiple of A. Preservation of each repeated-label null requires that every column of A have at most one nonzero entry. Invertibility leaves a permutation with rescalings.

Every distinct pair has a nonzero column in G. Its diagonal in a positive form must therefore be strictly positive, by Cauchy–Schwarz. The permutation would have to send every pair to its complement. A single label has three possible partners and no image outside all three pairs. Lean proves the contradiction and Z3 checks the finite permutation constraints. This argument addresses a change on one side. Identical invertible changes of basis on both sides preserve the original inertia.

On four distinct time slots a literal complement rule also depends on the pairing. Regroup labels 0123 as 01|23, 02|13 or 03|12. The four transformed labels obtained by orienting complementary pairs have no assignment common to all three groupings. This rejects a deterministic label substitution respecting product regrouping. A quantum superposition of pairings would need a separate consistency test.

## Two remaining physical qualifications

The [equal scalar contact witness](contact/README.md) uses fourth powers within each side and cannot exclude equal scalar readouts limited to distinct events. It demonstrates why linear projection onto positive channels needs a separate closure test.

The [neutral axial line](../LAW-0285/neutral.md) is disjoint from these interior supports. At leading order the two relative signs averaged in the unnormalized functional multiply the charged answer by (p²+q²)²>0. Thus a negative mixed or cross norm survives for at least one sign when both partition weights are positive. With the extra holonomy observable on the reflection plane, the compensating filter from LAW-0285 gives a positive factor (p⁴−2p²q²+2q⁴)² for each sign. This last test uses boundary support. An isolated relative unit harmonic cannot establish positivity of the same observable algebra.
