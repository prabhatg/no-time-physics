# Recovering radiation from a screened force

[Forecast](plan.md) · [Exact checks](formal.py) · [Analytical line](line.py) · [Density](measure.py) · [Infrared control](corrected.py) · [Widths](decay.log)

## A common action

**Analytical reduction.** Use c=ℏ=1. Keep the [LAW-0207 source](../LAW-0207/action.md) and the positive current and shear cuts of [the three-family calculation](../LAW-0207/density/README.md). In the first experiment two massive Abelian fields couple to a conserved current along w=(1,1/4), with q=e²=4π/137.036. In a transverse polarization at positive Euclidean squared momentum Q the free mass matrix is diag(h,1), h=μ² with μ=.5 or .25. Write W=wᵀw=17/16. Introduce auxiliary oscillators X_t with inverse Q+t and derivative mixing Q b(t) wᵀA X_t. Add the unit soft vector kinetic matrix. The same Gaussian reduction follows from transverse field-strength mixing. The Stückelberg completion and longitudinal constraints are inherited. Choose

    z(Q)=∫J(t)dt/(t+Q),   N=z(0),   b(t)²=(1−f)J(t)/(NWt).

The squared norm of the mixing column in the coupled direction is 1−f. Thus the kinetic matrix is positive for f>0, semidefinite at f=0. The uncoupled direction still requires its own kinetic term. The input J includes the five [inherited rows](tower.py) and light groups of multiplicities 3,9,9 with charges squared 1,4/9,1/9. Use the prior rounded light mass and cutoff multiplier in [line.py](line.py). Both N/Z and the assigned stress over its budget agree with unity to better than 10⁻¹² before dilution. Z=16π²/q. Actual current dilution is (1−f)Z/(WN). A matching stress dilution leaves the rest of the budget independent. The spectrum is postulated in this quadratic model. Resolving its own interacting loops again would double count it.

Elimination and rank-one inversion give the exchange qD. Let D₀=1/(Q+h)+1/[16(Q+1)]. Then

    F(Q)=1/D(Q)=1/D₀−(1−f)Q[1−z(Q)/N]/W
        = c−b/(Q+r)+fQ/W+κQz(Q),
    c=(h+1/16)/W², b=(1−h)²/(16W³), r=(1+h/16)/W,
    κ=(1−f)/(WN).

For Im Q>0 each positive term in Im F has the sign of Im Q. For Q≥0, F starts positive and increases. Equivalently eliminating a finite positive oscillator system gives a positive sum of resolvents and an optional constant. The continuum relation follows by the cut integral with isolated zeros included. Put M_j=∫tʲJ(t)dt, F∞=c+κM₀ when f=0. The sum rules for D=C+∫dν(t)/(Q+t) are

    C=0, ∫dν=W/f                                      f>0
    C=1/F∞, ∫dν=(b+κM₁)/F∞²                          f=0
    ∫dν/t=D₀(0)−C,  ∫dν/t²=1/h²+1/16                either.

A sharp change in C is possible at zero bare term because the limits f→0 and Q→∞ do not commute. The constant acts at coincident points. It contributes neither a radiating pole nor a separated static force.

**Certified evaluations.** At μ=.5,f=0, C=3.252991864 accounts for 80.074% of D(0) and 97.39% of D(16). Only .809508136 of D(0)=4.0625 comes from propagating weight. D(16) is about 51.216 times the soft-matched tree value. [Independent retuning](induction/README.md) proves a sharp 1.32418333% obstruction even allowing general positive mass mixing against the old stronger exchange while retaining the mandatory continuum. A changed filter can evade that test at the cost of almost entirely independent gravity.

## Which states carry the weight?

**Analytical formula and numerical reconstruction.** For a term J=c₁β+c₃β³ on [a,U], β=√(1−a/t), use y=β(U), v=√(1−a/s). The real principal value of ∫β dt/(t−s) is 2 atanh y+v log|(y−v)/(y+v)| above threshold. Below it replace the second term by −2u atan(y/u), u=√(a/s−1) for 0<s<a. The β³ transform follows by multiplying the first transform by 1−a/s and adding a/s times its value at zero. On the lower Q lip write F(−s−i0)=U_s−iπY_s, Y_s=κsJ(s). Then

    dν/ds=Y_s/(U_s²+π²Y_s²).

The inverse pole at r is a zero of D. On every open gap F(−s) decreases strictly. Immediately above a sharp upper cutoff with nonzero J it starts at positive infinity. Its certified sign at the next threshold counts possible gap poles. At full induction the .5 model has none. The .25 model has one between 2.8567 and 4, numerically at squared mass 3.844616 with weight 3.13067. Each gap zero carries weight −1/(dF(−s)/ds). For f>0 the uppermost interval also has a root. Some roots lie too near the logarithmic endpoints to resolve in double precision. [Endpoint signs](line.log) and [resolved poles](measure.log) are separate evidence.

The numerical integrator uses split panels near endpoints and zeros, with Gaussian rules of 12,24,48 points. It treats the light charges as massless in the real part where the difference is suppressed by the tiny squared threshold. The original direct mesh can miss about 80% of the inverse second moment even with accurate static readings. [Logarithmic sampling](infrared.md) extends to the true threshold and restores its phase-space factor. All fine-grid probes, total weight and slope then pass 1%. These are convergence tests, including unresolved endpoint residues, not certified quadrature errors.

**Separated potential.** In the intermediate region 4m_light²≪s≪.114 and sufficiently small s, J≈16 and dν/ds≈16κD(0)²s. For two opposite charges at separation R the potential is −q/(4πR) times ∫exp(−R√s)dν. Hence

    V(R) ≈ −q/(4π) × 192κD(0)² / R⁵.

For f=0, μ=.5 the predicted coefficient after removing −q/(4π) is 1.7318669. Numerical values at R=100,1000 are 1.73419 and 1.73190. At 10²⁴ only about 45% of the intermediate tail remains. The nonzero light mass ultimately cuts it off. This is a conditional long-range interaction of the assumed continuum. No universal fifth-power force is inferred.

## From the line to matter

**Numerical leading functional with independent certified bounds.** Keep the free radius-two source derivative d of [the previous action](reference.py), unit charged mass, n=m². Integrate over ordered pairs of the actual spectral measure using

    Γ/(2−m) = (q/(2π²))² ∫∫_{√t+√u<m} C_n(t,u)² λ(n,t,u)^(3/2) dν(t)dν(u)
                /[64πm³d(2−m)].

C_n is the [same unit triangle](../LAW-0207/action.md), λ=(n−t−u)²−4tu. Off-diagonal pairs appear twice, diagonal pairs once. The local contact contributes no independent final mode. [Code](decay.py) integrates one simplex direction analytically, uses 32,64,96 nodes on the remaining one and 8,16,32 nodes per density panel. Nodes below 10⁻⁹ in squared mass are omitted here. Their total mass is at most 10⁻⁹D(0) by positivity. For an absolute bound on the omitted integral multiply twice that weight by total mass and nF(n)² with F(n)=2 asin²(√n/2), as in [the independent kernel bound](rival/README.md). This loose bound does not supply a relative error for the small rates.

| μ | f | Γ/gap at 1.50 | At 1.98 | At 1.99 |
|---|---:|---:|---:|---:|
| .50 | 1 | 5.1474×10⁻⁶ | .00024410 | .00039160 |
| .50 | .5 | 2.9494×10⁻⁶ | .00052346 | .00085535 |
| .50 | 0 | 6.0548×10⁻⁹ | .000006159 | .000010652 |
| .25 | 1 | 9.8510×10⁻⁶ | .00031110 | .00049519 |
| .25 | .1 | .00005436 | .00402832 | .00663809 |
| .25 | 0 | .00000855 | .00188395 | .00306774 |

At .5 and saturation, five readings alone certify a shallow ratio below .00008302. They permit distinct radiation spectra. [The historical free width challenge](rival/sharp/README.md) narrows the separate old-charge minimum to 1.077393960991%–1.077393961003%. It does not constrain this new charge and measure.

[Finite moving calculations](pair/README.md) instead iterate the screened exchange and production cut. At U=20 the old contact gives 1.81292 times the target shallow binding. With rest matching, moving gap errors are 1.7452%, 1.8778%, 2.0283% at P=5,6,8. The last residue error is .8839%. The contact makes a once-subtracted production slope UV sensitive. Additional matching, full crossed diagrams, and a joint interacting unstable-source calculation are still required. It would be inconsistent to combine that finite derivative and the free inclusive calculation as an exact physical lifetime.

[Metric variation](stress/README.md) includes the derivatives of the mixing terms. At Q=4,16 the separate vector, bath and mixing pieces 10.952816, 10.891771 and −21.832685 give about .011903. Missing the mixing contribution destroys the stress check. The contact cancels in the divided difference but remains in the isotropic response. Spacetime, momenta, pulse duration and gravitational calibration here are inputs.
