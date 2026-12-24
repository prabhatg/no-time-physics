# Two laboratory tests and a control

These are proposed analogue experiments. No hardware run, instrument sensitivity or cost has been verified. A successful measurement would establish a mechanism in built apparatus. There is no surviving claim that a lab can detect spacetime recoil at this amplitude.

## 1 · Release the frame

Suspending a conventional #979 circuit on a bearing is insufficient. The actuator must actually couple the measured quadrature to the frame. Use a planar isotropic oscillator with displacement $\mathbf Q$ and four radial elastic elements whose axes have angles $\theta_i+X_i$. Couple adjacent axes with torsion springs. Approximate each potential by a calibrated quartic in the projected displacement $\mathbf Q\cdot n_i$ using flexures or shaped cams. Measure linear leakage, extra harmonics, internal friction and off-axis loads before release. An active emulator is acceptable only if its angular impulse, controller power and support reaction are measured independently. A powered feedback result tests its transfer function.

In the [symmetric sector](nodes.md) the mass is twice the unit mass and each node has one quarter of the total inertia. Use one mass unit 0.100 kg, length 20 mm and time 0.100 s, I=1, λ=.01. Then

- Set the free period to 0.300 s with the quartic disabled. This needs about 87.73 N/m for the 0.200 kg oscillator. Total angular inertia is $4.0\times10^{-5}$ kg m². A potential $k_4 d^4/4$ needs $k_4=250$ N/m³ per projected element. Neighbor torsion stiffness is 0.002 N m/rad. Measure actual inertias including bearings and moving mounts.
- Prepare maximum displacement at rest along $(\cos\alpha,-\sin\alpha)$, antipodal offsets equal and all frames at rest. Randomly interleave $+\pi/8,-\pi/8,0$, interaction off and frame clamped. Release without spin. Record all four encoders, overhead position, independent time reference, support torque, motor currents and temperature through one **precalibrated** period. No phase-based adjustment of the stop after launch.
- One angular momentum unit is $4.0\times10^{-4}$ kg m²/s. Predict ±$2.25\times10^{-6}$ N m s to first order or ±0.05625 rad/s in the mean. The continuous integration gives +0.563079 in impulse divided by λ at positive phase, versus +0.561581 for the fixed map. Use the continuous apparatus prediction. The center rotation costs about $6.33\times10^{-8}$ J, with a separate positive cost for relative motion. The field must supply the energy and the opposite angular momentum.
- Reversing the phase must reverse the impulse. At zero phase or zero coupling it vanishes. On clamping the impulse goes to the support. Rotate the entire rig and permute the encoder channels to detect anisotropy and sign errors. Independently calibrate with a known torque pulse and require an unresolved support impulse below $2\times10^{-7}$ N m s over the measurement window. This is a design target, corresponding to $0.67$ μN m mean torque.

Use $Y=(P_+-P_-)/(2\lambda)$ in dimensionless units, per randomized pair. With 32 independent pairs, planned per-pair SD ≤0.10, two-sided 5% Gaussian zero test threshold 0.03465, 90% separation 0.0573. The expected mean 0.563 is readily distinguishable **if** the noise and bias targets hold. Require the model residual to be within $1.96\,{\rm SE}$ plus the independently bounded systematic error and check torque closure separately. Do not infer the small difference between the discrete and continuous implementations at this resolution. Count every preparation, report failed releases, saturation, missing channels and unresolved pairs. Freeze quality cuts using calibration shots. Repeat analyses assigning missing impulses the limiting calibrated range, and call the result inconclusive if conclusions change. Budget estimate USD 3,000–9,000 with shared optics, electronics and shop access, excluding labor. First demonstrate passive quartic response and friction tolerances on one element.

## 2 · Test a rival with the same force law

Build a 32-cell mechanical or electronic chain with two coordinates per cell. Use the positive energy from [gravity.md](gravity.md), replacing dilation by the forward bond difference and using the adjoint for force. Scale the normalized gap to 100 Hz and $c/a=\Omega$. Verify both free spectra, static source-to-source response and dissipation independently. At mode 8 the dimensionless stiffness in mass-normalized longitudinal and internal coordinates, after absorbing the bond phase, is

$$
 \begin{pmatrix}2&-\sqrt2\\-\sqrt2&3\end{pmatrix}.
$$

The lower eigenvector is $(\sqrt2,1)/\sqrt3$ at 100 Hz, the upper is at 200 Hz. Drive a traveling spatial sinusoid at that mode, correcting the half-cell phase. The two calibrated force vectors $(\sqrt2,0)$ and $(-\sqrt2,2)$ have identical static self-response 1.5 and identical apparatus spectra. Only the second is orthogonal to the lower mode. Fit the complex pole residue of the **dilation** signal around 100 Hz. It is $4/3$ versus zero in the denominator $1-(f/100\,{\rm Hz})^2$ at fixed k. The spatial residue 2 in the report uses a different denominator. Subtract the measured smooth upper-mode background, keep its uncertainty and repeat with a reversed propagation direction. Record the upper peak as a positive control. Internal phase mismatch and nonproportional damping can fake leakage. Calibrate the eigenvector with a separate low-amplitude probe before revealing drive labels.

Normalize to the predicted bright response. With leakage below 0.05 and SD 0.10 per independent paired scan, 16 pairs give 90% Gaussian separation 0.081 before systematic error. A corrected dark response above 0.05 plus 1.96 SE challenges the reflected model. A missing bright pole challenges the primary model. Require unsaturated readout and a visible upper control or mark the pair unresolved. Estimate USD 800–3,000 for a programmable tabletop emulator with existing data acquisition. A device programmed to set r demonstrates the contrast. Testing an unknown material would require identifying both coordinates and the source independently.

## 3 · Is the shift actually a translation?

Before extrapolating the four-node experiment, add two spatial harmonics on eight cells. At zero offset use

$$
 y_j=\cos(\pi j/4+3\pi/16)+b\cos(3\pi j/4+\pi/16).
$$

Measure the clamped torque odd in b divided by $\lambda b$, i.e. $[\tau(b)-\tau(-b)]/(2\lambda b)$. Calibrate both generators at π/2. The sine generator predicts $\sqrt2$, the rigid grating predicts zero. To see why, the cubic term with three low harmonics and one high has no winding. Its torque is $(3d_1-d_3)\sin(3\alpha-\beta)$ with symbols $d_1,d_3$ at π/4 and 3π/4. The other odd term vanishes since $\alpha-3\beta=0$. A true translation has $d_3=3d_1$. [Replay](stage.log) checks b=.10, .04 and .01. This is an exploratory discriminator. Hold offsets fixed, measure both Fourier phases externally and monitor aliasing. A rival with adjustable frequency-dependent transduction can mimic the sine rule, so measure that transfer separately.
