# Does earlier mirror neutrino departure spoil the radiation prediction?

**The old conversion survives the 0.001 challenge at fixed high-temperature entropy.** With mirror to visible energy ratio w=.004 and axion to visible ratio u=.0094, the LAW-0260 shortcut gives .056653. The sudden test gives .056880 extra. A continuous model gives .056872 extra and a visible neutrino shift of −.000118. The more dangerous ambiguity is which thermal degrees of freedom were present when the energy shares became fixed.

[Protocol](plan.md) · [Numerical transfer](late.py) · [Outputs](late.log) · [Finite transfer](gradual.py) · [Continuous checks](gradual.log) · [Proofs](Heat.lean) · [Certificates](bounds.log)

## An independent late calculation

Assume that injection into two full SM plasmas has ended, that the axion free streams and that all three populations of neutrinos per copy remain relativistic at the comparison epoch. Ignore chemical potentials and stable cold energy in the background. Use spatially flat 3+1 FLRW with metric signature (−,+,+,+), H² = ρ/(3M²), ħ = c = k_B = 1. Weak rates and rest masses fix the physical scale. Only dimensionless radiation ratios are offered to an observer. A metric twin is allowed. This is an independent conditional calculation with the inherited g-star fit and LAW-0260 energy conventions.

Normalize the visible comoving entropy initially to one in units of 2π²/45 by taking q = T g_s^(1/3) before neutrino decoupling and continuing q proportional to 1/a. Put x³ = S′/S, A = ρ_a/(π²q⁴/30). At common high g=106.75 these give x=w^(1/4) and A=u/g^(1/3). For given physical T instead, first solve g_ρ(T′) T′⁴ = w g_ρ(T) T⁴, then use x³ = g_s(T′) T′³ / (g_s(T) T³) and A = u g_ρ(T)/g_s(T)^(4/3). These alternative endpoints represent distinct physical inputs.

For each copy use the [Saikawa and Shirai fit, Appendix C](https://arxiv.org/pdf/1803.01038) for g_s above 140 MeV, joined over 120–140 MeV to an ideal equilibrium gas of photons, leptons, pions and a truncated list of heavier hadrons. [Coefficients](gstar.csv) are inherited from LAW-0260. Integrate dP/dT = s to get ρ=Ts−P. Stress the same g_s−10.75 in both sectors by ±8% with a Gaussian in log temperature centered at 170 MeV, width .35. This is a correlated deformation with no probabilistic weight. The 155 MeV crossing is a diagnostic. Common entropy conservation does not enforce simultaneous transitions.

### Two weak clocks

Use H in units such that a single constant g=10.75 plasma gives H=T² in MeV units. Set the effective collision rate to T⁵/(2.3 MeV)³ and solve for the two rate crossings including the total density. After each decoupling separately carry the neutrino fraction b=5.25/g_s(T_D) of the corresponding entropy in free neutrinos. An equilibrium neutron proxy uses the rate (T_γ⁵+T_ν⁵)/(2 × (0.8 MeV)³) and X_n = 1/(1+exp(1.2933 MeV/T_γ)) there. This proxy omits neutron decay, weak spectral corrections, chemical potentials, nuclear reactions and any baryon source. It cannot give the final helium abundance. For the physical context see [Berezhiani, Comelli and Villante](https://arxiv.org/abs/hep-ph/0008105).

| w at u=.0094 | Visible MeV at mirror 155 | Mirror MeV at visible 155 | Mirror neutrino departure MeV | Mirror weak freeze MeV | X_n | Extra radiation |
|---|---:|---:|---:|---:|---:|---:|
| .000001 | 3424 | 6.76 | 21.42 | 7.79 | .459 | .027064 |
| .0032 | 500 | 45.77 | 5.98 | 2.09 | .350 | .050915 |
| .004 | 475 | 48.17 | 5.77 | 2.01 | .345 | .056880 |
| .02 | 331 | 69.88 | 4.43 | 1.54 | .302 | .176165 |

The two weak scales are independently supplied. At w=.004, changing the common neutrino scale to 1.5 and 3.5 MeV with the paired plasma stresses moves mirror departure to 3.77 and 8.74 MeV. The extra radiation changes by under .000003. The small effect follows from both departures being well below the muon mass and above electron annihilation. The neutron contrast can remain large even when total radiation hardly changes.

## The analytic transfer

Write ν=5.25, B=(8/7)(11/4)^(4/3). Replace the visible asymptotic temperature ratio by the thermal equivalent y=(4/11)^(1/3)(N/3)^(1/4) with N=3.044 from [Akita and Yamaguchi](https://arxiv.org/abs/2005.07047). This substitutes a late effective calibration in the sudden model and holds total entropy fixed. It neglects entropy production and spectral distortions. Mirror b retains its sudden value, with a separate stress transferring the same share correction as in the visible bath. The ratio of extra energy to one reference neutrino species is

    E(b) = (1−b)^(4/3)/2^(1/3) + b^(4/3)/ν^(1/3)
    C(N) = B (2+ν y³)^(4/3)/2
    Δ = C(N) [A + x⁴ E(b)].

Each term comes from energy proportional to gT⁴ with gT³ fixed by the comoving entropy share. For identical thermal splits C E=B+N. The old formula mixed N=3.044 in this sum with N=3 in the axion dilution. With the thermal-equivalent correction the axion multiplier is 2.878375 instead of 2.857924. Changing the energy matching convention at w=.004, u=.0094 to a physical visible temperature of 200 or 50 GeV gives .055847 or .057684. Their spread exceeds .001. A consistent calculation should evolve the actual heat capacities throughout injection.

**Formal scope.** At fixed entropy, moving d>0 from cooler neutrinos to hotter photons raises E. [Lean](Heat.log) bounds the increase between 4d/3 times the old and new temperature gaps. Uniform temperature minimizes energy. [Z3 and Arb](bounds.py) check the ordering and counterexamples, including equal energy with unequal entropy in ideal plasmas. For w=.004, u=.0094, b in [.483,.496], visible N in [3,3.044] and equal high g, monotonicity and outward-rounded endpoint evaluations enclose Δ in (.05637860,.05695331). The numerical evolution's membership in this box is unproved. The box does not include every cold case. The extrema use the opposite corners because E decreases with b in this interval.

## Allow entropy production

In an [exploratory follow-up](gradual.md) start at q=120 MeV/x and continue to q=.012 MeV. In each bath exchange energy J per e-fold in units of π²/30 according to

    J = ν (T_γ⁴−T_ν⁴) min(1,max(0,(g_s−2−ν)/3.5)) T_γ⁵/(H T_*³).

Here H uses the same reduced normalization. The electron suppression is approximate. The normalized entropy derivatives are −3J/(4 T_γ p³) and +3J/(4 T_ν p³), where p=q or xq. The total is nonnegative. This closure extends a thermal approximation, see [Escudero](https://arxiv.org/abs/2001.04466) for a more complete treatment. Fit T_*=1.72065 MeV in isolation to 3.044 and hold fixed. At w=.004 the two entropy gains are .00004572 and .00003883. Net Δ relative to the calibrated visible value is .056754. Agreement does not control omitted weak processes, later axion scattering, mirror recombination, neutrino masses or the mapping from total energy to a free-streaming CMB likelihood.

Use `from entropy.late import late` and `late(w,u)` from the study directory for the sudden high-g test. Use `model(w,u,endpoint=200)` for the finite visible temperature convention in GeV. Tested w ranges from 1e−6 to .02 plus the symmetry and empty controls. Run `bash replay.sh` or `bash replay.sh --skip-lean` with the enclosing environment. The thermal tests double the entropy grid from 4001 to 8001, raise the momentum quadrature from 64 to 96 points and refine the stiff integration. An initial implicit solver trial sampled negative entropy. The revised solver bounds trial evaluations away from zero and checks accepted steps stay strictly above those guards. The outputs are numerical and independent of the algebraic proof status.
