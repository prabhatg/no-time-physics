# Can a hidden helicity instability heat visible particles?

A light charged mediator can take energy from the field and still frustrate heating. Its directed current can suppress the electric field so strongly that too little total work is drawn from the rolling scalar. In the opposite limit a heavy spectator leaves a growing mode that can avoid the visible conductor. I obtained two bounds in separate limits. An intermediate, interacting plasma remains an open case.

[Design](plan.md) · [First-hit protocol](refinement.md) · [Exploratory mixing test](mixing.md) · [Lean](Portal.lean) · [Axioms](Portal.log) · [Arithmetic](check.py) · [Results](check.log)

## Physical assumptions and first-hit bound

I received the rolling potential scale, M, axial vertex, four f benchmarks and the question about a hidden portal. This internal physical review uses no simulated trajectories. Work in local physical GeV units with the supplied FLRW metric. Take a hidden Maxwell field with −φ X X̃/(4f), a Dirac fermion ψ of vector charge q and fixed mass mψ. Equal left and right charges cancel the gauge anomaly. Pair creation leaves total vector charge zero but can build a current and axial charge. Independent hypercharge assignments can also be vectorlike, or the two Maxwell terms can mix kinetically. All couplings, masses, orientations, spatial scales and the initial vacuum prescription are inputs.

Let μ=|φ̇|/f≤U=√(2A)/f, H₀=√(A/3)/M, A=(1500 GeV)⁴. Ask how much cumulative work can be drawn in T≤H₀⁻¹. Use a circularly polarized Beltrami mode of physical momentum p≥0 in an expanding patch. Choose signs with E,B≥0 and the drive adding energy. Assume at most N coherent intervals satisfying

    Ė+2HE=(μ−p)B−J,     Ḃ+2HB=pE,     J≥0.
    ρ̇_X+4Hρ_X=μEB−EJ,     ρ_X=(E²+B²)/2.

Allow loss of current memory at interval boundaries, preserving the field energy bound and permitting no extra source. This is a model of favorable patches. Superposed noncollinear waves, returning currents, polarization energy exchange or motion outside this sign class require a new calculation. The quantum vacuum itself needs a separate mode calculation. Here start the classical large-occupation description with no preloaded matter and total seed energy ≤10⁻¹⁰ D, where D=π²(106.75)170⁴/30=2.9332×10¹⁰ GeV⁴. Reaching that visible density from this channel requires seed plus accumulated pump work ≥D even with perfect conversion and zero redshift losses.

For locally constant parallel fields the Dirac pair rate per physical volume is q²EB coth(πB/E) exp(−πmψ²/(qE))/(4π²). Accelerated pairs each give approximately 2q of directed current in natural units. See [Domcke, Ema and Mukaida](https://arxiv.org/abs/1910.01205), especially the induced-current discussion. Adopt the explicit comparison hypothesis

    J̇+νJ ≥ β EB exp(−a/E),      β=η q³/(2π²),      a=πmψ²/q.

Here ν includes expansion and current relaxation, and η allows suppressed response. This inequality is an assumption about macroscopic transport. It uses coth≥1 but needs the current to build promptly. The exact massive current can lag behind pair production. Pauli blocking, rescattering, rapid reversals, a visible compensating field, polarization currents and an emerging thermal mass can violate the floor. The stresses below do not establish it from first principles. A direct bi-charged mediator must experience the assumed net force for this test to apply.

At the first hit, throughout the earlier evolution E,B≤F=√(2D), EB≤D. Write K=U/H₀. Integration of the electric equation gives ∫Jdt≤(N+K)F. Discard the last δ=10⁻⁴/(NU) of each segment, discarding the whole segment if shorter. Missing work ≤NUδD. On the retained times ∫EBdt≥L=.9998 D/U. Each retained production element contributes to ∫Jdt for at least δ, with response integral ≥δ/(1+νδ) by exp(x)≥1+x. Writing z=EB on retained times and zero elsewhere gives

    EB exp(−a/E) ≥ z exp(−aF/z).
    ∫Jdt ≥ β δ/(1+νδ) L exp(−aF/(H₀ L)).

The second line uses Jensen on [0,1/H₀] padded with zeros. The function z exp(−b/z) extends continuously by zero and has nonnegative derivative and second derivative b² exp(−b/z)/z³ for positive z. The same argument works with an unknown hit time. This avoids fitting a growth rate or selecting a steady state.

Thus log R − c mψ² > 0 forbids the hit, with R=βδL/[(1+νδ)(N+K)F], c=πF/(q H₀ L). At q=.3 the necessary lower masses in GeV are

| f/M | N=1, η=1, ν=6H₀ | N=1, η=.001, ν=1 TeV | N=10⁶, η=1, ν=6H₀ |
|---|---:|---:|---:|
| .01 | 41.17 | 20.09 | 25.51 |
| .02 | 59.88 | 30.62 | 37.84 |
| .04 | 86.97 | 46.21 | 55.91 |
| .10 | 142.11 | 78.69 | 93.17 |

Rounded thresholds, not exclusion limits from data. At .01 and q=.3 even a million segments and ν=1 TeV with η=.001 require mψ≥3.33 GeV. Of 180 cases per response model, 78, 69 and 41 violate the necessary condition for (η,ν)=(1,6H₀), (.001,10⁶H₀), (.001,1 TeV). The 1 TeV rate severely stresses the collisionless approximation. Small charges and large masses survive many tests. Taking q→0 removes the current bound and the mediator. A slow conversion over many Hubble times is a different test. None of the surviving grid entries establishes successful reheating.

## Can the hidden field avoid the conducting current?

In the heavy-spectator limit allow only massless kinetic mixing with a visible U(1). A canonical field rotation puts the visible current along unit v and the axial pump along unit u with |u·v|=ε. For kinetic matrix with unit diagonals and off-diagonal mixing κ the normalized overlap is |κ|. Canonical normalization also changes the axial coefficient, here absorbed into f. See [The Dark Photon](https://arxiv.org/abs/2005.01515) for the massless basis ambiguity. The pump selects a physical direction even without light hidden charges.

Consider one frozen growing eigenmode A exp(st), s>0 in a local flat patch, with a real Ohmic conductivity σ≥0. Let D₀=s²+p² and x=σs/D₀. Its equation is

    (D₀ I + σs vvᵀ) A = pμ u (u·A).
    1 = (pμ/D₀)[C² + ε²/(1+x)],       C=√(1−ε²).
    P_visible/P_axial = σs(v·A)²/[pμ(u·A)²]
                      = ε² x / [(1+x)(1+C²x)] ≤ (1−C)/(1+C).

The gap after clearing denominators is (1−C)(1−Cx)². Equality is attainable at x=1/C for 0<C<1, for instance choose p=μ C/2 and s=p, then set σ accordingly. At fixed ε<1 strong conduction leaves the direction perpendicular to v available for growth if p<μ C². Infinite conductivity can reduce visible heat. At ε=.001,.1,.5,.9 the respective upper fractions are 2.501×10⁻⁷, .002513, .07180 and .39287 rounded up. A second independent conducting direction removes the exact null, but also acts back on the pump. These bounds use a steady exponential mode. They do not apply to a vacuum with no conductor, finite pulses, later field conversion or a nonlinear plasma.

## Radiation test and open alternatives

If the residual energy streams freely as radiation after instantaneous handoff to the visible sector at g_s=g_ρ=106.75, the hidden-to-visible ratio r there gives ΔN_eff=(4/7)106.75(10.75/106.75)^(4/3) r=2.858 r using standard entropy dilution. An illustrative budget .2 needs a visible fraction above .93459. If the single-mode Ohmic transfer sets that partition, ε must exceed .99942. This conditional comparison assumes no late exchange, no relative dilution during transfer and no other visible source.

A genuine thermal contact rival could instead equilibrate both sectors and then decouple at high temperature. Count a massless vector alone, vector plus relativistic Dirac species, or the vector heated by subsequent complete Dirac annihilation into it. Respective ΔN_eff estimates are .05354, .14725 and .20630. A persistent light charged plasma can be interacting rather than freely streaming. [ACT DR6](https://arxiv.org/abs/2503.14454) gives N_eff=2.86±.13, or 2.89±.11 with external BBN, in the quoted free-streaming models. Relative to [3.0440](https://arxiv.org/abs/2012.02726), a .05354 contribution needs about 2.43× smaller .13 uncertainty for unit sensitivity to the shift. These comparisons are separate from a likelihood fit. A viable mediator needs scattering, chemical freeze-out, stable charged relic and laboratory constraints using specified visible quantum numbers. No portal model here supplies those ingredients.

**Verification.** Run `bash replay.sh` and `bash replay.sh --skip-lean` with the parent environment. Twelve [Lean results](Portal.lean) cover local energy, power, current, early work, response algebra, orthogonal directions and the heat maximum. Six Z3 exclusions and three witnesses check rational implications. Arb checks 540 mass-grid signs at 128 and 192 bits and the mixing and radiation comparisons. Integration, Jensen, the constitutive law and the physical applicability are outside these certificates. All elapsed times and lengths here come from the supplied metric, including H₀, the coherence interval and p. A fundamental metric with identical records is possible.
