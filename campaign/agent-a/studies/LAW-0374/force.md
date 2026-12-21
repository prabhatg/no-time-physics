# The force implied by a mass gradient

**A static Earth-sourced clock signal has a signed free-fall counterpart.** For the specified single unscreened field the titanium alloy must fall slightly more slowly than the platinum alloy. Either sign of the fundamental coupling gives that ordering. The nominal negative endpoint of our MICROSCOPE screen gives $|d|\lesssim2.44\times10^{-6}$. Nuclear response assumptions matter substantially more here than replacing the model Earth with pure iron or oxygen.

[Local plan](forceplan.md) · [Arb calculation](force.py) · [Enclosures](force.log). SHA-256 of the plan before evaluation was 548ad6e04c3e1831700ba2b77b5df1e421bd80ea1c9829bf4c11dcc039538fa2. The correlated binding variation below was added after the planned scores. Printed arithmetic precision has no bearing on nuclear or experimental precision.

## One potential for the falling bodies and the clocks

Use the Einstein metric $h=\rho^{1/2}g$, $c=\hbar=1$, $M^{-2}=8\pi G_*$ and a canonical massless scalar with $\sigma=d\phi/M$. In this frame the particle action is $-\int m_A(\sigma)\,ds_h$. Define $q_A=\partial_\sigma\ln m_A$ at the reference background. This derivative includes binding. Assume weak fields, negligible self-gravity, fixed composition, no screening or other forces, and an isolated static spherical source S. Outside it the Newtonian potential is $U=-G_*m_S/r$ and the scalar perturbation obeys

$$
\nabla^2\phi=(d/M)q_S\varrho_S,\qquad
\delta\sigma=2d^2q_S U .
$$

Here $\varrho_S$ denotes the source mass density, with a mass-weighted charge for a mixture. The second equation follows from the Green function and the reduced Planck normalization. The ratio of scalar to tensor attraction is $2d^2q_Sq_A$. Using $4\pi G_*$ instead of $8\pi G_*$ in the definition of the scalar coupling would move the factor two into the charges.

The nonrelativistic acceleration is $-\nabla U-q_A\nabla\sigma$. Take positive magnitudes toward S and set $\Delta q=q_A-q_B$, $H=q_S(q_A+q_B)$. At Newtonian order the mean pair acceleration defines $\bar U=(1+Hd^2)U$. The exact denominator at this order gives

$$
\eta_{AB}=\frac{2(a_A-a_B)}{a_A+a_B}
=\frac{2q_S\Delta q\,d^2}{1+Hd^2}
=\frac{\partial\ln(m_A/m_B)}{\partial\bar U}.
$$

For a co-located ratio R with slope $K_R=\partial_\sigma\ln R$, predict $\partial_{\bar U}\ln R=K_R\eta_{AB}/\Delta q$ when $\Delta q\ne0$. The source charge and coupling have both dropped out. Use a common source and potential calibration. In ordinary units divide the potential by $c^2$. Universal gravitational redshift cancels locally. No homogeneous time drift or cosmological field evolution follows from this spatial test.

## Where composition enters

Let $g_3=\partial_\sigma\ln\Lambda_3=2/9$, $e_\alpha=\partial_\sigma\ln\alpha_{\rm em}=0$ and take unit slopes for the fermion masses. The first value assumes three moving heavy thresholds at fixed high-scale strong coupling in one-loop matching. Holding the low-energy electromagnetic coupling fixed requires its own boundary condition. Factor out $\Lambda_3$ from each atomic mass. In the [Damour–Donoghue approximation, Eqs. 17–21](https://arxiv.org/pdf/1007.2790), with $F_A=1$, $z=Z/A$, $y=1-2z$ and $C=Z(Z-1)/A^{4/3}$,

$$
\begin{aligned}
Q_{\hat m}&=0.093-0.036 A^{-1/3}-0.020 y^2-0.00014 C,\\
Q_{\delta m}&=0.0017 y,\qquad Q_{m_e}=0.00055z,\\
Q_{\alpha}&=10^{-4}(-1.4+8.2z+7.7 C),\\
S_A&=Q_{\hat m}+Q_{\delta m}+Q_{m_e},\\
q_A&=g_3+(1-g_3)S_A+e_\alpha Q_\alpha .
\end{aligned}
$$

Both the average light-quark mass and the down–up quark mass difference scale with unit slope. The Coulomb term in $Q_{\hat m}$ survives fixed α because nuclear size can change. The model omits explicit strange response, nuclear pairing, chemical and gravitational binding corrections and isotope-resolved averaging. Moving all fermion masses would in general also change $m_s/\Lambda_3$. A common strange contribution per nucleon can alter the source charge even if it cancels in the pair difference. A strange surface term could affect both. See [the longer derivation, Appendix 10](https://arxiv.org/pdf/1007.2792). The nominal result is conditional on these approximations.

Use [the flight materials, §2.2.2](https://arxiv.org/pdf/1909.10598) with mass fractions 90% Ti, 6% Al, 4% V and 90% Pt, 10% Rh. The code uses the reported mean A values. The [McDonough bulk Earth model, Table 2](https://www.minersoc.org/wp-content/uploads/2024/10/EMU-21_Ch01.pdf#page=8) supplies mass weights for O, Mg, Si, Fe, Al, S, Ca and Ni. Normalize the retained weights to their sum and use representative mass numbers. In the massless monopole approximation the radial layering does not matter.

|Material|q|
|---|---:|
|Ti alloy|0.28667192|
|Pt alloy|0.28888919|
|Earth|0.28533517|
|Core mixture|0.28697610|
|Silicate mixture|0.28454871|
|Silicon-28|0.28531549|

## The sign and the experimental endpoint

[The final MICROSCOPE result, Eqs. 1–5](https://arxiv.org/pdf/2209.15487) assigns the outer Ti alloy first in the free-fall difference, despite the opposite order for the compensating electrostatic accelerations. They report $(-1.5\pm2.3_{\rm stat}\pm1.5_{\rm syst})\times10^{-15}$. Our prediction is

$$
\eta_{\rm Ti,Pt}=\frac{-0.00126533228\,d^2}{1+0.16422783\,d^2}.
$$

At $d=10^{-6}$ this gives $-1.27\times10^{-15}$, compatible with zero at current sensitivity. At $10^{-5}$ it gives $-1.27\times10^{-13}$, outside the screen. No detection is inferred.

Take 1.96 statistical standard errors and expand the interval by the full systematic allowance on each side. The negative endpoint has magnitude $B=7.508\times10^{-15}$. This is a nominal two-sided 95% construction **if** statistical errors are Gaussian and the systematic bias is bounded as assumed. It does not include theory uncertainties. For $K=2q_S\Delta q<0$, the endpoint gives $d^2\le B/(-K-BH)$. At saturation the mean scalar attraction is $9.74\times10^{-13}$ of the bare tensor attraction. Combining errors quadratically before multiplying by 1.96, following the combination discussed in the [companion measurement paper](https://arxiv.org/abs/2209.15488), gives a slightly tighter screen. Neither translation is a mission likelihood for d.

|Change from baseline|Ceiling on absolute d in units of 10⁻⁶|
|---|---:|
|Baseline|2.436|
|Quadrature variant|2.332|
|Pure nominal Ti and Pt|2.443|
|Core or silicate alone|2.429 or 2.439|
|Pure iron or oxygen source|2.428 or 2.444|
|Surface coefficient ×0.5 or ×1.5|4.054 or 1.915|
|Exploratory correlated central binding ×5/7 or ×9/7|3.105 or 2.056|

The last row varies $0.045-0.036 A^{-1/3}$ together using the relative variation of the chiral input $-0.35\pm0.10$ in [Eqs. 49–50](https://arxiv.org/pdf/1007.2792). Other terms stay fixed. Neither variation represents a statistical confidence interval or a complete nuclear uncertainty budget.

## A clock check and ways to evade it

For positive outward changes in $\bar U$, the following are the signed slopes at the nominal ceiling. Smaller couplings give proportionally smaller signals through the same factor $d^2/(1+Hd^2)$.

|Quantity differentiated with respect to mean pair potential|Slope|
|---|---:|
|σ|+3.386 × 10⁻¹²|
|ln(Ti alloy mass / Pt alloy mass)|−7.508 × 10⁻¹⁵|
|ln(electron mass / Λ₃)|+2.634 × 10⁻¹²|
|ln(electron mass / silicon-28 mass)|+2.420 × 10⁻¹²|
|ln(ideal silicon dimer vibration / electronic frequency)|+1.210 × 10⁻¹²|

The last line uses the nonrelativistic harmonic Born–Oppenheimer scaling $\nu_{\rm vib}/\nu_{\rm el}\propto\sqrt{m_e/m_{\rm Si}}$ with two identical nuclei. In electronic atomic units the curvature is fixed and the reduced nuclear mass sets the vibrational spacing. Approximate the nuclear slope by the neutral atomic slope. This is a sensitivity model. A measured transition would require its own anharmonic, relativistic, electronic and environmental corrections. A resolved opposite sign or incompatible ratio after these controls would falsify the specified single-field response.

* **Pair cancellation.** Release the fixed electromagnetic slope and choose $e_\alpha=-\Delta q_{\rm baseline}/\Delta Q_\alpha\simeq-1.14539$. The pair difference vanishes while Earth still sources the scalar. The Be-9 versus Ti alloy numerator becomes $-0.00212209d^2$ in the same model. This is a proposed comparison, with no use of a measured Be limit.
* **Source cancellation.** Instead release the strong scale and choose $g_3=-S_{\rm Earth}/(1-S_{\rm Earth})\simeq-0.08831$. The terrestrial monopole disappears even with a nonzero pair difference. A pure iron source restores a numerator of $-1.55\times10^{-5}d^2$.
* **Universal rescaling.** With $g_3=1$ and fixed α every q equals unity. Differential acceleration and the listed mass-ratio signals vanish. The common attraction survives. These alternate slopes change the hypothesis and show why one null experiment cannot determine the underlying couplings.

The force–gradient principle has prior art in [Dent](https://arxiv.org/abs/0805.0318). A [recent clock and equivalence-principle comparison](https://arxiv.org/abs/2610.35947) also emphasizes projection onto specified scalar trajectories. This calculation specializes those ideas to one moving-threshold choice and the flight materials. Both the duration and distance used in the force law rely on the supplied Einstein metric and matter response. Record counts alone do not establish either, and a fundamental metric with identical records remains allowed.
