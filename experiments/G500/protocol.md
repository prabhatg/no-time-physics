# G500 · An independent ruler follows transient electronic stress

At finite mass, does a charged bond adopt the instantaneous static equilibrium length at every readout?

## Registered rules and information

Candidate: integrates the moving endpoint and electronic stress. Rival: sets the bond instantly to the lower-state static force root, matching the stationary reference. Both fit the designated control described in the calibration and protocol. Only two independent endpoint marks determine span. The charge population and spin analyzer have no role in the ruler calibration. The fixture definitions are in cases.json. Numeric forecasts and all competing maps are in forecasts.json and model.py. Labels never enter the scientific score.

A free marked spring drives the hopping t=t₀−αq and also receives electronic force −2αp⟨X⟩ from the covalent/doubly occupied singlet. Its Hamiltonian is H=[[0,−2t],[−2t,U]], plus a zero-energy reference triplet when the Ramsey clock is used. Newton's equation is Mq″=F−kq−2αp⟨X⟩. The shared dynamical coordinate creates reciprocal feedback within each specified Ehrenfest trajectory. The signed Ramsey reference reads Im⟨ψ(0)|ψ(final)⟩. Spin population p is 1/2 for an equally populated triplet reference. The marked endpoint reads L₀+q without an optical or atomic clock calibration.

The predictor splits the mechanical drift and spring kick from the exact two-state electronic propagator, integrating its force over each fixed-q substep. The benchmark directly solves coupled complex-amplitude Schrödinger and Newton equations and locates gate crossings with an independent adaptive DOP853 root and tighter tolerances. The solver supplies a common evolution parameter, model mass and spring, marked distance, drive and phase sign, Hamiltonian, singlet/triplet analyzer and independently calibrated phase per integrated energy. c and G are absent. Classical nuclei and classical preparation mixtures are assumptions. The stage is isolated between preparation and readout; the constant force is included in the energy ledger.

## Scoring

The residual is forecast minus observation in marked length units. A single returned case outside 0.001 falsifies transfer on the registered set. Every issued configuration appears, including the quiet standard or symmetry control, an active intervention, a short return-budget test and a full detector. The last two cases deliberately block readout with a transaction budget or capacity flag, separately from physical integration. All other configurations yield deterministic instrument expectations. No finite-shot measurement uncertainty is assigned. The second resolution in scores.csv independently checks numerical convergence. A corresponding laboratory residual after independently verifying the material and instrument parameters would challenge this effective rule.

The original score saved numeric rows before summary serialization encountered a NumPy boolean count. A reporting-only correction converts the two evaluator scalars to Python floats before JSON formatting. All frozen physics inputs, forecasts and scoring criteria are retained.
