# Which assumption sets the mass ceiling?

**Certified conditional counterexample.** Five extra groups can reproduce the soft charge while all the extra masses exceed 89 million GeV. The 53.97 GeV ceiling in LAW-0208 remains valid for unit charges. Giving one group twice the charge changes the dispersive weight per unit stress. The strongest variant below passes a spacelike running test and puts all extra pairs beyond 207 GeV. Its charging rule remains an input. No particle mass has been measured or uniquely predicted.

Run `bash replay.sh` with Lean 4.19.0 and the pinned parent Python dependencies. It checks the [pre-score plan](plan.md), [post-score validation](extension.md) and [matched control](fix.md) hashes, then compares Lean, exact algebra, Z3 and Arb transcripts byte for byte. [All intervals](output.log) use the displayed decimal inputs and exclude parameter uncertainty. The bracket arguments below are analytical, with the indicated algebra and signs machine checked.

## Same fields, different charges

Use tower units, ℏ=c=1. The five old masses squared are (1/2,1,2,4,8), with complex scalar counts (64,0,84,0,2), Dirac counts (0,64,0,11,0), and curvature couplings (23/96,131/504,1/6) on occupied scalar rows. For counts s,d set c=s−2d, w=(1−6ξ)s+d. At x=m² the sums of c,cx,cx²,cx² log x,w,wx vanish, and Σwx log x=8 log 2. Hence retain B=8 log 2/3 and unreduced MP=√(B/2π), assigned 1.22089×10¹⁹ GeV. The Maxwell sector includes two neutral minimal real scalars and one neutral massless Dirac to offset the photon's (c,w)=(1,−2). Together they cost T=1/3 at each active squared mass t.

Use [CODATA inputs](https://physics.nist.gov/cuu/pdf/all.pdf) m_e=.00051099895069 GeV and lepton mass ratios 1,206.7682830,3477.23. Add six triplets at .35,.35,.35,1.5,4.8,173 GeV with charge magnitudes (2,1,1,2,1,2)/3. These are continuum proxies. Each of the 21 Dirac fields has two neutral complex scalar partners of the same mass and ξ=1/4. Add five colorless groups at common M with the same field content and charged partners. Every group has c=w=0.

Let D,S sum the squared extra Dirac and complex scalar charges. The old magnetic UV coefficient is 450/6. Start with unit old charges, then neutralize 32+4D+S of the 84 scalars at x=2. The visible fields cost 32/6, leaving the **unfiltered** logarithm 75 unchanged. Sharp filtering itself removes the UV logarithm. [Lean](Bills.lean) proves the group and compensation arithmetic. [Exact checks](guard.py) certify the old sums, positive current and primitives. If all partners carry their group's positive integral charge, 6Σq²≤52 allows only five units or four units plus one double. This classification assumes compensation within that row. Interactions need not preserve these free cancellations.

## Certified calibrations

Set β=√(1−4m²/t) above each threshold, zero below. A group contributes T=β³/6 and J=2dᵩβ+(sᵩ−2dᵩ)β³/3, where dᵩ,sᵩ are its Dirac and scalar charge squares summed separately. Integrate each spectrum to U, including Maxwell in the primary run. The second run fixes Maxwell alone at t=1 as in LAW-0208. The old massive tower starts at t=2 and is inactive in both. Impose

    ∫T dt=B,    z(Q)=∫J dt/(t+Q),    z(0)=(1−η)Z,    Z=4π·137.036.

For each M between .001 and 10¹² GeV the stress integral increases in U and decreases in M. Its endpoint roots enclose all U. At fixed U the current falls with M. Solving the charge condition at both enclosing cuts brackets all possible solutions. Outside those two mass bounds within the search interval the joint residual has opposite signs, so continuity guarantees existence. [Arb](score.py) verifies strict endpoint signs and evaluates the spacelike charge at monotone rectangle corners.

| New assignments | D,S | Neutralized | M, one cut, η=0 | M, one cut, η=.01 | M, fixed Maxwell, η=0 | M, fixed Maxwell, η=.01 |
|---|---|---:|---:|---:|---:|---:|
| Units | 5,10 | 62 | 36.5652 | 86.4979 | 32.1427 | 76.0361 |
| Double one scalar | 5,13 | 65 | 1286.33 | 2813.82 | 1137.61 | 2488.50 |
| Double one group | 8,16 | 80 | 99033215 | 169625729 | 89254669 | 152876874 |

Masses in GeV. The common cuts are .3960841031771 and .3496290341907 respectively. Because the current integrates approximately as log(U/M²), small increments in squared charge can support exponentially heavier thresholds.

The inverse photon propagator Q[η+z(Q)/Z] is positive for Q>0 and has positive imaginary part in the upper half-plane by the kernel Q/(t+Q). Its reciprocal has positive spectral measure. At η=0 a contact Z/∫J dt survives at infinite momentum. A stable microscopic Hamiltonian does not follow. Even for the primary doubled group α(MP²)/α reaches 75.716 at η=0 or 43.09 at η=.01. This tests a quadratic spectral ansatz, without control of strong running or a joint action regulating vacuum and both cuts.

## Gravity and counting

For Q=k² define X(Q)=∫tT dt/(t+Q)/B. Solve (X(Q)−X(4Q))/(X(Q)+X(4Q))=.01 and X(4Q)−4X(Q)+3=.05. The latter kernel increases pointwise. For the former the denominator decreases. The numerator derivative weights T by 4t/(t+4Q)²−t/(t+Q)². This changes from negative to positive at 2Q. On [0,U], replacing monotone T by T(2Q) gives a lower bound. The remaining tail is positive. The unweighted integral equals 4 log(1+r/4)−log(1+r)−4r/(r+4)+r/(r+1), positive at r=16 and increasing thereafter, where r=U/Q>16 through k/MP=.19.

For ν=∫tT dt bound each massive β³ between 1−6m²/t and 1. The inherited causal prescription .0652038379215 ν^(1/4)/MP is an additional conjecture.

| Maxwell cut | Relative k/MP | Paired k/MP | ν | Causal k/MP |
|---|---:|---:|---:|---:|
| U | .043078945 | .111270444 | .36605944 | .093509105 |
| 1 | .043363395 | .111357934 | .43152100 | .097435335 |

All variants agree to these digits. Both 1% common-scale tests fail. A metric defines momenta, durations, lengths and density here. No record reconstruction excludes a fundamental metric.

## External checks

- [OPAL spacelike running](https://arxiv.org/abs/hep-ex/0505072) gives (440±58±43±30)×10⁻⁵ between 1.81 and 6.07 GeV². The doubled group gives [z(1.81)−z(6.07)]/Z=.00386199040441, −.688 quadrature errors. All pass the two-error diagnostic. The visible proxy dominates this observable. [CLEO Table VII](https://arxiv.org/abs/0706.2813) gives seven continuum R references. The sum of 3q²β(3−β²)/2 over open flavors has maximum absolute fractional miss 7.845%, within the loose 10% gate. Neither check constitutes a precision fit.
- The one-insertion magnetic kernel is bounded above by mℓ²/(3t) after integrating the Feynman parameter. Extending the positive cut to infinity gives Δaℓ≤α mℓ²(4D/15+S/30)/(3πZM²). All new sectors give less than 1.90×10⁻¹⁶ for e and 8.10×10⁻¹² for μ, passing 10⁻¹¹ and 2×10⁻⁹.
- At E=207 GeV the Born factors per charge square are β(3−β²)/2 and β³/4 times 4πα²/(3E²) in units of 389379365 pb GeV². Both modified spectra give zero. Primary unit controls give 14.2221 and 8.3483 pb. Stable unit production faces [OPAL limits](https://arxiv.org/abs/hep-ex/0305031) of order .005–.028 pb. For independent decays put p=exp[−10 m/(βγ cτ)] with flight distance ten metres. At cτ=1 m the primary η=0 unit control has probability 2p−p²=.04529 for at least one track and p²=.000525 for both. The log also keeps .1 and 10 m controls. No decay channel, detector acceptance, weak interference or combined likelihood is modeled. Kinematic closure at LEP says nothing about cosmological relics or higher energies.
