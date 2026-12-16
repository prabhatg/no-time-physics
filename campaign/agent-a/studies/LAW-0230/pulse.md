# Two sources that agree separately

[Calibration](fit.py) · [Arb output](fit.log) · [Independent time integration](checks.log) · [Energy experiment](energy.md) · [ODE and mode solution](energy.py) · [Results](energy.log)

## Which response was calibrated?

Use the [three-metric action](gravity.md) with q the Euclidean kinetic operator and g²=13.2910390806844 from the parent. For transverse waves at k, replace q by D=∂ₜ²+k² with retarded conditions. The record port on L is a derivative insertion O_L=q h_L/g, implementable at linear order as a contraction with a linearized Einstein tensor. The two matter species make *direct* metric insertions with charges independent of g. A null species on j reads hⱼ. We have introduced a convention for reading the derivative of a metric. We have not derived the matter susceptibility of [the earlier five fields](../LAW-0228/transfer.md) from this action.

The projected diagonal is X=1+c₁q+q²(D_LL−1/q)/g². This definition subtracts a local q/g² term and adds the two displayed contacts. Use c₁=0 for the mid-pulse baseline. The raw mixed signal is qD_Lj/g. The massless part contributes 1/g during the drive and vanishes afterwards. In the opposite-leaf case the *total* instantaneous feedthrough vanishes because 1−A+B=0. Thus calibration by removing an arbitrary prompt response would discard a physical difference.

With p(k)=X(4q)−4X(q)+3, q=k², each massive pole z contributes d·12q²z/[g²(z+q)(z+4q)], with d=A or B. Set P=.443923313481635 and H=.0296930900839314 at k=.5,.25. Clear denominators, isolate the real roots of the resultant in s and recover t from the linear subresultant. The leading coefficients are nonzero at the isolated physical root, the denominators positive. [SymPy and Arb](fit.py) isolate a solution with 12<s<14, s<t<15 and enclose both target differences at zero. We make no global uniqueness claim.

    s=13.1779289617,     t=13.4100382829,     p=.0086543123993,
    A=57.7746650376,    B=56.7746650376.

The extra reading at k=.125 is .001888505485, .08661% below .001890142477. This fails an exact three-point match and passes the frozen 1% tolerance. The two probe placements have exactly the same individual tree spectra at linear order. The two *nearby* resonances would be detectable with sufficient energy resolution. Independent pole weights, thermodynamic pressures and charges of the original continuum are not claimed.

## A held-out mixed pulse

Use f=sin⁴(πt/2) on [0,2] with k=.5. For each pole z let y solve (D+z)y=f from rest. Then D y=f−zy and D² y=Df−zf+z²y. The centered pulse transform is 3π⁴ sin ω/[ω(ω²−π²)(ω²−4π²)], ω=√(z+k²), giving the delayed y by multiplying by sin[ω(t−1)]/ω. The direct mixed response is the sum of D y times the signed residue divided by g, plus f/g. Compare both placements using the same drive and sign reference.

| Reading | Single-pole reference | Same leaf | Opposite leaves |
|---|---:|---:|---:|
| Individual X at 1 | −102.407774 | −102.405697 | −102.405697 |
| Individual X at 3 | 155.680776 | 155.691139 | 155.691139 |
| Raw mixed at 1 | — | 5.897556 | .072625 |
| Mixed at 3 | −42.702718 | −42.693238 | −.327968 |
| Filtered mixed at 3 | 534.0500 | 534.0739 | 8.4841 |

The filtered row uses the [parent compact quartic window](../LAW-0229/action.md) of half width .25. Multiplication by 15[(3−l²)sin l−3l cos l]/l⁵ with l=ω/4 gives the centered average of a sinusoid. Applying D to the mixed waveform inside the integral multiplies each term by −z. Thus the window measures g times the **cross** record, not necessarily g times the local record. The normalized opposite output is .015886. Swapping source and meter preserves D_LR=D_RL. Reversing drive polarity flips the linear signal. The retarded response vanishes before the pulse. [Separate convolution](checks.py) checks switch and delayed times, including ±.1 offsets. The [arrival tests](tags/README.md) first used the parent atom. The [two-mode calculation](joined.log) below recomputes the bound for this tree.

## What gravity must count at second order

Take a common background metric γ and fluctuations hᵢ. For the shared infinitesimal perturbation all three hᵢ shift equally. The first variation of every matter action gives its full Hilbert tensor. For the gravitational kinetic terms, the coefficient of a common leg and modes α,β is Σπᵢ vᵢα vᵢβ=δᵅᵝ in the normalized basis. [Lean](Tree.lean) checks the bilinear polarization before normalization. The potential is zero on the common background and its quadratic differences covariantize the massive terms. More explicitly, define I₂[γ] as the second variation in fluctuations, including the Einstein curvature terms on that background. Then the common equation to second order takes the background-field form

    M² G[γ] = Σ Tᵢ + T_wave + higher orders,
    T_wave,μν = −2 δI₂[γ] / (√−γ δγ^{μν}).

Here ΣTᵢ includes perturbed matter, pumps and constraints on the matter state. Terms linear in a noncommon mode cancel by orthogonality. Differentiating I₂ with respect to the common metric is precisely the cubic insertion of one long-wavelength common leg. This defines a perturbative source up to gauge, background splitting and boundary improvements. There is no unique local gauge-independent gravitational energy density. For a free transverse polarization in the common flat frame the integrated translation energy after canonical normalization is

    E = ½ Σα ∫ [ḃα²+|∇bα|²+sα bα²] d³X.

In the flat reduction a spatially uniform lapse N replaces the time term of the action by ḃ²/(2N) and the gradient plus mass terms by −N[(∇b)²+s b²]/2. Its negative derivative at N=1 gives this energy. Take localized packets or a normalized periodic mode. Terms from variations of the background curvature integrate to boundary improvements for a constant lapse variation. Internal reaction impulses cancel. Work done on waves must be debited from the apparatus. Keeping the waves and omitting their contribution to the common source would violate this variation and energy balance. This is the leading self-coupling argument, not a general second-order solution for arbitrary colliding spin-two fields.

## A different experiment with the same fit

A real unit-normalized standing mode has zero net momentum. Use two pumps producing real transverse stress quadratures with the same envelope above. Their prescribed TT parts do not by themselves model positive matter. They require background rest energy and an actuator. With u=(1,√A,√B), parity r=(1,±1,1), polarity j=±1, relative delay τ and c=1 for direct drive or cα=−sα/g for a derivative first drive, the exact radiated energy after the drive in this **linearized** mode is

    Eα=½ |uα F(ωα) [cα+j rα exp(iωατ)]|².

Only the residue matters after switch-off. Independent time integration computes signed work Wᵢ=∫∑ forceᵢα ḃα dt. Each work integral is subtracted from the corresponding reservoir. Their sum matches the final modal energy to 10⁻⁷ in all 16 designs. Negative work means energy returned to the pump. The integral of absolute drive times the sum of integrated absolute drives bounds each withdrawal because the free cosine velocity impulse has magnitude at most one. A capacity of 1746 for the direct pump and 4845 for the derivative pump suffices at this normalization. Work scales quadratically with overall amplitude. These are finite accounting bounds. The actuator, body stresses and readout are not closed by prescribing a force.

| Direct drives | Delay | In-phase energy | Reversed energy | Contrast |
|---|---:|---:|---:|---:|
| Same leaf | 0 | 42.96386 | 0 | 1 |
| Opposite | 0 | 21.64096 | 21.32290 | .0074031 |
| Same leaf | .25 | 34.70952 | 8.25434 | .61575 |
| Opposite | .25 | 21.72567 | 21.23818 | .01135 |

At zero delay on opposite leaves the common and even modes carry all the in-phase energy, the odd mode alone carries the reversed energy. The total energy of the entire isolated device, including reservoirs, can remain identical. Reading only that total will miss the redistribution.

Assume a calibrated binary port with mean .85 times the contrast, independent survival .8 and silence scored zero. A threshold at normalized contrast .5 leaves margin >.45 in the zero-delay pair. Hoeffding gives 79 independent attempted signs for ≤.05 error per hypothesis. With known gain the information for contrast c is .8·.85²/(1−.85² c²) per preparation. A plus/minus calorimetry ratio need not give this binary experiment for free. The independent [conservative pair model](readout/README.md) includes missing signs and a routing rival. A fixed unitary can make an orthogonal input appear common for all drives if the monitor is downstream. Trusted access, timing, gain, directional isolation and erasure are genuine assumptions.

## Using independent count records in the same prediction

[Additional design](joined.md) · [Calculation](joined.py) · [Results](joined.log)

Use the [tag protocol](tags/README.md) with 512 midpoint choices, expected switch-off count 10¹² and 10⁹ attempted signs at survival .8. Its causal trigger counts arrivals after the drive starts. For midpoint uᵢ the target is the first count ≥ceil[R(uᵢ/2)⁴] with R measured at switch-off. The independent wavelength reading uses adjacent crest tags and shared interval counts. There is no light travel time substitution for the measured wavelength. Under stationary sampling and the stated finite offsets, the bounds are .00001594 in model time and .0004834 relative on k, before adding .0001 latency.

Sum the absolute mode envelopes to get a common scale Y=48.51244, and their frequency-weighted magnitudes to bound the derivative by 178.528. Retain signed modes when evaluating the quadrature itself. The geometry and latency cost ≤1.921 in filtered units. The sign error adds ≤1.369 by the independent conditional Hoeffding bound and the midpoint bias adds <.0071. At joint probability ≥95% **per design**, the filtered output lies in [530.778,537.370] for same-site probes or [5.195,11.773] for opposite-site probes. Both exclude a calibrated zero response. This is a forecast at ideal information access, with no detector constructed.

A doubling of the sampling intensity after switch-off changes the limiting same-site reading to −99.27, and an unknown .5 latency changes the opposite-site reading to −23.46. The trigger sequence alone cannot validate its density law. Compact spatial labels cost at least 3141.59 model energy units and the proposed sharp autonomous switch at least 2820.55. Each separately exceeds the [illustrative 100-unit screen](tags/README.md). These are mechanism-specific lower bounds. Do not add them when the same device serves both purposes. The calculation grants the phase, labels and preparation of k=.5. Its uncertainty in k is applied to the recovery filter. A physical change in the launched spectrum would require a new calculation.
