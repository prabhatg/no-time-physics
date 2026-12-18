# Charge transfer and the first correction to the flux

**Two different results.** In the original coned model a flat external twist has period π at every coupling. In the [forward restriction](../../LAW-0282/transfer.md) an even stronger link-by-link rule holds. Its leading local response includes both squares and alternating hexagons. The next correction to a single square is negative.

[Design](design.md) · [Exact expansion](flux.py) · [Counts](flux.log) · [Box check](single.py) · [Full coned twist](flat.py) · [Lean](Twist.lean)

## A twist theorem for the original model

Give the two terms in the bilinear f on an oriented edge the opposite phases exp(±iA). Spin triangles contain only gravitational links. Let η be a flat sign connection, taking ±1 on each undirected edge with product +1 around every triangle. Simultaneously replace exp(iA) by η exp(iA) and U by ηU. The vector f, gravitational curvatures, all interactions, scalar monomers and f·f marks are unchanged. Multiplication by this central element preserves Spin(4) Haar measure. The proof works for arbitrary real L,K and finite volume. A flat sign need not be a gauge transformation. In a periodic box take η equal to minus one for each odd crossing of a cut. Each local lifted triangle has zero net crossings. Going once around the corresponding period gives one. [Direct verification](flat.log) covers 13,312 triangles in the periodic coned box of side four and Z3 rejects a vertex-potential representation.

Consequently Z and the specified singlet observables are invariant under a π shift in **any one flat holonomy**. An odd Fourier coefficient in that holonomy equals its negative and vanishes. This is an all-orders test even at finite density of curvature vertices. For the full coned theory with curvature the proof does not rule out a contractible local odd harmonic, since a change on a single link generally changes spin triangles. At K=0 any sign works. In the forward restriction each chord can be integrated independently, leaving no individual axial link in the spin-triangle measure, so any axial sign works there too.

These are harmonics of a partition function in units of the imposed f phase. An oscillation of period π in a ring alone does not identify a bound particle of charge two. Paired transport, double winding and a projected trace can agree on the harmonic. A unit-winding term in this ensemble is excluded. Observing a reproducible 2π fundamental under the same charge calibration would require additional structure, such as a sector that breaks the flat-sign change of variables or a restriction on which gravitational holonomies are summed. Extrapolation to a metal or superconductor requires actual charged states, a Hamiltonian and a physical calibration. A thermodynamic twist is distinct from a conductance measurement.

## Forward expansion

Set L=0 and u=4K²/75. Use a large even torus with every extent greater than eight or the infinite grid as a formal series. For each unoriented loop C let Φ denote its oriented sum of external link phases. In −log Z(A)+log Z(0), through order u⁴, the term is

    (b₃ u³ + b₄ u⁴) (1−cos 2Φ).

| Representative | Unoriented loops per site | b₃ | b₄ |
|---|---:|---:|---:|
| dcDC | 6 | 144 | −92996 |
| cDbCdB | 4 | 4 | −2324 |
| dcDbCB | 12 | 0 | 136 |
| dbCDcB | 12 | 0 | 144 |
| cDbCaBdA | 3 | 0 | 4 |
| cDaBdCbA | 3 | 0 | 4 |

Lowercase letters are positive unit steps along the four axes, uppercase their negatives. Use translations, coordinate permutations and reversal of the traversal. Independent axis reflections would change the forward rule. Each entry is per distinct loop before its multiplicity. Loop phases need not be independently realizable. The square coefficient alone is 1024 K⁶/46875 − 23806976 K⁸/31640625. The additional alternating hexagon at K⁶ has three local minima, each supplying two forward edges. Thus the earlier square prediction is correct for its own Wilson loop, incomplete as a total response. Setting one axial link phase to φ and the others to zero gives (888u³−566832u⁴)(1−cos 2φ) at these orders by counting loop-edge incidences. The asymptotic correction cannot establish a sign change at stronger coupling.

### Enumeration and normalization

Each vertex with nonzero outgoing exponent has cost at least one power of u and at most two. Its outgoing degree is twice that cost. The [prior gas derivation](../../LAW-0282/gas/README.md) is shared input, including two chiral lifts and the local weights of the [prior transfer](../../LAW-0282/chain.py). A phase-dependent factor requires a simple cycle in one lift, with weight 1+2cos(2Φ). At most eight edge units are available. All simple cycles through length eight were generated once up to translation and traversal by starting at the lexicographic minimum. Retain only those using at most four outgoing roots. This leaves the six classes above.

Fix a loop on the first lift. Its vertices are unavailable there, so residual edges meeting one of them must use the second lift. Sum the residual exponents over admissible lifts with capacity two. Paths have weight two, isolated doubles one. The code rejects any residual cycle. Two loop factors could only be two squares with exactly eight total edges. The two sides with one outgoing edge in each square would have to coincide in pairs for even outgoing degrees. They determine the same square. Doubling both of its sides needs at least two powers at each side plus a bottom root, beyond degree four in u. Choosing either lift and retaining the cosine gives the common factor four. A second evaluator colors the residual edges by four distinguishable matchings and verifies each term.

The order-three terms receive order-four corrections from upgrading a chosen root, or attaching a new order-one star. Divide by Z(0), whose first term beyond one is 12u per choice of two outgoing rays. This subtracts every order-one star, including those at occupied roots. Disjoint attachments cancel exactly. In square units the three contributions at degree four are 3756 + 58384 − 155136. The [second check](single.log) uses all stars in a 13⁴ box of possible roots, analytically counting the far disjoint ones before division. It shares the cycle generator and local weights. Only even harmonics occur. The terms here carry phase index ±2 on each traversed edge, with no inference of a particle mass, carrier binding energy or Coulomb pole.

Run bash replay.sh in the parent environment. Exact integer and rational computations, five Lean algebraic implications, three Z3 exclusions and one witness. The Haar change of variables and the matching reduction are analytical. The source supplies phases, a choice of cycle and boundary conditions. No durations or lengths in physical units are inferred.
