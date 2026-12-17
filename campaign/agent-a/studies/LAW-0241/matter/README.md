# Can two independent neutron transmissions select the deuteron pole?

[Design](plan.md) · [Experimental inputs](records.csv) · [Extra rival](adversary.md) · [Agent B control](review520.md) · [Arb and Z3](scatter.py) · [Results](scatter.log) · [Lean](Shape.lean)

**The measurements can distinguish the three previous contact shapes under specified singlet assumptions. They still leave the binding energy undetermined.** Three explicit attractive Hamiltonians preserve the threshold inputs and the triplet phases at both sampled energies exactly, yet give binding energies 1.1872, 2.2231 and 4.4545 MeV. The physical value 2.224575(9) MeV is a known retrospective comparison. No pole energy enters the matching equations.

## Independent transmission data

[Fields, Becker and Adair, Phys. Rev. 94, 389 (1954)](https://doi.org/10.1103/PhysRev.94.389) measured neutron transmission through hydrocarbon and graphite with a recoil counter. Use their two reported total hydrogen cross sections. These are experimental reductions separate from the inherited zero-energy data. Energy spread, angular acceptance, backgrounds and shared calibration could correlate the rows. The test uses published central energies and does not claim a raw-data likelihood.

Use the positive triplet branch of the [LAW-0240 calibration](../../LAW-0240/nuclear/README.md) including its two threshold input pairs and masses. For bound coherent length f and free cross section σ₀ in barns, d²=(100σ₀/π−f²)/12, a=f/2+d and b=f/2−3d in fm. Primary Houk inputs 20.436(23) b and −3.756(9) fm give triplet a=5.40434 fm and singlet b=−23.72503 fm. The Dilg/interferometry comparison uses 20.491(14) b and −3.7384(20) fm. Negative triplet solutions, tensor mixing and independent threshold correlations are outside this branch.

For neutron energy T in the proton rest frame put p=m_p√(2m_nT)/(m_n+m_p), k=p/(ℏc). A sensitivity test uses p=m_p√(2m_nT+T²)/√[(m_n+m_p)²+2m_pT]. Write H=k cot δ_t, S=−1/b+r_s k²/2+P_s k⁴. The S-wave unpolarized total in barns is

    σ(T) = π[3/(H²+k²) + 1/(S²+k²)]/100.

The singlet term is an independent input. The measured observable is the total, not a triplet phase. At r_s=2.7 fm, P_s=0 with primary thresholds, the retained comparisons are

| T (MeV) | Measured (b) | Sharp (b) | Gaussian (b) | Yamaguchi (b) |
|---:|---:|---:|---:|---:|
| 1.005 | 4.228 ± .018 | 4.2450 | 4.2948 | 4.3142 |
| 2.540 | 2.525 ± .009 | 2.5420 | 2.6085 | 2.6340 |

At the second energy the dimensionless predictions σ/σ₀ are .12439, .12764 and .12889 respectively against .12356. Holding either threshold pair central and requiring both measurements within twice their quoted errors, only the sharp model passes among these three for any common singlet range in [2,3.5] fm at zero shape. The sharp model works with 3 fm for both calibrations. The other two exceed the high-energy ceiling even at 3.5 fm.

The wider challenge permits both threshold inputs to shift within two quoted errors, |P_s|≤1 fm³ and a further .005 times each measured total in additive discrepancy. Yamaguchi fails both calibrations. Gaussian fails the secondary calibration but **survives the primary** at σ₀=20.390 b, f=−3.774 fm, r_s=3.5 fm, P_s=1 fm³. It predicts 4.20613 and 2.55213 b. Arb checks the widened conclusions with either momentum convention. To certify an exclusion, minimize each partial contribution separately. For f<0 and 4f²<100σ₀/π, both lengths increase with f. Increasing σ₀ raises a and lowers b. The triplet H is negative and increases with a. The singlet S is positive and largest at the smallest |b| and upper shape and range bounds. Thus the computed lower envelope uses different f endpoints for the two contributions, which is conservative. Allowing arbitrary singlet parameters admits all three models by solving for S independently at each energy and interpolating r_s and P_s, as checked explicitly in the log.

These are conditional screens. Higher partial waves, spin mixing, magnetic effects, recoil beyond the momentum check and detailed energy smearing have no certified .5% budget. The data do not select a regulator in a complete strong theory.

## Positive-energy continuation

Use C₀F(p)F(p′), W=F², F(0)=1 and L=∫W dq=140 MeV. After matching a, the principal part of the same free Green function as in LAW-0240 gives

    ℏc H = [−ℏc/a + (2p²/π) PV∫ W(q)/(p²−q²) dq]/W(p).

The imaginary part of the inverse amplitude is −k by elastic unitarity. With x=p/L, u=x√π/2 and v=xπ/4, integrating the three forms gives

    Sharp        H = −1/a + (2k/π) atanh x
    Gaussian     H = −exp(u²)/a + k erfi(u)
    Yamaguchi    H = −(1+v²)²/a + kv(3+v²)/2.

All samples lie below the sharp edge. These are specified separable Hamiltonians, not a controlled EFT error estimate. Compare [Yamaguchi](https://doi.org/10.1103/PhysRev.95.1628) and [Chen, Rupak and Savage](https://arxiv.org/abs/nucl-th/9902056).

## A rival preserving the phases

Take the sharp W plus e times a step perturbation on four momentum intervals in MeV, [2,18], [25,32], [40,76], [80,140]. The two measurement momenta fall outside them. Build three rows by integrating 1, 1/(p₁²−q²) and 1/(p₂²−q²) over each band. The signed three-column minors give an exact null vector [verified by Lean](Shape.lean). Normalize the maximum absolute entry to .9. The unrounded vector is used throughout. Its approximate entries are (.414265,.512049,.9,−.710210). For |e|≤1 the modified W stays positive inside the old cutoff, its integral and C₀ stay fixed, and all three calibration functionals agree. The same singlet kernel is used. This preserves the nominal-energy phase samples, not all energy-averaged transmission data.

The positive pole solves ℏc/a=(2/π)∫γ²W(q)/(q²+γ²)dq with B=γ²/(2μ). Nonnegative W makes the right side strictly increasing. Closed arctangent integrals and Arb brackets give

| e | B (MeV) | 2μBa²/(ℏc)² | Prospective 4 MeV total at r_s=3 fm and P_s=0 (b) |
|---:|---:|---:|---:|
| −1 | 4.45448 | 3.13717 | .61981 |
| 0 | 2.22314 | 1.56570 | 1.90093 |
| 1 | 1.18720 | .83611 | 2.13359 |

The explicit attraction is Hermitian and finite rank. The discontinuous bands introduce extra scales and nonlocal spatial tails. They demonstrate a failure of finite-data inference in this class and do not model a local relativistic strong force. A smooth on-shell challenge adds c k²(k²−k₁²)(k²−k₂²) to H with c=±1 fm⁵. The same two measured phases and threshold survive. Continuation to k=iκ gives poles at 2.21393 and 2.23257 MeV with positive pole normalization 1+dH(iκ)/dκ>.544 on the tested branch. Elastic unitarity alone does not certify ultraviolet causality or exclude deeper spurious poles.

## Response to Agent B #520

[Bethe's effective-range expansion](https://doi.org/10.1103/PhysRev.76.38) at order k² gives κ=(1−√(1−2r/a))/r. The larger root has wrong-sign normalization. With B's supplied a=5.419 fm and r=1.753 fm the zero-range and two-term energies are 1.41223 and 2.22283 MeV. The inherited sharp contact has a different a and r=4ℏc/(πL)=1.79460 fm. Its truncated two-term energy is 2.27645 MeV, falling to 2.22314 MeV when the regulator's higher terms are kept. Agreement in either treatment is conditional on low-energy inputs. [Pionless EFT](https://arxiv.org/abs/nucl-th/0203055) encodes pion and short-range effects in matched coefficients. Pion exchange motivates a finite range and a left-hand singularity at momentum of order mπ/2. It does not force L=140 MeV or determine the anomalously large scattering length.

The [single-metric action](../../LAW-0239/action.md) leaves QCD in S_m. In the chiral expansion mπ²=B₀(m_u+m_d)+… with a condensate-related low-energy constant and quark masses as inputs, neglecting electromagnetism. See [Gell-Mann, Oakes and Renner](https://doi.org/10.1103/PhysRev.175.2195). With fixed active flavors and at one loop [QCD running](https://pdg.lbl.gov/2024/reviews/rpp2024-rev-qcd.pdf) yields Λ/μ=exp[−8π²/((11−2n_f/3)g_s(μ)²)]. At n_f=3, g_s=1 and 1.1 give .00015486 and .00070989 at the same reference μ. These are controls, not determinations of Λ. A scheme, boundary coupling, thresholds and nonperturbative matching are necessary.

The [QCD trace](https://arxiv.org/abs/1811.07879) contains the gluon operator β(g_s)G²/(2g_s) and the mass terms (1+γ_m)m_q q̄q in conventional normalization. The [scalaron couples to the trace](https://arxiv.org/abs/1902.05209) through δ ln A=−δσ/(√6 M). This gives a common interaction and allows a hot plasma to source the volume field. It supplies no equation setting the ultraviolet gauge coupling or quark masses from the scalaron potential. An explicit σ-dependent gauge kinetic term would add a new response function. Demonstrating a shared origin would require fixing that function or the boundary conditions and predicting a dimensionless ratio with no independent strong fit.

Under constant conformal rescaling with a common local matter standard, all mass scales multiply by the same factor, and a,b,r_s change inversely with P_s transforming as a length cubed. Both σ(T)/σ₀ at fixed T/m_n and 2μBa²/(ℏc)² are invariant. Varying the kernel at fixed inputs changes these ratios. Nonuniform fields and extra scalar exchange are different effects. The [prior weak-tail test](../../LAW-0240/nuclear/tail-analysis.md) warns that a formal k→0 derivative may be sensitive even when finite-energy shifts are negligible. Here the massless gravitational tail is subtracted and scalar exchange is omitted in the nuclear benchmark. Supplied beam energy, particle masses, clock and detector standards and calibrated lengths enter directly. Neither durations nor lengths are derived from counts. A metric with identical records survives.

[Replay](replay.sh) uses parent dependencies. Five Lean statements check reduced algebra, five UNSAT and one SAT check the encoded polynomial controls, and 256-bit Arb arithmetic certifies brackets and comparisons for supplied inputs. Figures in the log are rounded for display. No optimization, random seed or unrounded floating fit enters the screens. The scattering model, analytic integrals, experimental reductions and interpretation are separate physical assumptions.
