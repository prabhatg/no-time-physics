# How much does the plasma history matter?

[Protocol](plan.md) · [Solver](thermal.py) · [Fluid history](plasma.log) · [Zero crossings](zeros.log) · [Rotor](rotor.log) · [Stability](modes.log) · [Nonlinear challenge](dispersion.log)

This section deliberately tests a real-field descendant at D=0 in a patch that chose the positive vacuum. Its dust and radiation history is a bounded rival. The complex phases and the radiation model have separate initial conditions. The results cannot be multiplied or concatenated into a single abundance.

## Two crossings in a local fluid approximation

Adopt the [inherited EOS and deformation rules](../LAW-0253/dynamics.md), rest-frame trace F=b−3P_b and T=T(b). The archive carries the exact [interpolation](eos/eos.py) and coefficients. With N=ln a, dust density D_m, visible energy b, constant Γ and H²=(D_m+b)/(3M²),

    D_m′=−(3+Γ/H)D_m,   b′=(Γ/H)D_m−4b+F,
    T (s a³)′=a³ (Γ/H)D_m,    s=(4b−F)/(3T).

Start at total G⁴, T=.005 GeV. Use Γ/H_initial=.1,1,10,100 as controls. Initial temperature and the pressureless reservoir are assumed. No imposed temperature profile. Integrate in log(1+N/shift) with shift=b_initial/(G⁴ Γ/H_initial) to resolve the rising branch. Stop the fluid integration on cooling at 5 GeV. After verifying negligible dust extend with entropy conservation to .155 GeV. The downward passage uses this extrapolation. Early equilibrium is an assumption at extraordinary heating rates.

| Rate | Central peak GeV | Rising N at .155 | Cooling N at .155 | Comoving entropy ratio across crossings |
|---:|---:|---:|---:|---:|
|.1|211.2|9.81×10⁻¹⁵|9.198|9.64×10¹¹|
|1|358.1|9.81×10⁻¹⁶|8.914|4.12×10¹¹|
|10|515.4|9.81×10⁻¹⁷|8.799|2.91×10¹¹|
|100|595.3|9.81×10⁻¹⁸|8.779|2.74×10¹¹|

## A periodically coupled scalar

Let X=χ[1+1/(1+(T/.155)⁸)], Y=ε(D_m+F). The cold sector remains unheated. The exponent and join approximate a steep susceptibility decrease, with [lattice motivation](https://arxiv.org/abs/1606.07494). No fit is implied. Keep only first-order conformal trace work, neglect bath feedback and evolve x=θ+π/2 from the cold plateau stationary angle and zero velocity. At the initial slice the plateau trace 4G⁴ is replaced by the dust trace, the inflaton phase offset changes from .005 to zero, and x,x′ are retained. This quench is a deliberate boundary assumption, not a dynamical exit.

    x″+(3+H′/H)x′=(X cos x−Y sin x)/(fH)²,
    x_eq=atan2(X,Y),   ω=m_eff/H=(X²+Y²)^(1/4)/(fH).

At the plateau m_eff/H≈88837, pinning x near zero and suppressing the coupling β cos θ. At a simple Y zero the rate |x_eq′|/ω=fH|Y′|/X^(3/2). Resolve the zeros separately from the grid maxima. [C++](rotor.cpp) interpolates force coefficients and derivatives with cubic Hermite segments ΔN≤.0002 or .00005, substepping RK4 with 20,50,100 steps per inverse angular frequency or velocity scale. The first node uses the hot susceptibility limit for the sub-grid rising transition. This is a change of order χ on a dominant plateau-scale torque, relevant to tiny residuals. Compare [sample histories](path.log).

The central and high deformations give sampled rate ≤.000303. In the correlated low stress, g=10,100 have two sign reversals of the **total** trace. The first is at 400.47 or 583.81 GeV with peak rates at the zero of 8846 and 542569 respectively. The second is near 301.4 GeV. The low stress permits negative high-temperature plasma trace. Treat it as a failure probe, without a probability or assertion that the physical plasma has this sign.

To diagnose the cold extrapolation define k²=sin²[(x−x_eq)/2]+[(x′−x_eq′)/(2ω)]². For libration k²<1 use J=(8/π) f²m_eff [E(k²)−(1−k²)K(k²)] with complete elliptic integrals in parameter convention. It is the frozen pendulum action from integrating momentum around a closed orbit, with leading 2 f²m_eff k². Subtracting the moving velocity is a diagnostic, not a conserved canonical transformation for accelerating minima. At 10 GeV mJ/(s × .4374643 eV) ranges from about 10⁻¹⁸ to 7.1×10⁻¹⁸ in the smooth cases, where residual forced motion is important. The low-stress values .0033504 and .0044334 appear stable under refinement. **Both homogeneous extrapolations fail the perturbation test.** No relic prediction follows. The earlier broad conditional energy ceiling of [LAW-0257](../LAW-0257/transfer.md) remains if cold energy is already ≤10% of radiation at 5 MeV and subsequently conserved.

## Perturbation attack

[Second protocol](modes.md). Hold the source and metric fixed and evolve two quadratures at comoving k/H_initial=1 to 30000 and a zero-mode control. The linearized coefficient is (k/aH)²+(X sin x+Y cos x)/(fH)². Start with independent displacement and velocity basis (1,0),(0,ω_k) scaled by √(k³/ω_phys)/(2πf) at a=1, an instantaneous vacuum normalization. This assumes the preparation and ℏ. Test variance per logarithmic interval against one radian. [Mode solver](modes.cpp) rescales large gains. Three of nine nonzero modes at rate 10 and four at rate 100 cross the gate for low trace. None do for the central rate-100 control. Growth estimates after breakdown are counterfactual. No CMB isocurvature extrapolation.

[Nonlinear line](nonlinear.py). For the rate-100 k/H_initial=1000 case retain one real periodic cosine displacement with amplitude 8.43×10⁻²¹ and zero perturbed velocity. Evolve its difference from the homogeneous angle using trigonometric subtraction to avoid rounding the seed away. The fourth-order stencil and RK4 resolve the field through N=.29. Circular dispersion 1−|mean exp(iθ)| exceeds .1 near N=.18350, T=517.86 GeV. Peak dispersion .61970 varies by <.00004 across 32,64,128 sites and halved time step. At 128 the largest link change is .0963 rad. Estimated field energy over the instantaneous potential floor stays below 5.2×10⁻¹³ of background in this test. The matched central history stays below resolution. This is genuine nonlinearity in a specified reduced model, without a 3D phase population, radial defects or plasma feedback.
