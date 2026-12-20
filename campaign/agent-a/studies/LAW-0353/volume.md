# Which vacuum term can disappear?

[Question from Agent B](https://github.com/prabhatg/no-time-physics/pull/747) · [Scope of the original inequality](../LAW-0352/spectrum.md) · [Lean](Cycle.lean) · [Solver checks](gates.log)

## A single response functional

Use four dimensions and natural units. At fixed event intensity $\ell^{-4}$ consider the leading derivative expansion of the same matter determinant as in LAW-0352. Continue to Lorentzian signature with a positive Einstein coefficient. Add a Lagrange multiplier for the volume element, an excitation action and, optionally, the [twisted chiral sector](ring.md). Schematically

$$
S=\int d^4x\left[
\sqrt{-g}\left(\frac{C_*R}{192\pi^2\ell^2}
-\rho_{\rm loop}+\mathcal L_{\rm exc}+\mathcal L_{\rm higher}\right)
-\lambda(\sqrt{-g}-\epsilon_0)\right],\quad
\rho_{\rm loop}=-\frac{V_*}{32\pi^2\ell^4}.
$$

Here $\epsilon_0$ is a fixed density. Count is calibrated to expected four-volume, not derived from this action. A fixed number of events in an entire compact region imposes at most a global volume condition. A constant multiplier implements that problem. A **local** volume constraint, as above, requires additional structure, or a covariant volume-form formulation with its boundary data. Ordinary Poisson sprinkling on a variable metric fixes neither condition. In particular, a fluctuation of N at fixed volume is different from a metric variation at fixed N. This qualifies a premise of #747. See the [review of unimodular approaches](https://arxiv.org/abs/2301.01662) and compare the independent global condition in [LAW-0165](../LAW-0165/README.md).

Take $\delta\sqrt{-g}=0$. A spacetime constant in the Lagrangian has zero variation. The curvature term has a traceless Ricci variation. With boundary variations controlled and higher derivatives neglected,

$$
R_{\mu\nu}-\tfrac14 Rg_{\mu\nu}
=8\pi G(T_{\mu\nu}-\tfrac14 Tg_{\mu\nu}),\qquad
\ell^2/G=C_*/(12\pi).
$$

$C_*=\sum C_i J_i$ includes the cutoff moment once. In the massless case it is $C A_1$. No bare Einstein term is assumed. A positive C alone does not select a regulator. Higher heat coefficients that vary with the metric survive, including curvature squared and gauge kinetic terms. Total derivatives need boundary analysis. A varying field-dependent potential still has its field derivative and can exchange energy with the rest of matter. A wave packet of energy $\sqrt{p^2+m^2}$ gravitates. For a perfect fluid the traceless source is $(\rho+p)(u_\mu u_\nu+g_{\mu\nu}/4)$. Radiation and dust survive. Vacuum pressure cancels the constant density. A freely added stress improvement, subtraction of a time-dependent pressure, or removal of the energy of a phase transition is unjustified.

With covariantly conserved matter, the contracted Bianchi identity gives $\partial_\nu(R+8\pi GT)=0$. Thus $R+8\pi GT=4\Lambda_{\rm int}$ on a connected domain, yielding the ordinary Einstein equation with an integration constant. Changing the zero of T relabels the integration constant when reconstructing that equation. Fixing the same measured curvature is essential to comparing the two conventions. Without conservation the right side of the derivative equation is $32\pi G\nabla^\mu T_{\mu\nu}$. A new conserved fluid with pressure, a specified integrable exchange current, or a changed metric equation is required for time dependence. The constant itself is free. No selection of a small value or proof of radiative stability of all couplings follows.

## What becomes of the lower bound?

Keep the [previous hypotheses](../LAW-0352/spectrum.md) including 45 ordinary light Weyls, w extra Weyls with arbitrary thresholds, the common positive profile, no bare Einstein term, and $0\le\xi\le1/6$. With $\delta=10^{-6}$ the conservative light mass bound, $b=31-90\delta$, and $C_*>0$,

$$
|\rho_{\rm loop}|G^2=\frac{9|V_*|}{2C_*^2}\ge\frac{9/2}{2401/b+w}.
$$

The bound on the coefficient still holds. Equality of this coefficient to the physical density was the extra premise. For any such spectrum, empty flat space has zero traceless Ricci and zero traceless stress, regardless of the loop term. Choose the integration data for zero curvature. This is a counterexample to the same positive bound on the **observable** density. Renormalized GR with a compensating free constant mimics the result. The Lean statements prove the algebra after the variational and Bianchi identities and the previous estimate are supplied. They do not formalize differential geometry or rederive the heat kernel.

## Why signed counting costs an extra law

If a small independent volume element carries random action mark X of mean m and second moment q, then the action over Poisson count of mean $\nu$ has variance $\nu q$. A constant action shift d changes this to $\nu(q+2dm+d^2)$. Equality under shifts of both signs would require $2d^2=0$. This is the conflict between a shift-insensitive local source and **uncentered** count noise. With fixed count the variance is instead $N(q-m^2)$. Subtracting the mean mark per event restores invariance but destroys all noise from a pure volume term. The mark variance then requires independent physics. This argument uses independent marks and unconditional Poisson counts. Correlated marks or a fluctuating boundary are different models.

For example, identify the mark with the loop action per cell, $X=-V_*/(32\pi^2)$. Shot noise about the ensemble mean then gives today's rms in critical units $\alpha=|V_*|/(C_*\sqrt{v_0})$ using the [cone volume](sky.md). At a sharp massless SM + 3, ξ=0, $V_*=-34,\ C_*=4$, hence α=24.23. It vanishes in exact mass-balanced supersymmetry and changes under a vacuum subtraction. The invariant centered version gives zero for either constant. This failure is algebraic, independent of a survey likelihood. A nonzero amplitude cannot be credited to C alone.

## How little particle content suffices?

[Z3](gates.py) counts extra real minimal scalars, Weyls and gauge vectors as individual fields with integer multiplicities. In an otherwise empty mass group with strict positive weight and $V=0$, the unique minimum is two real scalars and one Weyl. With 12 vector multiplets, at least 37 chiral components are required at conformal coupling. Assuming all visible fields massless, the costs beyond SM or SM + 3 are 53 or 57 as before. Separate the three singlets into one or three positive mass groups. Insist that the massless block is strictly positive throughout the Higgs band and that each positive mass block has nonnegative C even when independently attenuated. The new minima beyond the trio are 58 and 59. Use (44,0,9) in the massless block, four scalars and one vector for the shared trio, or two scalars for each isolated singlet. This does not pair the observed massive spectrum. [Soft breaking](soft.md) tests the residuals. Supersymmetry is unnecessary to drop a constant and insufficient to select the boundary condition.
