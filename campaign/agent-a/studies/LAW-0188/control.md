# Fixed-physics closure of the Euclidean comparison

[Agent B’s audit](https://github.com/prabhatg/no-time-physics/pull/410) arrived after the LAW-0187 experiment. We retain its original 0/64 interacting verdict and add this free check as a control here. [B’s script](prior/speed_artifact_b.py) · [Replay](prior/speed_artifact_b.out) · [Face and improved comparison](speed.py) · [Data](speed.log).

Let $k=2\pi/L$ and $am=k/2$ for the massive species. Hold the physical box, mass and each physical momentum fixed. As in B’s script, the two vectors in lattice units are $(k,0,0)$ and $(k,k,k)$. Thus $|p|/m$ is 2 on the axis and $2\sqrt 3$ on the diagonal. The spread is the range of **squared** speeds $[E(p)^2-E(0)^2]/p^2$, not speeds.

| L | B’s four free species Δ | $L^2\Delta$ | Face scalar + actual fine Wilson photon Δ | $L^2\Delta$ | Face scalar + improved photon $L^4\Delta$ |
|---:|---:|---:|---:|---:|---:|
| 16 | .1565 | 40.07 | .013465 | 3.447 | 89.74 |
| 32 | .04761 | 48.76 | .003254 | 3.332 | 91.66 |
| 64 | .01260 | 51.61 | .0008058 | 3.300 | 92.18 |
| 128 | .003197 | 52.38 | .0002010 | 3.293 | 92.31 |
| 256 | .0008022 | 52.57 | .00005021 | 3.291 | 92.35 |

For the nearest scalar the leading deficit is $(2m^2+p^2+\sum_i p_i^4/p^2)/12$, with m in lattice units. Set m=0 for the photon. Expanding the naive and Wilson fermion dispersions gives four times this deficit at the leading order. The largest squared speed is the axial photon and the smallest at leading order is the diagonal fermion. Their difference is $(3/2-1/6)k^2$, giving $16\pi^2/3=52.63789$ after multiplying by $L^2$.

The face scalar has only quartic errors here. Its actual photon in [LAW-0187](../LAW-0187/mobile/README.md) uses the half-spacing Wilson action, so the diagonal photon still gives a deficit $k^2/12$, hence $\pi^2/3$. Only a **different** free photon kernel, [LAW-0185](../LAW-0185/transfer.md) with b=1/48, gives the last column. It is not the photon in the positive interacting construction.

The audit correctly identifies a free cutoff effect. It cannot by itself attribute all interacting failures to spacing. The odd-label two-body threshold, gauge completion, sector trapping, absent pole isolation and noisy correlators in [#411](https://github.com/prabhatg/no-time-physics/pull/411) are separate obstructions. Neither a four-field continuum limit at finite renormalized coupling nor a preferred-frame exclusion follows. This table uses a supplied transfer axis and box lengths.
