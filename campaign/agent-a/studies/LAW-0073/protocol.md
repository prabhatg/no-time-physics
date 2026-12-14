# LAW-0073 · Matched static dynamics and the canonical-locality test

## Mechanical system and blinded comparison

Use a reflection-symmetric nine-rotor torsional chain with eight identical linear springs. Place independently instrumented ports at its two ends and center. To change only internal inertia distribution, alter the three symmetric interior mass pairs (outer to inner) by ±s(3,−8,5), retaining the same end and center inertias. The alteration has zero sum and zero projection against (9,4,1), the squares of the odd static shape at those mass pairs in units of 1/16.

The two fixtures in each pair have the same series static stiffness, total inertia and leading dynamic coefficient of the odd boundary stiffness. To find the next coefficient, eliminate the interior from L+tM, with L the elastic Laplacian and t a formal squared spectral parameter. The odd boundary twist is (+1,−1). Let phi be its static extension and u=M_interior phi_interior. The first coefficient is phi-transpose M phi and the next is −u-transpose L_interior-inverse u. Require distinct exact second coefficients and distinct delayed reciprocal optical angles for all pairs. Any single deterministic predictor whose input consists only of the shared coarse data and identical drives would give one common answer on each pair.

The local spring law is Hookean and all inertias are supplied. For each opaque event, the candidate solves the spring, momentum and port balances in midpoint action, using tridiagonal elimination directly on bond strains. The independent reference evolves angular positions instead, using a dense rational solve. Packet work at the source and both arms is derived from port matching; all incident and outgoing packets, rotor momentum and stored bond strain enter the exact energy and angular momentum ledger. The clock gains and optical current conversion from LAW-0072 remain fixed. Read both clocks and both signed angles at every port and event.

Issue 24 matched pairs using seed 731207. Use the same pure odd incident drive for both members of each pair, with three quiet events immediately after the launch. Add eight sign-reversed mirrors of driven fixtures, eight mixed-port drives, and eight zero-excitation controls for 72 total cases. Require all states and readouts to equal the sealed independent reference exactly, exact conservation on complete cuts, and invariance to shuffled presentation of the event chain. Require all matched pair source histories to agree and their arm reciprocal angles to differ on at least one of the first three quiet events. Require every sign mirror to preserve the full clock traces and reverse the optical contrast. Freeze full forecast hashes and the initial register before opening the reference file.

## Canonical-locality audit

Audit the same isolated spring-chain Hamiltonian on the eight lowest opaque case IDs. Use state (p,x), with rotor momenta p and bond strains x. Its supplied Poisson matrix has blocks (0,−B^T; B,0), where B is the incidence matrix. The same antisymmetric matrix gives the canonical commutators between these variables after restricting to a fixed total-angular-momentum sector. Test exact preservation by S J S^T = J. This uses an external canonical quantization condition. Observed outcomes remain mechanical synthetic data.

For each selected fixture compare the following exact rational linear maps at a unit prescribed action pitch.

1. Full-block midpoint. Require exact energy, angular momentum and commutator matrix. Check whether an initially left-port momentum impulse has nonzero right-port momentum after one block solve.
2. Local energy-conserving edge rotations, sequential two-color composition. Require exact energy and angular momentum and finite sublayer support. Check whether the full commutator matrix changes.
3. Canonical local kick-drift-kick. Require exact angular momentum and commutator matrix and finite support. Check whether the supplied physical Hamiltonian changes.

Treat finite support as a structural schedule property and the end-to-end impulse as its concrete comparison. A wide block is a coarse implicit solve, so its tail is an obstruction to declaring the whole block a strictly one-hop physical event. The three-map comparison is a scoped counterexample and leaves general existence open. Check relevant identities in Lean and Z3 and preserve the unchanged score. Include the domains needed to connect this material result to quantum field theory, spacetime and gravity.

[Background on static and dynamic condensation](https://doi.org/10.1155/2010/273716)
