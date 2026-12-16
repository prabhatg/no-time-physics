# A delayed flux costs noise

[Plan](plan.md) · [Tower extension](tower.md) · [Readout](sample.md) · [Lean](Noise.lean) · [Exact and interval checks](diamond.log) · [Replay](replay.sh)

**A causal preparation can reproduce the retarded propagator, but matching three early Sorkin–Johnston intensities can force a much noisier late measurement.** On a four-event diamond at dimensionless coupling 1/2, a late π flux forces sink intensity at least 3√5/2 versus 1/√2 for a separately prepared spectral state. This factor of 4.743 is sharp. Matching the entire early joint state is impossible. The comparison assumes freely chosen final settings and no retroactive change of their causal past. A globally selected state can describe separately conditioned experiments.

## Link current and gauge freedom

Take event rows later than columns, μ=1/(2π√(6n)), L a cover matrix with entries of unit modulus on links, and u=μt where t is the mass squared. The physical retarded matrix is μG, with G=L(I+uL)⁻¹. Absorb μ in the intensity units. The prefactor needs a physical density. For a rephasing D of the vertices, L→DLD† and G→DGD† by the finite nilpotent expansion. Write H=(I+uL)⁻¹. For each link e let L_e contain that entry alone. Differentiating gives

    ∂ₑG=iH L_e H,    Σₑ (δᵥ,dest(e)−δᵥ,src(e)) ∂ₑG=i[Pᵥ,G].

Pᵥ projects onto event v. Inserting a diagonal mass variation instead gives δG=−G δu G, obtained by varying the vertex weights in G=L(I+uL)⁻¹. This gives a causal scalar sensitivity with no metric stress law. [Exact algebra](diamond.py) checks all four phase identities at generic complex link weights on the diamond.

For endpoints i→j with nonzero amplitude, the path insertion Jₑ=(H L_e H)ⱼᵢ/Gⱼᵢ has divergence δᵥⱼ−δᵥᵢ. Its real part is the phase derivative of the amplitude's argument. Its imaginary part gives −½ times the log-intensity derivative. These are conditional sensitivities, potentially signed or singular at destructive interference. They do not specify vacuum current, gauge-action normalization or energy density. The same covariance transports color matrices on links under independent changes of basis, without generating Yang–Mills dynamics.

## State and operational choice

Impose [the earlier charged-field ansatz](../../LAW-0192/state/README.md) with the present row convention, [φ,φ†]=K=i(G−G†), [φᵢ,φⱼ]=0. Let Wᵢⱼ=⟨φᵢφⱼ†⟩ and V=W−K with Vᵢⱼ=⟨φⱼ†φᵢ⟩. Both are positive. At a single event φ and its adjoint commute. A local intensity means Wᵢᵢ. This is a normalized field second moment, distinct from a photon count. All comparisons below use fresh preparations, with no earlier destructive measurement on runs scored at the sink.

A universal causal rival takes two independent charged boson modes per event, in their joint vacuum. With s>0 set

    φ=U a + D b†,    U=(sI+iG/s)/√2,    D=(sI−iG/s)/√2.

Here a and b carry opposite charges. Then UU†−DD†=K exactly. Both factors use only ancestors and the event itself, and obey covariance with rephased modes. Thus W=UU†, V=DD† satisfy the commutator for any flux history. This dilation requires fresh variables. The scale s is extra noise calibration. The field rows are operators on a common Fock space, without any assumption that the map a→φ is a canonical transformation or a closed-system evolution. In this centered gauge-invariant Gaussian preparation local intensity has variance Wᵢᵢ². For ordered products of two intensities Wick contraction gives the connected part VⱼᵢWᵢⱼ. For spacelike pairs this equals |Wᵢⱼ|². Timelike products need a measurement prescription before interpretation as a record.

## The sharp diamond bound

Call the source S, arms A,B, output O. Gauge the first two edges to unity. The last pair are 1,z, with |z|=1 controlled after the arms. Set R=(A+B)/√2 and D=(A−B)/√2 for the bright and dark field modes in this frame. Rephasing the arms requires the corresponding transport back along the first links. For G the two-step amplitude is −u(1+z).

For z=1 the spectral prescription W=(|K|+K)/2 has |K|=K²/(2√(1+u²)). For z=−1, |K|=√2 I. [SymPy](diamond.py) checks the squares, with positivity immediate in each case. At z=1 the intensities are

    X=W_SS=(1+2u²)/(2√(1+u²)),    W_AA=W_BB=1/(2√(1+u²)),
    W_DD=0,     W_OO=X.

At z=−1 all four individual intensities are 1/√2. Recomputing the prescription generally changes even the source record. For u=1/2 calibrate s²=3/√5 in the fresh-mode rival. The early source then agrees at z=1 and stays fixed. Each arm gives 7√5/15, failing the calibration 1/√5. The fresh-mode sink intensities are 4√5/5 and 19√5/30 at the two settings.

Now allow arbitrary positive preparations with a common past. Require only the above three z=1 individual early intensities unchanged at z=−1. For any two modes of zero self-commutator the positivity of W,V bounds |Kᵢⱼ|≤2√(WᵢᵢWⱼⱼ). [Noise.pair](Noise.lean) proves this implication for the two Gram contractions along the imaginary axis by realifying the inner products. Since |K_RS|=|K_OD|=√2 at z=−1,

    W_RR≥1/(2X),   W_DD=W_AA+W_BB−W_RR≤u²/[(1+2u²)√(1+u²)],
    W_OO≥(1+2u²)√(1+u²)/(2u²).

At u=0 even the individual calibration is impossible at both settings. At any u the full z=1 spectral prefix fixes W_DD=0 and fails for finite W_OO. These lower bounds assume no Gaussianity. [Noise.bound and impossible](Noise.lean) and [Z3](diamond.log) prove the scaled implications for u=1/2. If a direct S→O amplitude is added while holding the same early calibration, both commutators used in the proof are unchanged. This does not justify using the same calibration for a different spectral model.

**Sharp witness.** Take x=X and y the displayed upper limit on W_DD. In order S,R,D choose two-column rows

    U_S=(√x,0),   U_R=(i/√(2x),0),   U_D=(0,√y).

For z=1 use U₊=−U_S−√2 u U_R and for z=−1 use U₋=(0,i/√(2y)). Use the second creation factor equal to the complex conjugate of these rows. Their two Gram matrices differ by K at each sign, with the prefix shared and the bound saturated. [Exact symbolic checks](diamond.py) cover all u>0. For general z take linear combinations of both output operators with coefficients (1+z)/2,(1−z)/2. The components use disjoint modes, so the output self-commutator still vanishes. This assumes a coherently prepared arm pair with a shared reference and enough routed variables. It proves attainability in the positive causal covariance class, without constructing a local closed dynamics.

**Conditional tower estimate.** Combine independent scalar copies at common charge with field amplitudes of squared weights dS/B_total, treating the photon term only as a scalar proxy. Since this graph has no paths longer than two, the mixed commutator uses exactly u=μρ/B_total. This identity does not hold on general orders. At B_total=8 ln(2)/3, ρ=.2720096302, [Arb](diamond.log) gives

| n | u | Minimum minus sink | Ratio to recomputed SJ |
|---:|---:|---:|---:|
| 4.67328653325 | .00442307 | 25559.036 | 36145.94 |
| .2720096302 | .01833338 | 1488.846 | 2105.55 |

These large conditional numbers require precise calibration. An additive error ε in the arm sum increases the dark allowance by ε if X is exact. Keeping X only to finite precision also requires using its upper endpoint in the inequality. Under a common positive mixture of mass channels, the nonlinear spectral state of the mixed commutator is generally different from a mixture of separate spectral states.

**Exploratory readout.** At u=.5, measure the commuting sink quadratures on 64 independent minus preparations with known gain and no omissions. Under the centered circular Gaussian assumption use the sample mean of squared modulus and a threshold twice 1/√2. Each intensity divided by its mean is exponential. For threshold ratio c to the mean, the one-sided Chernoff error is at most exp[−64(c−1−log c)] by optimizing the exponential moment. [Arb](diamond.log) bounds the spectral false alarm by 2.96×10⁻⁹ and a miss at the causal floor by 1.18×10⁻⁸. These are sensitivities within the two assumed preparations. No detector bandwidth, gain stability or loss model is derived.

## Can the path sum itself route charge?

A different passive device has one complex mode per cover. At an internal vertex let every incoming mode contribute −u to every outgoing mode. The rank-one transfer matrix has singular value u√(d_in d_out). A passive completion exists exactly when this is ≤1. Use normalized uniform input and output vectors, mix the common mode with one vacuum port by a two-mode rotation and route all orthogonal inputs to spare outputs. The missing intensity leaves as charge in the unused ports. If the singular value exceeds one, a uniform unit input would amplify charge without a source. Unbounded degrees preclude a fixed positive u on arbitrary orders. At t=.12628 the maximum equal internal degrees for the two model densities are 263 and 63 respectively.

A balanced source and receiver on the diamond give amplitude −u(1+z)/2 in the bright output. For one prepared quantum the bright, dark and missing probabilities are u²(1+Re z)/2, u²(1−Re z)/2, 1−u². [Z3](diamond.log) checks the balance and a failing degree product six at u=.5. The bright probability at u=.5 switches from .25 to zero while .75 is lost to the side ports. Complete independent phase scrambling predicts .125 at both settings and the same total survival. This is a unitary extension for normalized input and readout ports. It does not realize simultaneous unit-strength source and receiver fields at every vertex, and its single-particle amplitudes are distinct from the vacuum noise test.

The causal order sequences the interventions. Neither duration nor physical length is calculated from these counts. The embedding, intensity normalization, phase settings, external energy and detector support remain inputs. A fundamental metric with identical statistics survives. Run bash replay.sh with the parent pinned Python and Lean environments.
