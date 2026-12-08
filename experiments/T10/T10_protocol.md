# T10 frozen protocol · Is the second clock's disagreement a disturbance?

Frozen before calculating any route scores. Deterministic enumeration, no seeds. T10 addresses weak coupling in the two-arm, three-internal-state apparatus of T06. It uses a new pair fixed by contact placement alone and a finite collection gate, so its predictions do not depend on how T07 selects routes.

## Candidate and discriminator

An isolated, resonant source and probe j held in contact for a prescribed duration u produce Q_j = sin(2 g_j u), with signed quadrature Q_j = −2 Im rho[j,S]. Each probe's rest slope is 2 g_j with phase measured in radians. The common interval rule predicts equality of Q_A/(2g_A) and Q_B/(2g_B) in the weak limit. More generally, if A alone determines B, routes sharing A must share B. Compare two routes with identical hopping and A contact sites, moving one B contact across arms. At zero coupling the spatial motion is identical. We predict the two A slopes match and the B slopes split. The competing rule predicts each local reading from its contact-weighted exposure in the collected ensemble.

## Inputs and cases

The inherited model has a localized launch S at the splitter, a collecting port of width κ=1, coherent bidirectional hopping, real resonant couplings, and no internal free phase or dephasing. Each arm contains three sites. One hop links each endpoint to each arm. Every upper edge has hopping −1. Every lower edge has hopping −h; h=.55 primary, .80 secondary, 1 symmetric control. A contacts the middle site of each arm. B contacts either the first upper site or the first lower site, counting from the launch. These two routes have identical numbers and types of contacts. In a co-located positive control B contacts both A sites; in a blank-B control B contacts no site. Both configurations retain A. Exchange amplitudes are g_A=(2/3)ε and g_B=ε with ε=.08,.04,.02,.01,.005,.0025. Collect all arrivals up to T=12 primarily and T=6,24 in sensitivity tests. Time units ℏ/J, J=upper hopping magnitude. Source, graph, contact projectors, gate, real signs, absorber and action convention are supplied. The detector accesses the conditioned internal density matrix in repeated analyzer runs. It never reads the evolving wavefunction or jumps' individual timestamps. The gate uses an external clock.

## Calculations and frozen scores

Compute the full finite-strength open-system collected density. Save its total mass, both populations, both source-relative quadratures for each probe, and each rest-slope-normalized reading. Compare with a calculation on the unprobed spatial graph only. With survival propagator U(t), source s(t)=U(t)|launch>, projector P for the contact, and M=1−||s(T)||², that independent first-order prediction is
I(P) = Re ∫ s(u)† [1−U(T−u)†U(T−u)] P s(u) du / M.
Also save the unconditioned occupation integral ∫ ||P s(u)||² du and the finite-gate correction. Do not estimate the benchmark by fitting the finite-strength slopes.

1. On the primary geometry and gate the benchmark A difference must be below 1e−10 and the absolute B difference above .05 ℏ/J. At ε=.0025, require an A difference below .002 and B difference above .05.
2. Both probe readings on both primary routes must differ from their respective first-order benchmarks by less than .002 at ε=.0025. For symmetric arms the B difference at T=12 must be below 1e−9. The primary co-located B and A readings must have magnitude above .05 and match within 1e−9. A blank B must give zero within 1e−9. Apply control bounds to ε=.0025.
3. At h=.55 and T=12 on both principal routes check delivery plus survival within 1e−7 at the smallest coupling. Require the benchmark and finite-strength readings to change by less than 1e−7 when quadrature steps of at most 1/32 are halved twice. Record failures and all sensitivity cases. The difference threshold .05 is absolute, 25 times the allowed weak-coupling offset.
4. Keep T fixed when taking ε to zero. No inference about infinite collection or commutation of limits follows. Record why dark components can matter if T is removed. The labels concern effective gated clock readings; the model supplies conventional quantum time and space.
