# Independent integration of first-click probabilities

This post-score audit computes the complete near and far click matrices for the locked routes of a time-independent graph with calibrated couplings. It supplies an independent infinite-window check of the time propagation and Lyapunov methods. The eigenmode calculation uses binary64 arithmetic. The separate dark-state rank tests use exact modular and rational arithmetic.

## Infinite-window benchmark

The code numbers the two arms first, then the launch, port and receiver. Its basis groups entries by internal state. Assemble the complex no-click generator K from the individual undirected bonds. If V collects the right eigenvectors, write the launch as V c and define W=V diag(c). For distinct sites the record channels are independent. Integrating the wavefunction products over t∈[0,∞) gives

    X = W I W†,     I_rs = −1/(λ_r+conj(λ_s)).

For each class sum its individual 3×3 diagonal position blocks of X and multiply by the uniform positive click rate. This sums probabilities across first-click sites and times while preserving the internal coherences in each blocked record. Loss in K counts trajectories only up to the first click. Near, far and infinite survival exhaust the launch probability. The code checks eigenvector condition, pole decay, covariance residual and probability closure. The two main route families are pure, and no input is fitted in this audit.

## Exact absence of a dark sector at the decimal settings

The generator has a nondecaying state only if the state is an eigenvector of the full Hermitian hopping Hamiltonian and has zero amplitude at every monitored cell. The equation at the first receiver cell then forces the three port amplitudes to vanish. Conversely, a port-invisible eigenvector of the 24-dimensional graph Hamiltonian extends by zero onto the finite chain. For real symmetric H_graph, form the span of H_graph^n |port,j⟩ for j=S,A,B, n=0,…,23. Its orthogonal complement is invariant under H_graph and is precisely the invisible subspace. A rank of 24 modulo the prime 2,147,483,647 proves the rational matrix has full rank at the locked decimal hoppings. This gives exactly zero dark mass for all rates at these controls. The independent eigenmode integrator requires this full rank and a well-conditioned eigenbasis. A rank-deficient lock requires a projected integrator.

A separate control uses arms AB. and A.B with all hoppings equal to one. The explicit integer zero-energy mode in dark_control.py has squared norm 120 and launch amplitude −2. A 23-dimensional port Krylov space and this mode together establish that the exact silent fraction is 1/30. This dark control requires no B-phase measurement.

## Reproduction

Use the numerical environment specified in [the checkpoint](../environment.txt). From this directory run

```sh
python modal.py --routes ../routes.csv --out /tmp/T15-modal --rates 0.25 0.5 1
python compare.py --primary ../matrices.csv --modal /tmp/T15-modal/modal_matrices.csv
PYTHONDONTWRITEBYTECODE=1 python dark_control.py
```

[Recorded modal and rank diagnostics](modal_summary.csv) · [All complex matrix entries](modal_matrices.csv). The comparison includes every primary near/far route entry at the requested detector rates. Blank and detached checks are separate references. The maximum allowable absolute complex-entry disagreement in the audit replay is 10⁻⁸. See the main report for tighter measured agreement.
