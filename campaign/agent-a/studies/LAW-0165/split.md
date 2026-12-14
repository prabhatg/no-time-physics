# Subtracting a value, protecting a derivative

**VERIFIED definition.** Fix Einstein-frame units and a reference point q₀ in the LAW-0164 effective action. For each contribution write $U_i(q)=C_i+[U_i(q)-C_i]$ with $C_i=U_i(q_0)$. A constant is an identity operator in field space. A force is a covector $s_{iA}=\partial_A U_i(q_0)$, and a mass needs the canonically normalized covariant Hessian. A different choice of reference point repartitions the values but leaves the derivative at a given physical point unchanged. Matching counterterms can change individual entries. Only the full matched function is physical.

## Inventory on the same bicubic

**CONDITIONAL effective description.** Use the [SU(4) visible and SU(2) hidden completion](../LAW-0164/thresholds.md). Let d differentiate along any real light direction in the physical metric, including a combination of fields. Work in the local mass approximation, at fixed subtraction scale. The following formulas give the full differential for each specified contribution. They do not infer the unknown light eigenbasis.

**VERIFIED electron matching in the inherited scheme.** At Q equal to the reference electron pole mass m, let $P=16\pi^2$, $L=\ln(m^2/Q^2)$ and $K_e=\alpha m^4/(32\pi^3)$. From [the previous two-loop calculation](../LAW-0164/loops/README.md) the running expression rewritten in terms of the pole mass is
$$
U_e=-m^4(L-3/2)/P+(K_e/2)(2+12L-6L^2).
$$
Hence $C_e=3m^4/(2P)+K_e$ and
$$
dU_e=4m^4\,d\ln m/P+K_e(d\ln\alpha+16\,d\ln m).
$$
The coefficient 16 includes the log derivative with Q held fixed. For m=511000 eV and α=1/137 the two constant pieces are 6.477×10²⁰ and 5.016×10¹⁷ eV⁴. The old fixed-pole slope at $d_e=1.6\times10^{-5}$ remains $3.210\times10^{23}\rho_{\rm DE}$ per χ after subtracting both values. These are [arithmetic checks](tests.log), not invariant lower bounds on an unknown ultraviolet contribution.

**VERIFIED split colored comparison.** Use the punctured off-protection branch from LAW-0164. A pair with common squared mass x and scalar soft shift y contributes $U_T=3[F(x+y)-F(x)]/P$, $F(z)=z^2[\ln(z/Q^2)-3/2]$. At $\ln(x_0/Q^2)=1$, with $u=y_0/x_0$,
$$
C_T=\frac{3x_0^2}P[(1+u)^2\ln(1+u)-u-u^2/2],\qquad
dU_T=\frac{6}P(x_0+y_0)\ln(1+u)(dx+dy).
$$
At $x_0=10^{48}$ eV², $y_0=10^{24}$ eV² the value is 1.900×10⁴⁶ eV⁴. Fixed y and the assumed strong cancellation give slope $-2.093\times10^{79}\rho_{\rm DE}$ per χ. The degenerate control vanishes at y=0 here. The pair, scale and soft law are comparison inputs. Its one-loop shift cannot be assigned unchanged to the protected singular divisor.

**CONDITIONAL hidden ledger.** For the scale proxy $B=\Lambda_7^4$ with two 56s and matching scale M, $C=B_0$ and $dB=B_0(4\,d\ln M-8\pi\,dI_7/42)$. On the Higgs comparison replace the bracket by $4(42\,d\ln M-2\pi\,dI_7-24\,d\ln|V|)/18$. At I₇=25 and M=2×10²⁵ eV the logarithms base ten of $C/\rho_{\rm DE}$ are 105.309 and 96.646, respectively, the latter for |V|=M. A strong scale is not a computed vacuum density. In particular a pure phase of a single superpotential term need not generate any scalar potential. For genuine interference $U_{\rm int}=B(q)[1-\cos\Phi(q)]$ one has instead
$$
C_{\rm int}=B_0(1-\cos\Phi_0),\qquad
dU_{\rm int}=(1-\cos\Phi_0)dB+B_0\sin\Phi_0\,d\Phi .
$$
At a minimum with zero derivative the mass term $B_0\,d\Phi\otimes d\Phi$ still survives. [Phase and suppression tests](axion/README.md).

| Direction in the local basis | Leading differential under stated truncation |
|---|---|
| Re S, real areas, shape or bundle singlets | **CONDITIONAL** Contract the three differentials above with d ln m, d ln α, dx, dy, dI₇, d ln M and d ln abs(V). The classical area source vanishes. Finite thresholds can move. See [LAW-0164](../LAW-0164/thresholds.md) for explicit relative responses and limits. |
| Model-independent angle θ | **CONDITIONAL** Fixed perturbative masses give zero electron and colored derivatives. QCD contributes approximately Χ sin θ near its minimum. Hidden interference can add $B_0\sin\Phi_0/6$ on a fixed D₄ branch. |
| Internal periods b₁,b₂ separately | **VERIFIED in the leading anomaly truncation** Zero perturbative slopes and zero gauge-angle projections. A worldsheet harmonic of charge n adds $2\pi n_i B_0\sin\Phi_0$ at constant amplitude. |
| Common or relative hidden 56 phase | **CONDITIONAL** Common ψ enters Φ with derivative −4 on the D₄ ray. The relative phase is invisible to this anomaly. Neither is a defined angular coordinate at the origin. |
| Generic mixed motion | **UNRESOLVED** Add the Jacobian pullbacks including mass phases and the stabilized fields' response. A heavy field minimized as a function of q can still change the effective Hessian through mixing. |

## Why an offset cannot rescue LAW-0163

**VERIFIED variational result.** [Independent derivation and counterexamples](gravity/README.md). In Henneaux–Teitelboim (HT) gravity the density λ is constant on shell. At fixed four-volume flux a spatially and temporally uniform shift of the whole matter potential can be absorbed into λ. At fixed λ it changes curvature. This freedom fixes neither the required small resultant nor the derivative. A subtraction λ(q) would violate the flux equation. A discontinuous vacuum change also leaves a real step across epochs.

**VERIFIED protected-sector result.** The original rigid [Kaloper–Padilla prescription](https://arxiv.org/pdf/1406.0711) projects out a constant from the protected stress tensor. For a potential U it leaves the contrast $U-\langle U\rangle$ in the metric equation and the original derivative in the field equation. Only modes and regulators with the stipulated scaling receive that projection. Hidden dimensional transmutation would scale homogeneously if the full matching scale and all thresholds scale with the same global parameter and dimensionless couplings stay fixed. This is unproved for the mixed string and gravity sector. A finite-volume history and the second global constraint also matter. Treating a protected additive constant as an adjustable dark component would double count it.

**REFUTED in both prescriptions.** Subtracting these values suffices to protect the previous rolling solution. The electron gradient alone already violates its budget unless other derivatives intervene. No action here cancels a general field-dependent counterterm. [Weinberg's no-go](https://doi.org/10.1103/RevModPhys.61.1) concerns local adjustment at a constant-field, translation-invariant vacuum. HT supplies a global integration datum instead of a local extremization. The rigid theory introduces global constraints. A rolling axion is not constant, while an exact shift removes a potential derivative without fixing its value. None supplies a derived small positive constant in this calculation.
