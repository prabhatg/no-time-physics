# Predicting a force on a second trapped particle

[Local design](benchplan.md) · [Interval integration](bench.py) · [Results](bench.log)

**Proposed measurement.** Apply an independently calibrated +88.62 fN to bead 1 after measuring both particles undriven. Predict the change in balancing force on bead 2. In the benchmark it is **+18.73 fN**. A feedback system with precisely the same unforced distribution gives **−12.13 fN**. The distinction is experimentally interesting because it reverses the sign.

## Design and prior measurements

Use two polystyrene beads of nominal diameter 500 nm in water at 298 K. Constrain transverse motion and keep the same optical configuration through both stages. The [2024 optical binding experiment, Figs. 1–2 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11258337/) reports about 2 nm position accuracy near contact, 100 µs exposures and the following empirical pair energy, here in thermal units with r in nm,

$$
V(r)=\frac{3\cos(2\pi r/800+2.8)}{r/500-0.8}.
$$

This uses the perpendicular polarization fit, nominal wavelength in water and approximate denominator offset. Adopt a hard core at r=500. Treat the fit as a benchmark generator. The proposed traps, thermal width, fixed illumination, readout model and held-out drive are our design. The paper uses particle tracking and optical binding corrections to infer potentials. It supplies neither a measured prediction for this drive nor proof that the fit transfers unchanged to new traps. [SmartTrap, Fig. 6 (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13346115/) demonstrates automated pair-force scans. [Direct versus blinking tweezers](https://www.sciencedirect.com/science/article/pii/S0927775711002561) reports a 10 fN comparison scale. Neither supplies the precision budget for this design.

Let x,y be signed displacements of beads 1,2 from harmonic trap centers, both positive to the right, in units $L=65$ nm. The equilibrium generator has $r=1050+65(y-x)$ and $U=(x^2+y^2)/2+V(r)$ in units $k_BT$. Each stiffness is $k_BT/L^2=0.974$ fN/nm. Changing the optical fields to drive the first bead could change V. Supply a separate calibrated force F on the first bead, with $a=FL/(k_BT)$, and check for pickup at the second bead with the first particle removed. Countermeasurements should include swapping the particles, reversing force, varying polarization and varying electrolyte concentration. The optical source, tracking equipment, feedback when used and bath are external resources. Equal and opposite mechanical reaction goes to the optical support and fluid. Operating on the potential $U-ax$ requires work when a changes. At fixed force, controller-induced circulation may dissipate continuously.

## Reading the unforced histogram

For any equilibrium law with the change in energy exactly $-ax$, assume common support, finite normalization and full re-equilibration of all mobile degrees of freedom. Marginalizing the hidden ones gives $p_a(x,y)=p_0(x,y)e^{ax}/\langle e^{ax}\rangle_0$. This is standard [exponential reweighting](https://pmc.ncbi.nlm.nih.gov/articles/PMC8388617/). Under these assumptions the mean force on bead 2 balanced by its restoring trap changes by

$$
\Delta F_2=\frac{k_BT}{L}
\left[\frac{\langle Y e^{a X}\rangle_0}{\langle e^{a X}\rangle_0}-\langle Y\rangle_0\right],
\quad X=x+\eta,\quad Y=y+\xi .
$$

Here the dimensionless optical errors are independent of the positions and of each other. The input error's exponential moment cancels and the output mean error cancels, even with non-Gaussian errors if the needed moments exist. With jointly Gaussian but correlated errors the bias in brackets is $a\,\mathrm{Cov}(\eta,\xi)$, at most .084 fN in force units for two 2 nm rms errors in this design. State-dependent tracking errors or exposure blur need separate tests. No fit of V enters the reader. The equivalent physical estimator uses calibrated restoring slope times physical displacement, with exponent $F X_{\rm phys}/(k_BT)$.

An exploratory link to the radial switch experiment is the four-point density ratio of true coordinates. On the square with x,y each ±1/2, let $O=p_{++}p_{--}/(p_{+-}p_{-+})$. Independent trap energies cancel from $-\log O=2V(1050)-V(1115)-V(985)=.255482$ in thermal units. For reversible motion in y at fixed x, the difference of segment-averaged interaction forces between x=+1/2 and x=−1/2 is −16.17 fN. This restrained target differs from allowing the distribution to relax after a force step. Finite bins and blur do not in general cancel in O. A free energy of mean force includes every unresolved equilibrated mediator and shared support.

## Calibration sequence and projected precision

Freeze a joint histogram or paired records before revealing the force run. Weight individual records or integrate over bins with a controlled binning error. Measure the final mean through the independently calibrated restoring force at port 2 after settling. Use the same recorded baseline for both changes. Test a positive drive first, then reverse the sign as a diagnostic. The signed output includes any extra feedback force on bead 2. This compares different preparation blocks. It does not estimate the instantaneous pair force by evaluating it at the mean separation. Compare the [known non-Gaussian bias](https://pubmed.ncbi.nlm.nih.gov/27439853/).

|Drive in fN|Forecast change in fN|Linear approximation in fN|Circulation rival in fN|Design rejection threshold in fN|
|---:|---:|---:|---:|---:|
|+88.62|+18.727|+13.493|−12.125|13.03|
|−88.62|−1.116|−13.493|+39.287|15.21|

The script uses 160-bit ball arithmetic. Put $D=y-x$. The center $(x+y)/2$ is Gaussian of variance 1/2 with mean $(f+g)/2$ under tilt $fx+gy$. The D density is proportional to $\exp[-D^2/4-V+(g-f)D/2]$. Integrate moments to second order directly by passive tilting, then by completing the shifted trap square. Their difference in the reported means is below $10^{-8}$ fN. These are two evaluations of the same equilibrium model. For $D>30$ the omitted integrands are bounded by $D^2\exp(-D^2/4+1.45D+1)$ with log slope below −13. Integrated tails are under $10^{-71}$. The linear response at zero is $1/2-\mathrm{Var}(D)/4$.

Assume N=50,000 independent pairs per preparation, with independent Gaussian 2 nm rms noise. For $w=e^{aX}$ write $R=\langle w^2\rangle/\langle w\rangle^2$. Effective passive counts $N/R$ are 11,456 and 4,289. The large-sample variance of the weighted mean is $R[\mathrm{Var}_{2a}(Y)+(\langle Y\rangle_{2a}-\langle Y\rangle_a)^2]/N$. The common unloaded baseline cancels from the prediction error. Combine its remaining weighted-mean error with the larger independent loaded-mean error of the two models in quadrature. Require three standard errors, an additional 10 fN allowance and worst-sign first-order tolerances. These are 1% each on input force, input displacement gain and temperature through a, plus 1% each on output gain, slope and independent force transfer on the predicted change. The last assumption applies to differential calibration, with absolute offsets controlled separately. Neither threshold distinguishes the nonlinear prediction from its linearization at this guard. Both distinguish the selected rival at the modeled means. No statistical power or hardware confidence level has been measured.

The isolated Stokes relaxation time at viscosity .001 Pa s is 4.84 ms. Sampling every 15 such times costs about 61 minutes per 50,000 records. Optical barriers, hydrodynamic correlations and hidden states may require much longer. Use observed block autocorrelation and check both tails and repeat preparations. Quench or withhold any comparison with inadequate overlap, heating, drifting gain, trap anharmonicity outside calibration, photodamage, fluid flow, transverse leakage, controller delay, optical cross-coupling or unequal equilibration. If records are missing in a position-dependent way, reweighting can fail even in equilibrium.

## An active system with all the same passive snapshots

In dimensionless overdamped time take unit diffusion, $q=(x,y)^T$, $J(x,y)=(-y,x)$ and $M=I+\omega J$. Let drift be $-M\nabla U+a e_1$. This adds a nonconservative feedback force proportional to the transverse gradient. Include the repulsion in that feedback. At the hard wall use the limit of steep repulsion with reflection inward along $-M n$ for outward normal n. An ordinary reflecting wall without the controller's tangential response needs a different calculation. This idealized controller supplies a mathematical rival. Its realization would require finite bandwidth, extra work and explicit fluid coupling.

At zero drive, the full stationary density is proportional to $e^{-U}$ for any ω. More generally set $b=M^{-1}a e_1$. For $p\propto e^{-U+b^Tq}$ the generator integrated against p gives the boundary term $\int p(M n)\cdot\nabla f$ for a test function f, zero with the specified reflection. This follows from the antisymmetric part of M vanishing on the Hessian of f. Thus the active law uses the two tilts $b=a(1,-\omega)^T/(1+\omega^2)$. For ω=.5 the signs reverse as tabulated. If the input instead enters through $M a e_1$, the active device passes the force comparison too.

Ordered records help. In the ideal diffusion,
$$
\lim_{\epsilon\downarrow0}
\frac{\langle y(0)x(\epsilon)-x(0)y(\epsilon)\rangle}{\epsilon}
=M_{21}-M_{12}=2\omega .
$$
Integration by parts of the two drift terms gives the matrix difference, with boundary terms canceled by reflection. This limit concerns the overdamped model. In a real experiment vary lag above the inertial and detector times, test the controller response and subtract velocity-dependent imaging effects. [Thapa et al.](https://arxiv.org/abs/2310.12718) study probability currents in driven colloids. A measured circulation by itself does not identify the drive coupling.

The equilibrium test needs no calibrated elapsed times inside the static histogram. Acquisition, relaxation and the circulation diagnostic use external time. Lengths come from optical and trap calibration. A fundamental metric remains allowed. No absolute coupling or emergent spacetime scale follows.
