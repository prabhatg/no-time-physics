# Two cover prescriptions under the same test

[Protocol after review #672](review-plan.md) · [Implementation](covers.py) · [Summary](covers.log) · [Raw orders](orders.txt.gz)

## What is electric here?

Each cover carries a small interval with endpoint charges $(l,r)$ in the list $(-1,1),(0,0),(1,-1),(1,0),(-1,0)$. The three successive electric readings are $q,q+l,q+l+r$. Both Gauss differences are exact. The net charge is conserved along routed ports, including explicit sink records. For k covers, sector Q has dimension given by the coefficient of $z^Q$ in $(3+z+z^{-1})^k$. Every sector embeds when the outgoing count is at least k by appending vacuum. Equality of every sector requires equal counts. [Ports.lean](Ports.lean) proves the dimension obstruction independently of this alphabet.

The neutral block uses $n=l=-r$ and
$$
H_{nn}=2m|n|+R(q+n)^2/2,\qquad H_{n,n+1}=H_{n+1,n}=-1/2.
$$
The singly charged letters are spectators. The local gate is $\exp(-iH\Delta)$ with $e=\hbar=c=1$. Each interior vertex routes its incoming covers to the outgoing covers in increasing first-null-coordinate rank on the opposite endpoints. Pad with bare n=0 intervals if needed. Apply the gate to each departing interval. The source prepares bare states, and the tip reads an equally weighted random incoming link. Gates on incomparable nodes act on distinct factors. The wiring order and root are supplied. The clock uses the final population, so this prescription is offline.

**A.** For surplus inputs, transfer their full states into sink records. Trace over those records for an inclusive result. For growth, add bare states isometrically. This realizes a trace-preserving quantum channel. Each generator commutes with its own gate. Preparation supplies a bare interval with expected energy $Rq^2/2$ each time. Removing intervals exports energy. Preparing and discarding them is an open-system resource.

**B.** For a history multiply the same local matrix elements, summing over all intermediate letters, but project each surplus input onto bare vacuum. Sum squared amplitudes over the final tip states. In this product model each route of length k contracts to $U^k$ by ordinary matrix multiplication. Consequently
$$
D(\Omega,\Omega)=\prod_{j\in\text{sinks}}|\langle0|U^{k_j}|0\rangle|^2.
$$
This is the weight of successful projection, with Ω restricted by that boundary. The inclusive sum over a complete orthogonal sink basis gives one exactly and reproduces A. The sum over histories itself has no intrinsic normalization failure. Omitting outcomes is the specific source of loss. Reweighting a fixed preparation by its inverse survival can conceal it. A local scalar cannot undo a projection with a kernel on the full input space. [Restricted recovery](recovery.md) explains the exception.

The test inputs factor across wires, so B conditioned on success has the same per-host tip probability P as A. The per-preparation joint yield in B is DP, and the pooled conditional probability is $E[DP]/E[D]$. Agreement of the two per-host conditional results is enforced by factorization. We check matrix products in both coordinate schedules and separately contract via spectral powers. General entangled inputs can behave differently. The controls in [rescue.py](rescue.py) include coherent alternatives.

**Scope.** These ports carry internal field segments. Incoming and outgoing fluxes are not a single shared spatial field on the host. A pair has two endpoints inside a port. Only net charge flows from vertex to vertex, and the prepared ensemble occupies only its neutral sector. This does not solve a graph-wide electric divergence constraint with freely separating charges. The separate [closed scattering test](scattering.md) conserves momentum but does not supply this missing field. The tests cannot be multiplied into one successful theory.

## Numerical evidence

For each cell use 96 independent 1+1 diamonds at fixed event count, conditional on a Poisson process. Duration 4, area 8, densities 4, 16, 64. Use $h=$ longest interior chain and $T_c=(h+1.7711 N^{1/6})/\sqrt{2\rho}$, following [Baik, Deift and Johansson](https://arxiv.org/abs/math/9810105) with the mean supplied by B. This is an asymptotic correction. Every outgoing gate uses $\Delta=T_c/h$, including on short paths. Set R=q=1 and m=.7. The bare diagonal energies for n=−1 and 0 differ by .9. Pair formation here is off resonance, starting in a bare state with energy variance. It is not a vacuum decay rate.

| N | Raw clock | Corrected clock | Isometry possible | Unitary possible | Sink ports |
|---:|---:|---:|---:|---:|---:|
| 32 | 3.038 ± .041 | 4.154 ± .041 | .586 ± .006 | .183 ± .008 | 28.17 ± .57 |
| 128 | 3.403 ± .028 | 4.106 ± .028 | .564 ± .003 | .131 ± .003 | 153.34 ± 1.46 |
| 512 | 3.606 ± .020 | 4.049 ± .020 | .555 ± .0015 | .111 ± .0014 | 717.15 ± 2.76 |

Rest means ± one host-level standard error. Isometry includes equality. All 864 hosts have P above 1e−6. Rest-frame A has D=1 within 1e−10. The following table reports B and the common tip reading.

| N | P | Mean log D | Mean D | Mean DP |
|---:|---:|---:|---:|---:|
| 32 | .3888 ± .0053 | −9.59 ± .16 | (2.67 ± .97)×10⁻⁴ | (1.03 ± .36)×10⁻⁴ |
| 128 | .2614 ± .0063 | −25.25 ± .17 | (4.09 ± .90)×10⁻¹¹ | (1.13 ± .27)×10⁻¹¹ |
| 512 | .1349 ± .0041 | −49.26 ± .17 | (2.06 ± .64)×10⁻²¹ | (2.58 ± .77)×10⁻²² |

D has a long upper tail. Sample errors can miss rare outcomes. The falling P at fixed volume is a failure of density stability at these scales. No limit is inferred. Under paired boosts 4 and 16 rank ordering is unchanged exactly in the sample. Independent moving laboratories have maximum standardized differences 1.42, 1.64 and 1.25 across the nine columns by N, below the predeclared six-SE diagnostic. This low-power check is separate from the failed momentum-register boost. [Full means and uncertainties](covers.log) include every boost. In the compressed text the first three fields are N, boost and index, followed by nine scores, the rank permutation and the sequence of input:output valences. Trailing sector rows tabulate multiplicities in increasing Q for each valence.

## Static check and entropy

The local generator is identical on every host and for both boundary choices. A stationary eigenvector accumulates only a phase on a wire. The following deterministic comparisons therefore have zero host sampling variation, including at boosts 4 and 16. They are local spectral diagnostics, not late-time measurements or an interacting vacuum of the order. Use [LAW-0316 calibration](../LAW-0316/schwinger.md) and [mass perturbation theory](https://arxiv.org/abs/hep-th/9609155).

| Diagnostic | Target | Common block | Decision |
|---|---:|---:|---|
| Sea-subtracted mass response at R=1, m=q=0 | .159929 | .333333 | Fail |
| Ground energy shift at R=1, m=.02, q=1/4 | .003199 | .011522 | Fail |
| Same at q=1/2 | .006397 | .044659 | Fail |
| Same at q=1 | 0 | .173422 | Fail |
| Field crosses half at q=1, m=1 | R between 3 and 5 | .741 to .286 | Pass |
| Same at m=2 | R between 7 and 9 | .731 to .282 | Pass |

The mass response is $(1-2\langle |n|\rangle)/R$. At m=q=0 the ground vector is proportional to $(1,2,1)$, giving exactly 1/3. A single short interval has neither winding translation symmetry nor an extensive sea. The heavy brackets are discrete resolution intervals with supplied lengths. The uncoupled energy equality $R/2=2m$ already predicts their centers. The missing spatial dynamics prevent a claim of Schwinger screening on the order.

A future growth step increases available log dimension by $(l-k)\log 5$ for l outputs and k inputs. An isometry preserves all nonzero density eigenvalues. It generates no fine-grained entropy. Discarding a record can increase or decrease observed entropy. The [diamond experiment](rescue.log) changes it at fixed count. The orientation of preparation and disposal supplies an arrow. Count alone has not selected a thermodynamic direction, vacuum or cosmological boundary condition.
