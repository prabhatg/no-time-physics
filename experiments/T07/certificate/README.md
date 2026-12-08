# Continuous crossings at exactly the same A reading

This a posteriori certificate checks the two route families selected in T07. For each family there is a real hopping magnitude at which the conditional A reading equals exactly 1/5. Throughout the two certified hopping brackets, B is in disjoint intervals. The numerical libraries provide trial matrices. Integer and rational arithmetic verifies all inequalities used to infer existence and separation. This calculation treats the Hamiltonian, couplings and absorbing port as exact model specifications. The result concerns one signed A observable.

| Route | Certified B interval anywhere in its bracket |
|---|---|
| AB / AB. | [0.119039707730, 0.119356496604] |
| AB / .BA | [0.183781793684, 0.184368426654] |

The lower bound on the gap is 0.064425297080. The bracket centers are rational approximations to the stored numerical route settings. Exact equality occurs at an unspecified real root in each bracket. The endpoint A bounds, rational bracket centers and radii are in [bounds.csv](bounds.csv). The decimal bounds in the table are rounded outward.

## Reproduction

From the T07 directory run the following command. It reads the A-only selection output and assembles the full graph independently.

```sh
python certificate/certify.py --routes locked.csv --out /tmp/T07-bounds.csv
```

## Verification argument

Write K for the no-detection generator. A change of hopping by δ changes K by a matrix of operator norm |δ|. Let K₀ denote its value at the center. The checker constructs a positive definite rational matrix P = LL† + εI, where L has exact dyadic entries and ε > 0. Using maximum absolute row sums for Hermitian matrices, it bounds the operator norms of P and I + K₀†P + PK₀. If r is the bracket radius, then throughout that bracket

```text
γ = 1 − bound(||I + K₀†P + PK₀||) − 2r bound(||P||) > 0,
K†P + PK ≤ −γ I.
```

This gives exponential stability and a uniform bound c = bound(||P||)/γ for the integrated propagator acting on Hermitian inputs in trace norm. Indeed, integrating the derivative of e^(K†t) P e^(Kt) bounds the integral of e^(K†t) e^(Kt) by P/γ. For a positive input Y this bounds the trace of its integrated propagated state by c Tr Y. Decompose an arbitrary Hermitian residual into its positive and negative parts to obtain the trace-norm bound.

The exact launch integral X solves KX + XK† = −|launch⟩⟨launch|. For a rational Hermitian trial X̂ at a bracket endpoint, its error in trace norm is bounded by c times the trace norm of its equation residual. The sum of the absolute real and imaginary parts of all entries upper-bounds that trace norm by the triangle inequality applied to matrix units. At the center, the same bound applies to every hopping in the bracket after increasing the residual bound by 2r times the entry-sum bound for X̂. All error bounds are computed after quantization, with arbitrary-size integers and fractions. Stability gives complete collection because K + K† is minus the port projector in the chosen units. Therefore the measured conditional quadratures equal the unnormalized port expectations; their embedded analyzer operators each have operator norm one.

Both endpoint A enclosures strictly bracket 1/5 on each route. Stability guarantees continuity of the Lyapunov solution on the interval, so the intermediate value theorem yields at least one exact target crossing in each bracket. The B enclosures hold everywhere in the brackets, including those crossings. No claim of uniqueness of either hopping is needed. The existence step and norm argument are given here as mathematics; the checker verifies their finite rational inequalities.
