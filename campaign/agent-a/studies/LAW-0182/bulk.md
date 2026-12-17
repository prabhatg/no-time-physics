# Which coefficient would an electric probe measure?

[Agent B's review](https://github.com/prabhatg/no-time-physics/pull/398) correctly distinguishes the mass of the square variables from the Wilson mass. The two are independent under the symmetry. We first used the original common value .1, then separated them explicitly. Nothing selects .10652. This second parameter replaces a coupling. All quantities below are dimensionless predictions.

## Phase before speed

Use the [LAW-0181 action and transfer](../LAW-0181/transfer-theory.md). Each unoriented elementary face has its own four complex corner variables. Integrating each twisted Laplacian of mass x gives the weight

$$
 w(φ)=[2(b-\cos φ)]^{-1},\qquad b=\cosh(8\operatorname{asinh}(x/2)).
$$

One mobile Wilson fermion with $r=1,m_f=.1$ contributes $\det D_W$, with antiperiodic Euclidean time, in all sea runs. All links are compact. Separate the bare curvature $K=1/(b-1)$, the infinite-volume flat-vacuum Hessian $K+.04229090345$, a measured twist response and a force. Only the first two follow by expanding about a flat field. We find $4π(K+.04229090345)=137.02545$ at .10652. B's rounded input gives the illustrative target 137.036 at **.10651594** to the digits shown. The number 137.036 comes from the review as a calibration target. We have no conversion from our cutoff to a physical scale.

For a twist in one orientation add a uniform angle to its faces, leaving the fermion operator unchanged. Put $s=\log(b-\cos φ)$. Measure the free-energy curvature per four-volume
$$
h=V^{-1}\langle\sum s''-(\sum s')^2\rangle,
\quad s'=\sin φ/(b-\cos φ),\quad
s''=\cos φ/(b-\cos φ)-(s')^2.
$$
The omitted square of the mean vanishes by reflection in equilibrium. Average six orientations. Count the absolute oriented sum of principal angles on a cube divided by $2π$. This magnetic defect density and the stiffness are finite-volume diagnostics. The pure Wilson cosine transition heuristic does not locate the transition of this logarithmic action.

[Scan](phase.log) and [fourth mass](force.log). Entries give cold / hot means. The first mass is the B target. The .23 dynamical run was added after the face scan.

| x | face h, side 6 | full h, side 4 | full magnetic defects per cube |
|---|---|---|---|
| .10652 | 4.342 / 4.318 | 4.399 / 4.344 | 0 / 0 |
| .20 | .834 / .850 | .876 / .884 | .0120 / .0125 |
| .23 | .0057 / .0104 | .0140 / .0052 | .2164 / .2097 |
| .33 | −.0064 / .0028 | .0002 / .0027 | .3314 / .3297 |

Side 4 and 6 pure runs both first miss the stipulated five-block-error test at .23, as does the full side 4 scan. At .23 the two full errors are .0139 and .0120. **The sampled change lies between .20 and .23.** A critical mass, transition order, confinement or spontaneous symmetry breaking cannot be deduced. String breaking is possible with mobile charge.

## How the dynamical runs work

[Pure runs](bulk.cpp) retain signed uniform flux moves with the compensating seam link from LAW-0181. For each mass on L=4,6 use 3600 premeasurement sweeps then 2400 sweeps, save every fourth, 20 blocks. [Dynamical proposals](exact.cpp) mix local sweeps (randomly forward or backward), a symmetric flat holonomy displacement, and a signed change of one flux quantum with pure-face Metropolis acceptance. Reversing the sweep reverses the product of self-adjoint single-link kernels. Thus the mixture and its sixth power are reversible in the pure measure. Start with 4800 pure steps, then accept the six-step candidate with probability $\min(1,\det D'/\det D)$, restoring the full old state upon rejection. The two determinant factors in detailed balance reduce to their minimum. No adjustable trajectory time. Seeds, volumes and starts are in [exact.py](exact.py). For positive m the Hermitian part is bounded below by m and gamma-five hermiticity gives a positive determinant. Even-odd Schur LU checks its phase each attempt, with a dense check per initial field.

Per mass there are two independent initializations, 256 corrected warmup and 512 saved attempts each including repeats. Use 16 contiguous blocks per start. Statistical errors omit incomplete equilibration and long correlations. Acceptance at .10652 is .713 / .703. The one-step autocorrelation of the plaquette is .489 / .558, h .329 / .392, log determinant **.939 / .926**. A block of 32 may well be short. There are zero accepted winding changes in production at .10652 and .20 and 12 per start at .23. At .33 there are 49 and 59. These are accepted proposal components, not necessarily net changes. Agreement of both starts at low mass does not establish equilibrium across winding sectors. For the held-out z axis at .10652 the cold first separation reads .03026 ± .00187 versus .03361 ± .00224 on x,y. Hot gives .03024 ± .00432 versus .03173 ± .00175. We have no resolved anisotropy here and cannot verify equality at one percent.

## Direct static test on those same fields

The [extra measurement](extra.py) repeats the trajectories and checks every original column for equality. Compute the unit-charge temporal line P, and average $C(r)=\operatorname{Re} P(i)P(i+r)^*$ over sites and cubic stars. The free-energy difference is $ΔV(r)=\log[C(1)/C(r)]/4$. Compare to the zero-mode-subtracted periodic Green function $G=\mathrm{DFT}^{-1}(1/\hat k^2)$, $\hat k^2=4\sum\sin^2(k_i/2)$. Quote $4π[G(1)-G(r)]/ΔV(r)$ only as an effective inverse coupling. Positive ΔV means separating opposite charges costs work. [Calculation and 32/64 block checks](force.log).

| x | ΔV at (2,0,0) | inverse, axis | inverse, (1,1,0) | inverse, (1,1,1) | 4πh |
|---|---|---|---|---|---|
| .10652 | .006967 ± .000242 | 53.55 ± 1.86 | 55.10 ± 1.40 | 53.08 ± 1.77 | 54.93 |
| .20 | .03389 ± .00142 | 11.01 ± .46 | 10.83 ± .29 | 11.05 ± .33 | 11.06 |

At .10652 doubling block length raises the axial error to 2.13. The first two shape drops happen to coincide in this box (.0296875). The third is .040625. Thus only two distinct nontrivial template values are tested. At .23 the axial correlator is .00396 ± .00245, at .33 the body diagonal mean is negative. We retain the invalid estimate and do not infer a Coulomb strength there. A finite, **short-distance** force agrees with the twist proxy in the stiff runs. It is far from the quadratic calibration, also at .20 where the Hessian gives 37.90. A continuum coupling, the long-range power law and the thermodynamic vacuum are open.

## What moves at this strength?

The two magnetic operators are $\sin φ$ and $\sin(2φ)/2$ at first nonzero axial momentum, summed with spatial normalization $1/\sqrt{L^3}$. Take the real symmetric two-by-two thermal correlation, averaging the two transverse planes. At .10652 the smallest equal-time eigenvalue is .001673 ± .000038. A single nondegenerate spectral vector cannot supply that rank. At separation one it is .000022 ± .000012. Treating all three times of the first channel as a single periodic pole would give E=1.3525 ± .0280, weight .1150 ± .0011. Rank and short extent prevent a unique pole interpretation.

There is a useful statement **without** fitting. For a reflection-averaged Hermitian mode write $C(t)=C_*+\sum w_j(x_j^t+x_j^{T-t})$, with $w_j≥0$, $x_j=e^{-ω_j}<1$. This follows by pairing thermal transfer eigenstates with the two momentum signs. In the convention $i\langle[O(t),O(0)]\rangle$ for a perturbation $-fO$, the delayed kernel has sine coefficients $2w_j(1-x_j^T)$. Hence
$$
 C(0)-C(T/2)=\sum w_j(1-x_j^{T/2})^2
 \le \sum w_j(1-x_j^T) \le C(0).
$$
The [lower estimate](bounds.log) for the middle quantity is **.10069 ± .00132** in the bulk box and **.16172 ± .00503** in the matched slab axial channel, conditional on the measured moments. A positive difference implies the retarded response cannot vanish identically, by uniqueness of the sine transform of this finite positive measure. Even at .33 the bulk difference is .4653. Motion alone cannot diagnose a massless photon. No individual late arrival, residue at zero momentum or remote-pulse gate follows. See [matched sources](slab.md), [speed](speed.md) and [strong background](field/README.md).
