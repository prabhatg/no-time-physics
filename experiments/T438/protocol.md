# T438 · A moving mark triggers a charged two-state clock

Does the electronic population at a physical mark crossing retain the electronic force on that same moving mark?

## Registered rules and information

Candidate: propagates reciprocal electron/mark feedback until the endpoint itself crosses the marked gate. Rival: uses the same strain-dependent hopping but omits its force on the clock trigger; the models coincide at release and at zero active population. Both fit the designated control described in the calibration and protocol. Only the mark crossing opens the site counter; final occupation is an ideal ensemble frequency. Trigger times are evaluator diagnostics. The fixture definitions are in cases.json. Numeric forecasts and all competing maps are in forecasts.json and model.py. Labels never enter the scientific score.

A free marked spring drives the hopping t=t₀−αq and also receives electronic force −2αp⟨X⟩ from the covalent/doubly occupied singlet. Its Hamiltonian is H=[[0,−2t],[−2t,U]], plus a zero-energy reference triplet when the Ramsey clock is used. Newton's equation is Mq″=F−kq−2αp⟨X⟩. The shared dynamical coordinate creates reciprocal feedback within each specified Ehrenfest trajectory. The signed Ramsey reference reads Im⟨ψ(0)|ψ(final)⟩. Spin population p is 1/2 for an equally populated triplet reference. The marked endpoint reads L₀+q without an optical or atomic clock calibration.

The predictor splits the mechanical drift and spring kick from the exact two-state electronic propagator, integrating its force over each fixed-q substep. The benchmark directly solves coupled complex-amplitude Schrödinger and Newton equations and locates gate crossings with an independent adaptive DOP853 root and tighter tolerances. The solver supplies a common evolution parameter, model mass and spring, marked distance, drive and phase sign, Hamiltonian, singlet/triplet analyzer and independently calibrated phase per integrated energy. c and G are absent. Classical nuclei and classical preparation mixtures are assumptions. The stage is isolated between preparation and readout; the constant force is included in the energy ledger.

## Scoring

The residual is forecast minus observation in double-occupancy probability. A single returned case outside 0.001 falsifies transfer on the registered set. Every issued configuration appears, including the quiet standard or symmetry control, an active intervention, a short return-budget test and a full detector. The last two cases deliberately block readout with a transaction budget or capacity flag, separately from physical integration. All other configurations yield deterministic instrument expectations. No finite-shot measurement uncertainty is assigned. The second resolution in scores.csv independently checks numerical convergence. A corresponding laboratory residual after independently verifying the material and instrument parameters would challenge this effective rule.
