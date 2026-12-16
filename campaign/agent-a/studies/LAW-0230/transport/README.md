# Does an invisible conversion stay invisible?

[Protocol](plan.md) · [Finite aperture](followup.md) · [Count follow-up](count-plan.md) · [Lean](Evolve.lean) · [Axioms](Evolve.log) · [Checks](evolve.py) · [Log](evolve.log)

**Independent challenge.** The [LAW-0229 crossing](../../LAW-0229/cones/README.md) has an exact continuation with the same total stress, even in curved spacetime, if the sectors exchange energy and momentum in a particular way. Separately conserved components split under expansion. Even without expansion, measuring initial stress everywhere misses higher angular moments that later enter the source. These are distinct conditional continuations of the same initial readings.

In units of the previous vacuum fluctuation benchmark take y=.7210138631, M=y(1/.685−1), D=9M/16, X=y+7M/32 and d=M/32. Just downstream of the two equal M/8 rises, compare

| Model | Dust rest density | Vacuum | Radiation energy |
|---|---:|---:|---:|
| Repaired | D | X | 0 |
| Alternative | D−4d | X+d | 3d |

Radiation pressure d cancels the additional vacuum pressure −d. At a common velocity, including in a boosted frame, total stress agrees. The expansions below use this uniform final state as new initial data, without solving the gravitational matching from a spatially finite crossing to a universe.

## Expansion and an exact local rival

Evolve a homogeneous patch at scale factor a≥1. With no further transfers, dust scales as a⁻³, radiation as a⁻⁴, vacuum stays constant. The differences alternative minus repaired are

    Δρ = d(a−1)²(a²+2a+3)/a⁴,       Δp = −d(1−a⁻⁴).

At a=2 the density split is +.872049% of the reference density and pressure differs by −.0097137 in the supplied units. Pressure leaves equality at first order, density at second. At a=1.01 the fractional density change is only .000006171. A common flat Friedmann law with no additional sectors would transfer the fractional split to H² at equal a. Neither a calibration of G nor equality of coordinate times follows.

**Adversarial alternative.** Take a reference solution with total stress D uᵘuᵛ+Xgᵘᵛ in signature +−−−, now allowing D,X,u to vary. Add d to vacuum, subtract 4d from dust and add an isotropic radiation stress 4d uᵘuᵛ−d gᵘᵛ. For any d between 0 and D/4 this changes no component. Set θ=∇·u, A=∇ᵤu and P=1−u⊗u♭. Choose the local evolution 3 u·∇d=−4θd. The additional divergences of the three stress tensors, listed as vectors in the same order, are

    ∇d,   −u (u·∇d)−4d A,   4d A−P∇d.

They sum to zero. Thus these source terms added to the original exchange implement the rival locally. The radiation feels no energy transfer in its rest frame. Spatial gradients require a compensating force for freely falling dust if the velocities are to remain equal. The construction holds while all components remain physical. It supplies a constitutive current, without a microscopic mechanism for enforcing it or a guarantee of stability. With the identical metric and initial data for gravity, any observable built solely from this total stress and its subsequent metric has zero information on the decomposition.

In the homogeneous example d(a)=d/a⁴, so the alternative dust density is D/a³−4d/a⁴, positive throughout expansion. Vacuum energy loss supplies the comoving mass increment 4d(1−1/a). The required mass changes by **2/9 of the original repaired mass** asymptotically, or 2/7 of the alternative's initial rest mass. A fixed particle number would require this much extra mass per comoving population. A fixed mass requires extra particles. A binding reservoir limited to 20% of D fails already at a=16. No nuclear or chemical binding model is inferred. With separately conserved particle number and fixed constituent masses this particular compensation fails. Photons can redshift adiabatically here. Dust creation entropy, storage of conversion records and any resetting work are absent.

For a separate composition meter, calibrate a Poisson mean of 4096 particles at a=1 in a tracked comoving cell with known efficiency. At a=2 the expected number ratio with fixed mass is 8/7 under compensation, 1 without exchange. Compare the count divided by 4096 with 15/14. The Poisson Chernoff bounds exp[−4096(t log(t/r)−t+r)] at t=15/14 are below .000037 and .000088 respectively. Information on r is 4096/r. A free relative efficiency, particle mass change or loss through the cell can spoil this comparison. The reference dust and alternative also have different absolute counts already at launch if their masses and detection efficiencies coincide. This gate isolates the *later change*.

## Hidden transport without expansion

Start on a flat slice of the uniform post-crossing region with all causal feeds for the test inside that region. Treat the background as fixed, neglecting metric feedback over the flight. Keep the alternative's dust and vacuum at rest. Let μ be photon direction cosine, k the calibrated spatial wave number and C=.8. Use a collisionless massless gas with common particle energy and azimuthal symmetry. Its angular energy density per solid angle at the start is

    3d [1 + C P₄(μ) cos(kx)]/(4π),     P₄=(35μ⁴−30μ²+3)/8.

It is positive. Exact polynomial moments vanish against μ⁰ through μ³ for the P₄ term. Thus **every initial stress component at every position** agrees with the repaired and homogeneous alternatives. The angular distribution itself is a distinct hidden record. Free transport replaces x by x−μΔt, solving the collisionless equation and conserving the stress locally. No spatially varying vacuum or mechanical forcing is required. Uniform initial radiation, C=0, instead remains hidden indefinitely in the flat idealization.

Write z=kΔt and j(z)=½∫₋₁¹ P₄(μ) cos(zμ)dμ. By differentiating sin z/z under the integral,

    j(z)=(105/z⁵−45/z³+1/z) sin z − (105/z⁴−10/z²) cos z,    j(0)=0.

At x=0 the energy and longitudinal pressure splits in units of 3d are Cj and −Cj″. Each transverse split is half their difference. Odd flux vanishes on that axis. At z=2π the density split is **.14874596 of the bath density** and the two principal pressure shifts are .0608421 and .0439519 of bath density. The density begins at C z⁴/945 while the pressure responds at second order. Reversing propagation leaves the even moments unchanged. Flipping the prepared modulation reverses their signs. A tightly scattering fluid could erase the fourth moment before flight, so this is a test of collisionless transport. No acoustic approximation equating pressure to a fixed fraction of the perturbed density was used. Arb evaluates the closed density expression. Direct SciPy integration checks it to 10⁻¹² absolute and supplies the pressure values.

## A separated record, its time and its length

After inspecting the five trial phases, choose z=2π and two equal cells centered at kx=0 and π with half-width w=π/6. In fresh independent repetitions sample one bath particle uniformly from their union and record which cell it occupies. The conditional signed mean is Cj(z) sin(w)/w. Record a missing label as zero with independent efficiency η=.8. These are 4096 attempted labels conditional on a sampled packet per trial. A separate trusted count of trials and equal cell acceptance are supplied. This compares two bath models. The no-bath reference lacks such a sample and needs a separately calibrated particle detector.

Since |j′|≤1/2 the detected mean remains above .1105777 within .01 in phase, versus zero in the homogeneous control. The threshold .0552889 gives one-sided error below .001911 under either model by Hoeffding. For fixed phase the per-attempt information on C is ηb²/(1−C²b²), b=j(z) sin(w)/w, about .02574. Unknown phase origin can erase this signal. With sign-dependent efficiencies even the null can copy the whole label law. For a target mean m choose efficiencies η±m, both admissible here. Z3 exhibits a rounded example. These are prospective bounds without observed data.

**Time.** Use a coasting clock at one center from the start tag to the read tag. Its flat interval count is proportional in expectation to Δt⁴. **Length.** Mark equal-time centers on the starting plane and a common earlier axial tag P with equal squared intervals U to each center. Let g be center separation. Use the [overlap inversion](../../LAW-0227/markers/README.md) for equal wings. For q=g²/U set v=2/(2+q+√(q²+4q)). The shared count divided by a wing count estimates j₀=v²[1+2(1−v)/(1+v)], decreasing with q. Thus separate records give z=πΔt/g under the half-period assignment. A common sampling density cancels. No external seconds or meters enter this ratio.

For k=1 use π as the evaluator unit, g=1, U=1 and Δt=2 in those units. With expected wing count λ each of the four counts has mean ≥λ/4. A Poisson union bound gives simultaneous relative tolerance ε=√(12 log(320)/λ) at .025 failure. The code propagates ε through fourth roots for time and the monotone inverse for the chord, including the shared denominator. At λ=10⁶ the phase error bound .10149 misses the gate. At 10⁹ it is .003171 and at 10¹² it is .000101. At 10⁹ the separate time and length fractional errors are below .00006579 and .00043868. Combining the calibration and sampling failure bounds gives <.02692 per hypothesis for one common geometry and reproducible labels. This calibrates the recorded interval. It cannot schedule an untagged arrival or bound independent drift between trials.

Flat sampling and propagation, inertial placement of the cells, their half-period relationship, modulation phase and redshift geometry remain inputs. A fundamental metric with identical records survives. The [Lean statements](Evolve.lean) check six algebraic consequences, and Z3 gives six exclusions and one witness. The tensor divergence, angular transform and statistical reasoning are analytical. A decisive next test would derive the required source currents from actual carriers and compare their optical depth with the collisionless readout.
