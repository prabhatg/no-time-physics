# Can changing a closed source change the force outside it?

[Design](sourceplan.md) · [Arb and exact checks](source.py) · [Output](source.log) · [Earlier free-atom test](../LAW-0375/state.md) · [Gravity balance](../LAW-0376/gravity.md)

**Yes at finite separation, but an isolated spherical redistribution of fixed energy has zero external Newton signal.** A scalar can leave a force after this null. A related mass-transport experiment has a much larger conventional signal. In that experiment one measured matter-wave phase predicts two forces on a held-out mass. No hardware was operated.

## A common energy for both readings

Take a conservative, quasistatic, weak-field Hamiltonian. For body i, write the complete equilibrium rest mass as $m_i(\sigma)$ and $q_i=\partial_\sigma\ln m_i$, with $\sigma=d\phi/M_{\rm Pl,red}$. Use one canonical scalar, an unscreened linear source, Einstein gravity and a common conversion from energy to phase. For nonoverlapping point constituents the leading interaction after eliminating the fields is

$$
H_{\rm int}=-G\sum_{i<j}\frac{m_i m_j}{r_{ij}}
\left(1+2d^2q_iq_j e^{-\mu r_{ij}}\right).
$$

For instance the scalar energy in natural units has integrand $[(\nabla\phi)^2+\mu^2\phi^2]/2+J\phi$, with $J=\sum_i d q_i m_i\delta_i/M_{\rm Pl,red}$. The minimizing field gives $-\langle J,(-\nabla^2+\mu^2)^{-1}J\rangle/2$. Self energies are absorbed into the masses. Adding a second pair interaction for the same field would double count its energy. Include kinetic energies, internal excitations and a potential for the frame, latches and transfer mechanism. Use separations relative to the frame. Releasing it gives opposite reaction momentum to the force on the probe. Internal energy slopes include elastic and nuclear binding and any stored field energy, as in [the matter model](../LAW-0374/units.md). A gap D has scalar mass increment $q_D D/c^2$, where $q_D=\partial_\sigma\ln D$ can differ from the body's bulk q.

Use two settled source configurations a,b. Let $\Delta V(X)$ be the change in interaction energy per unit receiver mass at X. The radial change in force **inward** is $m\partial_R\Delta V$. A clock with gap D compared between C and P has a fractional modulation $y_D=[\Delta V_D(C)-\Delta V_D(P)]/c^2$ with receiver charge $q_D$. By exchanging the order of the two energy differences, the extra work to switch a→b when a clock excitation is at C rather than P is $D y_D$. This requires transferring the same excitation and including the reference that lost it. It is an endpoint energy identity for clamped states. A driven apparatus additionally incurs dissipation. A two-path atom of mass m measures the analogous *whole rest mass* phase $m[\Delta V(C)-\Delta V(P)]T/\hbar$ up to phase convention, with its own bulk charge. This is not a direct reading of a Compton oscillator.

## Reservoir-inclusive null

Symmetrically move E from radius $a=.15$ m to $b=.30$ m in an ideal isolated assembly. Let $\epsilon=E/c^2$, with scalar derivatives of the lost and gained energies $q_a,q_b$. Use thin isotropic sheets of complete stationary cells, negligible residual change elsewhere and negligible higher-order field backreaction. Isotropic emission and absorption can be implemented in the model by matched radially opposite transfers. For a receiver at $R>b$ average the kernel over a sheet of radius s using $l^2=R^2+s^2-2Rs\cos\theta$,

$$
\langle e^{-\mu l}/l\rangle=e^{-\mu R}j(\mu s)/R,
\qquad j(x)=\sinh(x)/x,\quad j(0)=1.
$$

The Newton terms cancel at every exterior R. For scalar receiver charge q,

$$
\Delta F_{\rm in}=2Gm\epsilon d^2 q\,[q_bj(\mu b)-q_a j(\mu a)]\,
e^{-\mu R}(1+\mu R)/R^2 .
$$

The center samples $e^{-\mu s}/s$ instead. Even pure gravity gives $y=GE(1/a-1/b)/c^4$ for a central clock relative to the exterior. For 1 kJ, $y=2.75\times10^{-41}$. With $d=10^{-6}$, $m=90.7$ mg, $q=q_b=.29$, $R=.9$ m, the modeled force changes in newtons are

|Removed energy slope|Massless scalar|Inverse range 2/m|
|---|---:|---:|
|.29|0|+2.98 × 10⁻⁴³|
|1|−3.42 × 10⁻⁴¹|−1.58 × 10⁻⁴¹|

A slope of 1 is a chosen contrast, for example an electronic energy idealization. These are not measured vertices. At zero inverse range the composition contrast measures a difference in derivatives with respect to the field, consistent with unchanged total energy at the operating field. A universal long-range scalar with equal slopes can remain indistinguishable from a shift in G.

The [spherical vacuum result in GR](https://arxiv.org/abs/1304.3253) assumes a vacuum exterior and fixed total mass. Scalar stress or an external holding system can invalidate that premise. In the flat stationary limit $\partial_i T^{ij}=0$ implies $\int T^{kj}d^3x=0$ by integrating $\partial_i(x^k T^{ij})$ over an isolated system. Confining stresses matter when counting radiation. Only a complete cell with stresses localized on a small scale may be represented by its rest energy alone here. Extended changed stresses need a new calculation of the interior lapse. At each endpoint include all stored heat, recoil energy, actuator work and gravitational binding. In transit momentum resides also in radiation and supports. If any energy escapes, include that shell and its retardation before claiming a null. Switching work against the weak field modifies the source distribution at higher order in G for a reversible cycle. Scalar radiation, geometry errors and ordinary heat transfer must be controlled to seek the quoted tiny difference. Nothing here demonstrates such control.

## Mechanical comparison with a withheld force

Instead move six uniform spheres of mass 10 kg and radius .05 m along opposite Cartesian axes between the two radii. Their center stays fixed, and the outer gravitational field changes by multipoles. Symmetric motion cancels gross linear and angular impulses in the ideal model. The increase in mutual Newton energy is $G(10\,{\rm kg})^2(12/\sqrt2+3/2)(1/a-1/b)=2.22\times10^{-7}$ J. This must come from the drive. Supports also exchange potentially much larger strain, heat and kinetic energy. Vertical lifts can cancel each other's net work in a uniform field yet still load the frame.

Write $K_s(X)$ for the mean of the six inverse distances to their centers and $D(X)=K_b(X)-K_a(X)$. Outside the spheres this is exact for Newton gravity. For the scalar multiply the corresponding mean Yukawa kernel by $3(x\cosh x-\sinh x)/x^3$, $x=.05\,\mu$, from integrating shells. Take $B=D(P)-D(0)$ with P on the body diagonal at .90 m. Put $J_j(R)=-\partial_R D(R\hat n_j)$ along the axis, face diagonal and body diagonal respectively. The Newton transfer is

$$
\phi=G M m_{\rm Rb} T B/\hbar,\qquad
\Delta F_{j}(R)=\frac{\phi\hbar m}{m_{\rm Rb}T}\frac{J_j(R)}{B}.
$$

The second equation needs no G or total source mass M, conditional on known **relative** masses, geometry and common matter action. For a 0.10 s held 87Rb arm pair this would give 1.824 rad, $y=1.48\times10^{-25}$ and a reciprocal 430 THz excitation work difference $4.23\times10^{-44}$ J. [Rb isotope mass](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl?ele=Rb) and [CODATA](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf) supply the scales. The modeled fractional shift is far below the [2026 Lu clock comparison](https://doi.org/10.1038/s41586-026-11072-8). A large computed phase does not establish feasible 90 cm trapped coherence. A 1.36 nm source-correlated vertical change in Earth's field or a differential trap frequency change of 2.90 Hz over the hold could mimic the phase. [Overstreet et al.](https://doi.org/10.1126/science.abl7152) already measured an interferometric gravitational phase from a laboratory mass.

|R|Axis fN|Face diagonal fN|Body diagonal fN|Weighted mean fN|
|---|---:|---:|---:|---:|
|.90 m|16.003|−4.469|−9.078|.19494|
|1.20 m|2.766|−.750|−1.697|.01097|

Use weights $(2/7,16/35,9/35)$ by symmetry, corresponding to [degree-seven Lebedev quadrature](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.lebedev_rule.html). The projections of the six axes have all odd moments zero and weighted moments $1/3,1/5,1/7$ in degrees 2,4,6. Thus the angular average cancels the exterior Newton terms through degree seven. The degree-eight moment $37/315$ differs from $1/9$. The table includes the remainder exactly. Real spheres with unmatched masses would need more orientations. At .90 m an equal charge .29, inverse range 2/m scalar adds only $1.64\times10^{-27}$ N before phase normalization. Moving about $6.53\times10^{-14}$ of the angular weight from the body diagonal to the axis mimics that excess. Testing the same bias at the second radius helps, but independent gains defeat this test.

## A shorter experimental route

Exploratory after the long-arm estimate. Use a vertical Cs lattice at x=.060 m, y=0, z=.380 m from the source center with a clear optical line past the upper sphere. The geometric clearance is only 10 mm, excluding beam envelope and mechanics. Sample $B_*=D(z-\Delta z/2)-D(z+\Delta z/2)$ at $\Delta z=35$ µm. Choose phase sign so positive phase means increased inward acceleration. Replace B by $B_*$ and Rb by Cs above. Hold for .10 s and read phase from complementary output populations with reversed analyzer phase. Nominal inputs give $2.595\times10^{-4}$ rad or **35.43 nm/s²** in the source difference. Compare [Panda et al., equations 1–4](https://arxiv.org/abs/2310.01344) who measured a different source with combined accuracy 6.2 nm/s². Their reported empirical contrast law with a six-recoil lattice gives .420 here. At ideal midfringe with independent equal counts in both configurations, the difference has error $2/(C\sqrt{N_{\rm total}})$. Five noise units require roughly $8.43\times10^9$ detected atoms. The ratio to their published accuracy is a scale comparison only. A 1% error in the modeled source response follows locally from a 0.74 mm height or 0.39 mm lateral error. Hold time, effective lattice separation and source-synchronous tilt and light shifts need separate calibration.

Interleave source settings randomly in settled blocks. Use two interrogation durations to remove constant launch phases, calibrate reflected and incident optical momentum, verify closure of motional branches, repeat at several lattice powers and reverse the source relative to the lab. Check a dummy drive with no mass redistribution. Thermal expansion, tilt and source reaction on the optics can track the switching exactly. Account for the supporting platform's acceleration and effective mass. Lock the phase prediction first and compare the radial force on a separate probe against an independently characterized reference. A differential balance must subtract the modeled force on its other arm. The table gives single-probe values. For orientation, [Fuchs et al.](https://arxiv.org/abs/2303.03545) reported sub-fN force noise per square-root hertz on a different resonant platform at 26.7 Hz. That performance cannot be assigned to slow translations of 60 kg. The first force target would require combined error under 3.2 fN for five noise units. No new coupling is within demonstrated reach here.

Subtracting the scalar contribution that the Cs calibration itself absorbs leaves only $1.24\times10^{-27}$ N on axis at .90 m for equal .29 charges. Matched support motion that produces the same Newtonian field as the intended masses would pass both phase and force. Vary material at fixed mass profile, survey moving hardware and test the angular and radial predictions separately. These expressions use externally supplied lengths and elapsed times, calibrated quantum action and weak-field propagation. A fundamental metric giving the same records is allowed. The intervals certify arithmetic at nominal values, without apparatus uncertainty.
