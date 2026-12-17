# A pressure test for walls in a three-dimensional box

[Plan](plan.md) · [Primary runs](data.log) · [Extension](extension.md) · [Further runs](extra.log) · [Equations](lattice.cpp) · [Lean](Stress.lean) · [Checks](check.log)

With **zero bias**, a planar pair persists and a spherical droplet loses all negative sites by z=20. Negative sites later reappear. With **scaled bias**, the momentum of a corrugated pair follows the signed vacuum pressure difference at early times. A separate twist control gives an energy floor. The actual calibrated tree action does not admit that twist. These preparations test mechanisms independently of the primordial seed ensemble.

## A pressure prediction with no fitted curvature radius

Retain the [LAW-0256 dimensionless conventions](../../LAW-0256/pressure.md) with z=mI t, X=mI x, y=φ/v₀ and p=∂z y. Set expansion and decay to zero over 50 inverse masses. Vary the [seventh-order bias](../../LAW-0256/walls/README.md) of the late even approximation,

    U=(1−y⁴)²+δ(1−8y⁷+7y⁸)/16,
    ∂z p=Δy−U′/32.

For δ≥0 the positive minimum at 1 has zero potential. The negative minimum at −s is shifted. Its stationarity equation is 1−s+s²−(1+7δ/16)s³=0 with strictly negative derivative for s≥0. Let d=U(−s). The [interval calculation](check.py) gives d=.134554948518 at δ=.15. Using δ directly overestimates the impulse by more than 11%.

Define normal momentum density j=−32p yₓ and diagonal stress Sₓ=16(p²+yₓ²−|∇⊥y|²)−U. The field equation gives

    ∂z j + ∂x Sₓ + div⊥(32 yₓ ∇⊥ y)=0.

Average over a periodic transverse slice and integrate from x=0 to 30. For a negative slab centered on zero, the right-wall momentum per transverse area J should follow J′≈−d as long as the central and outer sections remain at rest near their respective minima. This holds even if the interface has transverse curvature. The incoming bulk stress can independently falsify this approximation. For a static planar wall use yₓ=(1−y⁴)/4 to obtain dimensionless tension 12.8 and w=−2/3. The stress contrast (Sₓ−(Sᵧ+S_z)/2)/ρ is one, where the third axis is spatial.

## Survival and a topological control

Use a box of side 60 in each direction. The primary pair has interfaces at x=±15. The droplet has radius 14. Both are periodic. For the twisted control require y(x+60)=−y(x) and center the surface at x=3 cos(2πX₂/60) cos(2πX₃/60). Start from zero velocity and sample the static kink profile equation above on the signed coordinate. For δ>0 simply rescale its values to the shifted minima. This initial shape need not be stationary. In the extension the two periodic interfaces are at x=±(15+3 cos(2πX₂/60) cos(2πX₃/60)). The periodic wave is y=.15 sin(2πx/60).

In the even δ=0 continuum theory, every twisted line through a regular field costs at least 12 in integrated energy. If the maximum magnitude is below b=.84 the potential alone gives ≥60(1−b⁴)². Otherwise start a period where y reaches b or −b. Antiperiodicity and continuity provide the opposite endpoint. If the entire field on the initial period were above b in magnitude, its continuous twisted extension would have to cross zero, a contradiction. On a subinterval between opposite levels the identity 16yₓ²+(1−y⁴)²≥8|yₓ(1−y⁴)| gives ≥16(b−b⁵/5) by integrating y−y⁵/5. The energy density is periodic, so averaging lines yields the same bound per transverse area. This is a boundary-sector floor compatible with broad profiles as well as localized walls. It is not a proof of localization. On the numerical meshes all twisted rows have a crossing and max magnitude ≥.84 at every integer sample. Direct integrated energy per area exceeds 13.1. The [parent discrete correction](../../LAW-0256/walls/README.md) weakens the continuum floor on a mesh.

A nonzero bias gives U(−y)−U(y)=δ y⁷. Even at δ=0 the full calibration contains a small odd term inside the squared potential. The sign twist therefore tests an alternative exactly symmetric theory. It provides no unavoidable lower bound in the calibrated periodic system.

## Numerical outcomes

| Case | 48³ | 72³ | Readout |
|---|---:|---:|---|
| Static periodic slab | .5 | .5 | negative fraction at 40 |
| Scaled periodic slab | .20833 | .22222 | negative fraction at 40 |
| Scaled periodic slab | −2.68687 | −2.69017 | J at 20 |
| Scaled corrugated pair | −2.68479 | −2.68995 | J at 20 |
| Scaled corrugated pair | .22598 | .22655 | negative fraction at 40 |
| Twisted surface | 13.1128 | 13.1152 | minimum energy times side |
| Sphere, smaller step | .01288 | .01575 | negative fraction at 40 |

The four early scaled impulses differ by <.24% from −20d. At z=50 the biased slab has no negative sites and positive normal stress at the inner section. The simple impulse estimate has failed by then. With δ=.015 on 48³, J=−.29546 at 20 vs −.29659 predicted. The wave and the unbiased slab begin with exactly two units of projected sign area and half the volume negative. The wave has no site below −.8 at launch and w≈−.999, whereas the slab starts near −2/3. A two-sign statistic alone thus fails as a pressure reading.

The spherical primary runs **failed** the .001 energy drift gate (.00177 and .00208). Halving the step gives .000096 and .000268. At both steps and both resolutions the negative fraction falls to zero at 20 and later becomes positive. The projected link area at 40 on the finer time step differs by ~18% across meshes. Final w at 50 is −.258 and −.490 there. Do not identify the rebound as a stable lump or infer a density of cosmological walls. All mesh comparisons here are deterministic. The control set spans different shapes, not a random sample of a network.

## Bias scale and BBN

In an ideal isolated planar model with constant pressure d, a=d/12.8 and an initially resting wall travels a z²/(√(1+a²z²)+1). The **candidate** δ=10⁻²¹ gives only 9.77×10⁻²⁰ inverse masses by 50. The scaled tests establish a pressure mechanism but do not resolve motion at the candidate bias. Only under scaling assumptions would a surviving unbiased network approach domination near .87 MeV, or a gap ≳5.29×10⁻²² in plateau units potentially clear the 10 MeV benchmark [as derived previously](../../LAW-0256/walls/README.md). Expansion, particle friction, full initial conditions, quantum stability and actual annihilation through BBN remain open. Neither duration nor length emerges here. Both are metric inputs. A metric twin survives.

## Reproducibility

Fourth-order centered periodic space, ghost parity in x and a fourth-order symmetric splitting step 1/sub. Use h=60/n. Energy includes the signed gradient form −16 mean(y Δy) by axis. Flux estimates use a fourth-order first difference at the nearest sampled central and outer sections. Output every five units. Columns E,w,normalStressContrast,J,force give mean energy, pressure ratio, normalized stress difference, right-half momentum per area and normal stress difference. neg and deep measure fractions y<0 and y<−.8. area1 counts unlike sign links on three axes divided by n², an orientation-weighted area proxy. rowCross and rowSpan count x-row fractions with a sign transition and peak |y|≥.84, respectively. U,K,X,Y,Z give average potential, kinetic and three gradient energies. The last five entries are relative energy drift, minimum crossing and span fractions, minimum E times side, and the maximum h max|y|² max|Δlink y|/2 over integer samples.

Thirteen Lean proofs cover local algebra and the two lower-bound cases. Integration, continuity and the boundary conditions are analytical inputs. Five UNSAT tests and three SAT witnesses cover reduced polynomials. Arb at 128 and 192 bits encloses the negative vacuum by bisection and checks selected gates with ±10⁻⁸ absolute stresses on printed data. No PDE enclosure or empirical likelihood. Run bash replay.sh or bash replay.sh --skip-lean.
