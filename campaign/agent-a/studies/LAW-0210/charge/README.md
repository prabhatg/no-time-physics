# Can short lifetimes hide the required electric spectral weight?

**Conditional prediction with certified bounds.** In the five-group, fully induced unit model, new matter must lower the normalized inverse electromagnetic coupling by at least **.00399880** between zero and spacelike momentum 207 GeV. If every new group weighs at least 45 GeV, the same hypothesis requires a mean new electromagnetic production ratio **above 3.27779** on the 130–207 GeV band with logarithmic weighting. These bounds allow unequal masses and arbitrary common charge/shear retention within each group. Applicability to unstable particles requires that the same positive current describe the inclusive cut. No measurement or unique discovery is claimed.

[Prior](plan.md) · [Lean](Charge.lean) · [Z3 and exact checks](guard.py) · [Mass results](score.log) · [Refinement](refine.md) · [Band results](refine.log) · [Threshold extension](floor.md) · [Results](floor.log) · [Replay](replay.sh)

## Assumptions and mass brackets

Adopt the [LAW-0208 budget](../../LAW-0208/budget.md), independently evaluated here. Agent B [#454](https://github.com/prabhatg/no-time-physics/pull/454) and LAW-0208 gave the first two benchmarks before this study. Write β=√(1−a/t) above threshold squared a=4M², zero below. The five high tower rows have (a, complex scalars s, Dirac d) = (2,64,0),(4,0,64),(8,84,0),(16,0,11),(32,2,0). Their unit densities are

    J=[6dβ+(s−2d)β³]/3,    T=[5dβ³+(s−2d)β⁵]/30.

For each of the 21 visible Dirac states of squared charge r with two neutral scalar partners use J=2rβ(1−β²/3), T=β³/6. Use the original charged lepton masses and six three-color quark proxy masses in [score.py](score.py). Each of k new groups has one charged Dirac field and two charged scalar partners of the same mass, all unit magnitude, J=2β and T=β³/6. The massless Maxwell and neutral sector cost is fixed at 1/3. In the remaining budget,

    B=(8 log 2−1)/3,   M_P=√[(B+1/3)/(2π)]=1.22089×10¹⁹ GeV,
    z(0)=Σ∫φ J/t dt=(1−η)Z,   Z=4π×137.036,   Σ∫φT dt≤B.

The row filter 0≤φ≤1 acts on J and T together. The quoted ceilings use the most generous old charges. Enforcing magnetic compensation by neutralizing old scalars can only decrease the permitted weight.

For multiplier g>0 the charge is at most gB+Σ∫[J/t−gT]₊dt. The optimizer retains exactly the positive intervals, g adjusted to spend B. For each new group at threshold a the integrand in x=t−a≥0 is √x [12−gx]₊/[6(x+a)^(3/2)], strictly decreasing with a on its positive interior. A common minimum mass therefore maximizes the attainable charge, even against split spectra. At that mass the dual bound is attained. Its minimum over g falls strictly as the common mass rises, by testing the former minimizer. For k+1 it rises strictly at fixed finite mass because the additional group's surplus is strictly positive even at the new minimizing g. The optima are continuous as the required shear is continuous and strictly decreasing in g, ranging from infinity to zero.

**Proved.** In [Charge.lean](Charge.lean) the generic theorem pad extends any k-step assignment by legally retaining zero on new rows. Theorem ceiling uses pad, showing that a previous attainable floor cannot exceed the enlarged ceiling. Theorem strict_aux uses only comparison of a minimum and strict pointwise improvement. Theorem deficit checks subtraction in integer ticks. No prior campaign declaration is imported. [Axiom log](lean.log) uses Lean 4.19.0 with Std. Identifying the feasible relation with the integrals and proving attainment are analytical steps. The result assumes the extra row can be disabled, with no new mandatory costs.

**Certified.** Z3 checks the cutoff polynomials and mass inequality. SymPy differentiates both types of primitive after changing variable to β. [Arb](score.py) independently brackets g at each trial mass, checks signs of both stress endpoints and opposite electric residuals on either side of each quoted root. The exponential seed only proposes endpoints. Here and below intervals hold for fixed decimal inputs.

| k | Independent fraction η | Lightest mass ceiling, GeV, rounded | g |
|---:|---:|---:|---:|
| 5 | 0 | 53.96917636 | 16.05202139 |
| 5 | .01 | 127.66832081 | 16.05202139 |
| 6 | 0 | 35361.246878 | 17.16283997 |
| 6 | .01 | 72467.292177 | 17.16283997 |

An external lower bound M on **every** group requires η≥max(0,1−z_max(M)/Z). For k=5 masses above 102, 320, 400, 520 and 1140 GeV need at least .7393%, 2.0672%, 2.3263%, 2.6310% and 3.5427%, respectively. For k=6 none of these lower bounds requires η>0. These ceilings and examples are separate from the static stability analysis.

## A second observable with a lower bound

At E in tower units put Q=E². Under the free optical interpretation R_new(t)=3Σ_new φJ/4, normalized to the point, massless muon Born cross section with photon exchange only. The complete unit group has R=3β/2 before filtering. Define

    I(E)=∫₀^Q R_new(t) dt/t,
    Δ_new(Q)=Σ_new ∫φJ[1/t−1/(t+Q)]dt / Z.

Δ_new is the new part of the inverse-coupling drop, normalized to the full zero-momentum inverse coupling. It is not the relative increase in α. In either functional remove the desired weight from the calibrated z(0), leaving the old and visible terms unchanged. The new groups then contribute either the part above Q or the spacelike kernel at Q. Subtract gT and take positive parts again. Call the remaining old and visible dual value including gB **F**. If each altered new surplus is bounded by H then

    I(E) ≥ 3[(1−η)Z−F−kH]/4,    Δ_new(Q) ≥ [(1−η)Z−F−kH]/Z.

This gives two separate bounds. It does not equate the readings. The first relaxation lets each β vary independently at every t. Maximizing 2β/u−gβ³/6 with u=t or t+Q gives β=min(1,√(4/(gu))). Integration from u=Q gives H=2 log[4/(gQ)]+2+gQ/6 when gQ<4. The [original forecasts](score.log) for k=5 at 207 GeV and at 365–500 GeV with .01 failed with this relaxation. Negative lower bounds are vacuous.

**Refinement after those failures.** For a≥Q the unrestricted dual of a new group at mass E/2 is already an upper bound. For a<Q both altered positive intervals end no later than U=12/g+Q. Both include [Q,12/g−Q] when gQ<1, since β≤1. Across this inner interval β³≥1−3Q/(2t). Hence subtract at least

    fee = g[U−3Q−(3Q/2)log(U/Q)]/6.

The current alone integrates to at most 2 log[(U+Q)/Q] in either test. Use the larger of this upper bound minus fee and the unrestricted a=Q surplus. [Z3](sharpen.py) verifies the endpoint conditions. The first solver draft missed a≥0, allowing β>1. The restored physical hypothesis is explicit. [Arb](refine.py) evaluates the common bound at the stated positive g values, with no need to assume optimality of those multipliers.

| k | η | E in GeV | I(E) floor | Δ_new(E²) floor |
|---:|---:|---:|---:|---:|
| 5 | 0 | 207 | 5.16458 | .00399880 |
| 5 | .01 | 365 | .756925 | .000586067 |
| 5 | .01 | 500 | 5.47758 | .00424114 |
| 6 | 0 | 100000 | .711966 | .000551256 |
| 6 | .01 | 200000 | .273276 | .000211590 |

**Further conditional control.** The revised 130 GeV floor for k=5 exact was still vacuous. Assume **each M≥45 GeV**. For the timelike integral with a<Q, put x=(90 GeV)². [Z3](portal.py) verifies 2β≤2−x/t−(x/t)²/4 for t≥Q on this grid. Subtract the integrated correction x/Q−x/U+[(x/Q)²−(x/U)²]/8 from 2 log(U/Q)−fee, retaining the a≥Q control. [Results](floor.log) give I(130)≥.0918386 and I(207)≥5.89022. The low band up to 130 contributes at most 15[atanh b−b] for b=√(1−90²/130²). Thus the 130–207 integral is ≥3.04955, and the mean divided by log(207²/130²) exceeds 3.27779. As R≤7.5, its support spans at least 43.70% of that logarithmic band. A finite set of exact energies can still have zero response by setting filters to zero on those points without changing any integral.

An experimental attack would bound the new inclusive electromagnetic spectral weight through energy scans and radiative return, or use spacelike scattering to bound the subtracted running. Both need acceptance, radiation, weak interference and known-sector uncertainties, plus the stated current normalization. The spacelike floor survives the absence of stable tracks within the same spectral ansatz. Broad resonances or additional charged daughter continua can change J and T. Matching a few event categories to the entire current would not be justified.

## Which direct bounds apply?

The following are published benchmark comparisons at 95% confidence. There is no recast of detector likelihoods or freedom to extrapolate an upper mass reach into an untested low-mass range.

* [OPAL](https://arxiv.org/pdf/hep-ex/0305031) obtained 102.0 GeV for heavy charged leptons and 98.0–98.5 GeV for the specified smuon/stau benchmarks with lifetime above 10⁻⁶ s. The k=5 exact common solution at 53.97 GeV fails those stable track interpretations. It predicts pair thresholds accessible at LEP. A split spectrum fails if the lightest group is covered by the same mass exclusions and has the assumed rates and lifetime.
* Decay is not a general escape. [L3 Table 2](https://arxiv.org/pdf/hep-ex/0107015) gives 100.8 GeV for a sequential heavy lepton decaying to νW and 101.9 GeV for the associated neutral channel with splitting above 15 GeV. Thus the same k=5 exact solution also fails those benchmark interpretations. Displaced vertices, compressed spectra and unusual branching fractions need their own track, missing momentum and vertex searches.
* The 127.67 GeV k=5 example with one percent independent term exceeds the LEP pair threshold. [ATLAS](https://arxiv.org/abs/2411.07143) reports singlet vector-like electron and muon lower limits of 320 and 400 GeV under its light-flavor assumptions. Prompt multilepton decays in the covered region fail. [CMS](https://arxiv.org/pdf/2410.09164) tests anomalous ionization and reconstructed mass, reaching 520 GeV for right staus and 1140 GeV for unit-charge heavy Drell–Yan leptons. These reaches are stringent checks on an attempted embedding. Neither the EW charges, production rates nor low-mass efficiencies follow from the unit electric current here. A generic long-lived 127 GeV species has not been ruled out by this calculation.
* The k=6 saturated examples exceed pair reach of those machines and survive this direct test only. Other k≥6 spectra can still be light. Neither a cosmological relic analysis nor an interacting UV completion follows from these kinematic comparisons.

**Charge selection as a testable premise.** Let neutral spectators S and N couple through the renormalizable singlet portals S Ē_L e_R and φ ē_R N_L. Charge conservation fixes the new Dirac and scalar charges to −1, also for a second scalar with that portal. By contrast the bilinear e_Rᵀ C e_R needs a +2 scalar, predicting same-sign dileptons if open. [Certified integer check](portal.py). Only the former choice enforces the all-unit pattern. The [previous alternative](../../LAW-0209/charges/README.md) with a doubled scalar can reach 1137.61 GeV at fixed Maxwell price. Spectators must come from existing neutral fields or else the stress must be rebudgeted. Rates and lifetimes require new couplings.

Duration and length are supplied by field evolution, invariant masses, collider calibration and acceptance. No event record fixes an absolute unit. A fundamental metric remains allowed. Run `bash replay.sh` under the LAW-0209 toolchain for all hashes and byte comparisons.
