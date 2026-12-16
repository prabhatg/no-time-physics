# Does the interacting normalization reverse the width decision?

**Certified finite model.** At μ=.5 the shallow inverse residue increases from .20450 to .23232. With the previous local decay vertex, the estimated width falls from 1.164% to 1.0245% of the rest gap. This still misses the 1% target, but a 1.20% reduction of the decay amplitude would reverse the decision. On 6×14 the result already passes by a narrow margin. A separate continuum elastic calculation gives an inverse residue between .225945 and .226089 through first order at upper invariant mass squared 20. These are different reductions. None bounds all radiative corrections to the physical complex pole.

[Forecast](plan.md) · [Crossed box](box.py) · [Response](response.py) · [Primary data](r10.log) · [Coarse](r6.log) · [Fine](r14.log) · [Continuum sensitivity](elastic.py) · [Renormalization test](counter.log) · [Lean](Cross.lean) · [Exact algebra](algebra.py)

## What is held fixed?

Inherit the [LAW-0206 Dirac action](../../LAW-0206/pair/README.md), with unit charged rest mass, c=ℏ=1, four-dimensional signature (+−−−), two Stückelberg vectors of masses μ and 1 with amplitudes e and e/4, and a local unit pseudoscalar coupling to the neutral auxiliary field. Write q=e²=16π²/z₀=.499698104… and use a multiplier s on q. The main choice is s=1 and the control s=1/2. No moving calibration. Time, wave vectors, angular frame, masses and charge are external. No observation of an event clock enters the calculation.

Use the same two-pole line 1/(Q+μ²)+1/[16(Q+1)] in the one-loop subtracted pseudoscalar production amplitude, on-shell fermion mass and field subtraction, and projected singlet exchange. Lorentz-invariant subtraction cancels the shift of the one-body pole at every momentum. The two signed denominators and internal Dirac numerators retain both frequency signs. The original full-spin singlet projection is reduced to radial and angular orbits. The primary grid is 10 radii to two with 26 directions per radius. The one-body threshold remains T=√(4+P²). Recoil enters the two separate spacelike virtualities of the exchanged vectors, pole energies and the new crossed integral.

The reused [Born and polarization matrices](pair.py) include QG(Q)²Π(Q), including interference of the two modes. The [Pauli term](pauli.py) uses the spatially rotated equal-radius matrix of the LAW-0206 exploratory test. Its different-radius continuation remains zero. The forward cell has finite mass and uses the point rule. Compare three fourth-order kernels, with no crossed correction (off), the constant threshold kernel (contact), or the damped extension (soft). Each keeps the polarization insertion and Pauli term. The primary test uses the contact form and original shell-averaged production matching (rad). The second-order angular and motion constraint (ward) is a consistency control.

## A crossed diagram derived before the off-shell extension

**Analytical reduction, exact spin numerator and certified threshold coefficient.** At zero transfer and charged threshold in Feynman gauge set p=(1,0,0,0), k the exchanged four-momentum and R=p−k. The crossed diagram gives equal internal denominators (R²−1+i0)² with opposite fermionic momentum arrows. In the convention where opposite charges have tree potential −qG, the crossed potential is the positive q² Wick integral of the singlet numerator. In unit-norm rest spinors this is

    U_ji=[γʲ(slash R+1)γⁱ]_upper,
    V_ji=−[γʲ(−slash R+1)γⁱ]_lower,
    N=Σ_ij η_ii η_jj tr(U_ji V_ji)/2.

The minus in V comes from the lower block of γ⁰. The singlet maps the two spin bases by the rest pseudoscalar, contracting the two matrices in that order. At k=0 the two time components give −4. Feynman-combine the repeated fermion denominator with weight t and the vector denominators with weights x and 1−t−x. Shift k=l+tp. The exact [matrix check](algebra.log) gives

    N=2l²+4(t+1)l⁰+2t²+4t−4,
    Δ=t²+x a²+(1−t−x)b².

The odd term integrates to zero. Wick rotation gives the weights 1/Δ² for the constant numerator and −2/Δ for each l² after the Feynman factor six. Integrate over x from 0 to 1−t. With A=t²+(1−t)a² and B=t²+(1−t)b² the result is

    C(a,b)=q²/(16π²) ∫₀¹ t [(2t²+4t−4)(1−t)/(AB)−4 log(A/B)/(a²−b²)]dt.

Use (1−t)/A for the divided logarithm when a=b. No static approximation was made to the internal fermion propagators. The crossed charged denominators have no direct positive-pair ladder pinch. The ordinary ladder iteration is already generated in the finite two-body resolvent. The coefficient C=C(μ,μ)+C(μ,1)/8+C(1,1)/256 is −.008320276 at μ=.5 and −.036613035 at μ=.25 ([intervals](box.log)). The intermediate choice is gauge dependent and is only one diagram.

Use C ffᵀ/2, with f the free projected pseudoscalar source, as a constant threshold interaction. At rest f_i=√(2w_i) in terms of orbit weight w_i. For the soft trial divide each leg by 1+r_i². Both agree with the spin-singlet threshold coefficient. The boost dependence of f makes the same-radius squared-energy insertion invariant. This is a chosen extension away from threshold. The deep state probes an especially long extrapolation. Neither the full crossed momentum kernel nor all required fourth-order diagrams have been calculated.

## Differentiating the interacting pole

For H=D+sV+s²W and source g=f+s g₁+s²g₂ use the same signed resolvent as for binding,

    B(P,E)=Σ_{z=±E} gᵀ(H−z)⁻¹g,
    d=∂B/∂E²=(‖y₊‖²−‖y₋‖²)/(2E),  y±=(H∓E)⁻¹g.
    d=2uᵀHu,  u=(H²−E²)⁻¹g.

This d is the positive inverse residue magnitude on the real branch with unit bare Yukawa coupling. In the last equality H is symmetric. Each pole is verified by interval signs with positive-definiteness tests and the derivative is independently recalculated using the squared block at the root midpoint. For every case fix one cost c=B(0,m) at each rest mass 1.50 or 1.99. Solve B(P,E)=c. The moving residue score is d_rest/d_moving and the gap score is (T−E)/(T−√(m²+P²)).

For the perturbative derivative use y=(D−z)⁻¹f. At first order B₁=yᵀ(2g₁−Vy). At second order

    B₂=(g₁−Vy)ᵀ(D−z)⁻¹(g₁−Vy)+yᵀ(2g₂−Wy).

Sum over both signs and differentiate at the rest target. In motion include the shift X₂=(B₂,rest−B₂,moving)/B₀′ in the derivative B₂′+X₂ B₀″. The first-order matched amplitudes make X₁ vanish. The free and first-order coefficients agree within 10⁻²², including all ten original angular shell matrices at each of P=1,2,3. At fourth order the trace still fails, with moving-minus-rest differences at P=8 of −.00344735 and −.02102089. The ward test deliberately imposes the missing block and angular source terms. The fourth-order variation then agrees by construction.

| Rest setting, μ=.5 | d free | d after first order | d after second order | d iterated | Width / gap |
|---|---:|---:|---:|---:|---:|
| Shallow, 6×14 | .206885 | .234364 | .237672 | .238052 | .00999814 |
| Shallow, 10×26 | .204503 | .229130 | .232003 | .232322 | .01024477 |
| Shallow, 14×26 | .204708 | .228415 | .231166 | .231469 | .01028249 |

The 6×14 width pass appears only after iteration. The 10×26 shallow result is .01026643 without the crossed term and .01025769 in the soft extension. The 10×26 deep inverse is .0281041, giving a width/gap of .00014321. At μ=.25 the shallow and deep inverse residues are .255164 and .028642. Their width ratios are .011795 and .000269. Dropping the charge squared by half at μ=.5 gives shallow d=.217572 on 10×26 and Γ/gap=.002735. Numerical threshold crossings under these changes are conditional on the finite model.

| μ | P | Shallow d moving | Gap score − 1 | Residue score − 1 |
|---|---:|---:|---:|---:|
| .50 | 5 | .230190 | .020551 | .009260 |
| .50 | 6 | .229995 | .022413 | .010117 |
| .50 | 8 | .229758 | .024737 | .011157 |
| .25 | 5 | .249098 | .052291 | .024352 |
| .25 | 6 | .248502 | .057571 | .026807 |
| .25 | 8 | .247771 | .064094 | .029835 |

At P=8, μ=.5 the deep errors are .002582 and .000909. The shallow errors under the imposed correction are .002077 and .000930. All tested charge, deep and shallow rows remain in the three resolution logs. Exact boost covariance is neither a consequence of charge renormalization nor a verified property of the fourth-order projection.

## An independent continuum estimate of the elastic correction

**Certified sensitivity after the finite projection.** [Separate protocol](elastic.md) · [Implementation](elastic.py) · [Interval results](elastic.log). In a Lorentz-invariant spectral reduction with upper invariant mass squared U, write x=m², t the charged cut and β=√(1−4/t). The single elastic Dirac-pair contribution through one loop is

    d₀+δd=∫₄ᵁ t β [1+2 Re H(t)]/[8π²(t−x)²] dt.

H is the zero-transfer-subtracted on-shell pseudoscalar production correction of [LAW-0205](../../LAW-0205/pair/README.md), now using q and both vector poles. This is a separately regulated continuum elastic estimate. It is not to be added to the finite projected d, which already contains production and rescattering. At U=20 the free integral matches the continuous radius-two derivative. The correction omits the charged pair plus real vector cuts, which for μ=.5 open at 6.25 and 9 in t. It also omits the neutral two-vector cut and radiative corrections to the decay amplitude. Evaluating a real slope at x is not evaluation on the outgoing complex sheet.

For a vector of mass a let A=4/a²−1, L(v)=log(1+A v²)−log(1−v²). In the real production formula,

    Re H_a= q/(16π²) [2(1+β²)F(β)+4 I_a(0)],
    F(β)=PV ∫₀¹ L(v)/(v²−β²) dv.

Subtract L(β) before integration and split F=F₊+F₋−F₀, with

    F₊=∫₀ᴬ [atan√z/√z]/(1+zβ²) dz,
    F₋=∫₀¹ [atanh√z/√z]/(1−zβ²) dz,
    F₀=atanh(β)L(β)/β.

For example the divided difference of log(1+A v²) is the integral from zero to A of 1/[(1+z v²)(1+z β²)]. This directly gives F₊. The minus term follows by changing signs. F₊ decreases while F₋ and F₀ increase. The removable endpoint values at zero are 2√A atan√A−log(1+A), 2 log 2 and 0. At other endpoints the code evaluates the separated real dilogarithms and adds back the individual subtraction terms. The closed forms agree with the inherited combined evaluator at four test points per mode. Add the second mode at unit mass with weight 1/16.

The weight in β is 4β²/[π²(1−β²)(4−x(1−β²))²]. Hull each monotone component between interval endpoints, use Arb for the remaining factors and sum over 4096 cells to U=12 and 1024 more for each subsequent cutoff. A separate Acb integral verifies enclosure of the free term. The analytical dispersion relation and monotonicity are hypotheses for the interval computation, outside Lean.

| U | Shallow d free | δd at μ=.5 | δd at μ=.25 |
|---|---:|---:|---:|
| 12 | .194521 | [.021181,.021323] | [.033712,.033966] |
| 20 | .204684 | [.021261,.021405] | [.033575,.033830] |
| 36 | .214186 | [.020994,.021139] | [.032996,.033253] |

All six shallow free-plus-elastic values are below the d required by the unit-coupling width at their respective μ. The free asymptotic density gives a logarithmic sensitivity d₀∼log U/(8π²). A mass subtraction fixes the value of the inverse and leaves this derivative free unless a wavefunction condition is imposed.

## What changes the observable?

**Certified conditional diagnostic.** For each mass and charge compute the same [two-vector triangle and identical-state factors](box.py) as LAW-0206. With J=Γ_unit/(2−m), the leading width score is J/d₀. The new diagnostic J/d uses the interacting residue but an uncorrected decay vertex. In perturbation theory this includes selected relative order-q corrections and higher, without the vertex correction at the same order. It is a test of sensitivity. It neither refutes the old leading positive-spectrum floor nor certifies a physical violation. The shallow critical d is .238007947 at μ=.5 and .300965576 at μ=.25. At μ=.5 and P=8 the soft versus constant crossed continuation changes the gap error from .024737 to .016639. The crossing of the width gate on the coarsest grid is not stable.

Rescaling the neutral interpolating field multiplies the inverse derivative and the squared decay amplitude by the same factor. Their ratio is unchanged. Adding a genuine kinetic contact Z(x−m²) to the response raises d by Z without shifting the fitted rest pole. [Exploratory control](counter.md) chooses Z=1/(16π²) **after seeing the margin**. The 10×26 shallow μ=.5 width ratio becomes .00997293 and the 14×26 value remains .01000867. A 2% decrease in amplitude alone gives .00983907 on the primary grid. At μ=.25 neither control reaches 1%. A second mediator-current measurement, an independently calibrated residue, or a derived renormalization condition is necessary. No mass-dependent slope was used in the main study.

## Audit and replay

Run `bash replay.sh` with the parent requirements. [Lean](lean.log) checks integer implications of the positive contact, field normalization and shift. Z3 checks real inequalities and the field rescaling. SymPy checks the signed spin trace, partial fractions and Clifford algebra. These are limited algebraic claims. The scattering reduction and choice of continuation are analytical. The check of the elastic integral initially needed higher precision for its static normalization. Parallel replay removes a duplicated module banner in the second primary shard. All numerical data remain in the comparison.

[Primary](r10.log), [coarse](r6.log) and [fine](r14.log) real values use paired outward integer endpoints in 10⁻⁹ ticks. Rows start with radial count, angular count and reciprocal light mass. Rest rows add crossed rule, source rule, mass in hundredths and reciprocal s, followed by cost, d, d/d₀, width ratio, critical d minus d, fractional amplitude change to the gate and a pass flag. Coefficients give d₀, d₁, d₂ and the ratios with successive partial sums for s=1. Scores insert P before the rules and give moving pole energy, d, gap and residue errors, normalized integrated stress defect and pass flags. Motion rows give the s² coefficients of the squared pole shift and moving derivative difference. Trace and block rows concern the fourth-order invariant-matrix difference, with zero-based block index. The continuum log gives reciprocal light mass, U, mass tag and paired free, correction and summed derivatives. The [kinetic control](counter.log) gives n, reciprocal mass and the original, positive-slope, −2% and +2% vertex trials.

The gauge choice, missing momentum-dependent crossed kernel, incomplete two-loop vertices, noninclusive charged cuts, real-axis approximation, external regulator and free contact normalization all limit the physical conclusion. Neither the integrated stress defect nor the shell test establishes the transverse finite-wave stress tensor.
