# Can nonadiabatic triplet production reheat the visible sector first?

[Protocol](plan.md) · [Later tests](mix.md) · [Fall](fall.py) · [Trajectory](fall.log) · [Mode solver](carrier.cpp) · [Raw spectra](carrier.log) · [Integration](analyze.py) · [Scores](analyze.log) · [Bounds](bound.py) · [Intervals](bound.log) · [Lean](Burst.lean)

**No large first transfer in this collisionless limit.** At the first outer turn, the 6 TeV duplicate gives about 25 times the projected excitation energy of the 1.51 PeV visible triplet in the sampled band. Their combined fraction is below 10⁻¹¹. The resulting visible fraction of this component is .0385. This number cannot set the eventual radiation ratio. The conditional bound below covers even the unresolved momenta up to f.

## The real crossing occurs far too early for a fast linear approximation

Use the [LAW-0259 anomalous trajectory](../../LAW-0259/one/README.md), G=1552498.707 GeV, f=1.51152×10⁹ GeV. For x=X/f on the real axis write m=f x(L+y x²) with L=yη=9.90673×10⁻¹³. Vary y and compensate η. This preserves the slope only at fixed condensate and phase. A threshold that changes the condensate demands separate matching. No choice here explains the small L.

The only signed crossing is at the pivot. The fitted velocity there is 1.149×10⁻⁹ GeV². A linear crossing would suggest momentum √(L|Ẋ|)=3.37×10⁻¹¹ GeV, just 5.9×10⁻⁵ H. Neglecting cosmic expansion over its inverse is inconsistent. The accelerating descent is 33 e-folds later. Although Ẋ≈√2 G² at x=1, m is already large. Combining this speed with m=0 manufactures a crossing.

For the fast leg write τ=t G²/f, W=G²/f, A=2^(1/4). The unit-energy separatrix in (1−x⁴)² gives

    dx/dτ = 2 x² √(1−x⁴/2),   x=A sech w,   dw/dt=2 W x √(1+x²/A²),  w<0.

The expanding calculation follows the fitted roll in ln(1+X/a) through x=1. The speed discrepancy at x=.0001 is 1.8×10⁻⁶ relative and at unity below 4×10⁻¹⁰. A second integration tracks the small energy loss D initially by dD/dx=3(H₀/W)√(1−D) dx/dτ with D≈2(H₀/W)x³ at .0001. It follows the expanding quartic mechanics from .02, where the other forces are negligible. It finds a first outer turn shifted by about −5.42×10⁻¹¹ fractionally, then an inner turn near .005426. Hubble damping prevents a return to zero. These checks support the background approximation. They do not bound all accumulated mode phase errors.

## Free Dirac evolution and what a particle count means

Following the [fermionic preheating framework](https://arxiv.org/abs/hep-ph/0003018), use one helicity block with Hamiltonian mσ₃+pσ₁ at physical momentum p. Start in the negative instantaneous eigenvector, a vacuum assumption. Expansion during this fast leg is dropped. Propagate the two complex components with a fourth-order commutator-free product of two unitary exponentials in w. At each readout project onto the positive eigenvector. The factor 12 counts spin, color and particles plus antiparticles. Number is (6/π²)∫p³ n_p d ln p. Energy uses an extra √(m²+p²). These are instantaneous projections. At nonzero mass derivative even vacuum polarization can contribute. Irreversible heating requires an interaction model.

| m(f) | Peak p at turn in GeV | n at turn in GeV³ | ρ/G⁴ at x=1 | ρ/G⁴ at turn | Stable rest energy / target |
|---|---:|---:|---:|---:|---:|
| 1.512 PeV | 427 | 7.86×10⁵ | 3.77×10⁻¹³ | 3.44×10⁻¹³ | 224 |
| 151.2 TeV | 1380 | 2.52×10⁷ | 9.06×10⁻¹¹ | 1.10×10⁻¹² | 716 |
| 15.12 TeV | 4169 | 1.00×10⁹ | 9.33×10⁻¹¹ | 5.44×10⁻¹² | 2856 |
| 6 TeV | 7244 | 3.52×10⁹ | 2.81×10⁻¹¹ | 8.59×10⁻¹² | 3978 |
| 3 TeV | 5888 | 4.02×10⁹ | 8.54×10⁻¹² | 6.20×10⁻¹² | 2271 |
| 1.512 TeV | 4786 | 2.04×10⁹ | 2.33×10⁻¹² | 2.27×10⁻¹² | 581 |

The simple monotone enhancement forecast fails at the light end. Compare 101 and 201 log samples on [.1,10⁵] GeV. Reduce both w and phase caps by factors 2 and 3, and start at .0001 instead of .0002 in the finest run. Integrated changes within this band are under .6%. The peak is a grid estimate. Columns in carrier.log are y, refinement, p, occupations at f and outer turn, coherent return and norm error. A counterfactual time-reversed mass profile has reverse propagator Uᵀ since each short step is symmetric. For evolved spinor (a,b) its return probability to the opposite band is 4 Im(a b*)². The incoherent estimate is 2 n_p(1−n_p). At 6 TeV their integrated numbers differ by nearly eightfold. Neither assumes the real return was resolved near zero.

## An upper bound independent of the momentum mesh

In the instantaneous basis let E=√(p²+m²), g=p ṁ/(2E²). The transition amplitude is an integral of g exp(2i∫E dt) α with |α|≤1 and |α̇|≤g. Integrate by parts once. With R=g/E, the amplitude is bounded by half the endpoint sum of R, its total variation and ∫Rg. Along the ascent,

    R = U V /(2p²),   U=2G²(L x²+3 y x⁴),
    V=√(1−x⁴/2) (p/E)³.

Here U increases up to B=2G²(√2 L+6y) and V decreases in [0,1]. For each increment of UV, its positive part is at most the increment of U. Telescoping gives variation plus endpoints ≤2B for UV. Also ∫g≤π/4 by the arctangent primitive. Consequently n_p≤min(1,[(1+π/8)B/(2p²)]²). The Pauli contribution below P=10⁵ GeV is at most 2(P+m_max)P³/π². Above P, use E≤p+m_max and integrate to the assumed effective cutoff f. The extra bound is

    (6/π²)[(1+π/8)B/2]² [ln(f/P)+m_max/P].

For all tested y, Arb gives a combined bound below .00158 G⁴ per sector at any ascent readout. This controls integrated energy feedback in the prescribed free model. It cannot certify local force feedback, the finite part of a vacuum loop, a collisional enhancement, cumulative oscillations or fragmentation. A lower effective cutoff weakens the need for the ultraviolet extension. The continuum integration is analytical. Lean checks the increment inequality and related algebra. The numerical spectra are not interval trajectories.

## Getting rid of the colored remnants

The last column freezes the projected number and assigns final mass, no annihilation or decay. Compare m n/s to .4374643 eV using s=4G⁴/(3T) for immediate conversion with 106.75 degrees of freedom. This stress would exceed the cold budget even before isotope constraints. It cannot be used as a predicted freeze-out yield. [Long-lived KSVZ relics](https://arxiv.org/abs/2310.16087) can alter the expansion history.

In each SM-like sector choose an SU(2) singlet of charge −1/3, neutral Q_R under PQ and Q_L with the charge of Φ. Add real κ q̄₃L H Q_R with κ=10⁻⁸ and assign baryon number 1/3. The triangular bottom and Q matrix has diagonal (m_b,m) and upper off-diagonal δ=κ·246 GeV/√2. Its determinant phase is unchanged. As m→0 the light mass picks up the ratio m_b/√(m_b²+δ²), reducing the linear slope by 8.58×10⁻¹⁴ for m_b=4.2 GeV. This check assumes broken electroweak symmetry during inflation and excludes threshold renormalization. At large m the left mixing δ/m is 1.15×10⁻¹² at 1.512 PeV and 2.90×10⁻¹⁰ at 6 TeV.

Two nearly massless Higgs-doublet final channels each have spin-averaged squared amplitude κ²m²/2, giving total Γ≈κ²m/(16π). The equivalent heavy limit after symmetry breaking includes longitudinal vectors. Vacuum lifetimes are 2.19×10⁻¹³ s and 5.51×10⁻¹¹ s respectively. They greatly exceed the fast leg. If production ceases with ρ_Q/s≤G and there is at least .1 s before the one-second screen with mass settled, γ≤10⁵, rate ≥.1 of vacuum in the rest frame and conserved comoving entropy, the surviving energy relative to the cold target is below 10⁻³⁰⁰ even including 3 TeV. This includes heavy hadrons only if their inclusive decay meets that rate condition. Late regeneration, thermal blocking, entropy changes and a pure glue copy lacking the decay products invalidate this bound. The real mixing creates no baryon asymmetry by itself.

The duration and momentum calibrations are supplied. Dimensionless branching records allow a metric twin. No empirical likelihood. Nine Lean declarations, six Z3 exclusions and three witnesses. Replay with bash replay.sh or add --skip-lean.
