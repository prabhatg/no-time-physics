# How the common sample was used

[Protocol](protocol.md) · [Correlated challenge](challenge.md) · [Decimation follow-up](decimation.md) · [Samples](joint.dat.gz) · [Results](joint.log) · [Late times and strong pulses](decimate.log).

## Ensemble and perturbations

Use all 128 ordered-start and 128 random-start configurations at $W=2,L=6,T=12$, with the two conducting planes, no fermions on them, and all other choices of the [original study](../LAW-0182/slab.md). The target is x=.10652 for square matter and $m_f=.1$ for the mobile Wilson field. No fitted electric coefficient. One active layer. Let A be the three tangential link angles there and θ the phase through the slab. The three kinds of face angles are $A_i$, $-Δ_iθ-A_i$ and $Δ_i A_j-Δ_j A_i$. All tables average observables on the identical original fields. Perturbations change the probability weights. They are nearby states on the same sample, never independent ensembles.

The sampler includes the inverse square determinants. Multiply by the Wilson determinant once, then normalize. To change spatial hopping η multiply the three spatial Wilson terms by η including their diagonal parts, even in the missing normal direction. The diagonal is $1+3η+m_f$. Recompute the determinant and both dressed propagators. To change λ on temporal edges of square fields, use the exact change of the face action
$$
 S_λ=\log[2λ^2(b_λ-\cos φ)],\qquad
 b_λ=((x^2+1+λ)^2-1-λ^2)^2/(2λ^2)-1.
$$
An optional separate temporal gauge term is $J(1-\cos φ)$. The baseline has J=0. No independent photon term or four-dimensional square propagation existed in that baseline. Each reweighting changes one term at a time. Normalize and delete the same contiguous blocks from both members of a difference. The weight effective sizes are 246.4–255.9 of 256, maximum weight .00670. Neither stream changed global flux at the baseline. Sampling errors omit potential topology, size and thermal biases.

The first nonzero momentum is π/3. Use left/right **correlator** averages before extracting energies at rest, on signed axes and on signed diagonals. For stride r, form
$$
 E_r(t)=r^{-1}\operatorname{acosh}\{[C(t-r)+C(t+r)]/[2C(t)]\}.
$$
Under a positive image mixture $\cosh(rE_r)$ is a weighted mean of $\cosh(rE)$ with the same weights at the center for every r. Hence $\cosh(2E_2)-\cosh(2E_1)=2\operatorname{Var}(\cosh E)≥0$. Exact single poles are invariant. We test decimation of time records only. Spatial blocking, renormalization of the full action and the removal of the boundaries are separate tasks.

## Charged sea, neutral channel and screening

At W=2 the omitted normal hopping leaves a Dirac operator built from the two tangential spatial matrices and gamma-time. Conjugation with the product of those three matrices preserves D and flips gamma-five. Thus the local pseudoscalar disconnected trace vanishes. Gamma-five hermiticity gives the connected neutral correlator in the positive sign convention as the spatially summed Frobenius norm squared of the Wilson inverse blocks. Average over every origin, divide by 432. The observed early neutral gap exceeds twice the charged estimate by .64215 at t=2 and .38916 at t=3. Occupation of higher bands, different dressings and thermal images prevent a binding inference.

For a temporal seam phase h on the mobile fermion only, write
$$
 D(h)=D(0)+U\operatorname{diag}(e^{ish}-1)V^*,\quad K=V^*D(0)^{-1}U,\quad S=\operatorname{diag}(s),\quad s=±1.
$$
Only 144 spin components cross this seam, with antiperiodic sign included. The determinant ratio is $R(h)=\det[I+\operatorname{diag}(e^{ish}-1)K]$. Differentiating the determinant rather than its log on each field gives
$$
 R''(0)=\operatorname{tr}[(SK)^2]-\operatorname{tr}K+(i\operatorname{tr}SK)^2.
$$
Reflection of the charge makes the ensemble first derivative zero. The thermal susceptibility per interior site is $-(12/36)\langle R''(0)\rangle$. The first trial with only +h failed because single fields have a nonzero linear term. We corrected the difference to use both signs, retaining that term squared in the analytic formula. Direct full determinant trials on the first field of each start and zero links agree with the seam update. Symmetric .1 and .05 steps extrapolate to the derivative within $10^{-8}$ per field. The measured response is about .689 of its zero-link value. It includes mobile charges and the walls. It does not identify a longitudinal pole.

## Reflection and readout

For $v=u+i$ on the same layer put $d=θ_v-θ_u$, $M_L=\mathrm{tr}\,G(v,u)/4$ and $M_R=e^{-id} M_L$. Reflection exchanges the plates. In axial gauge it sends $θ→-θ$ and $A_i→A_i+Δ_iθ$. The interior operator is gauge conjugated. Thus an invariant tangential current is even and the odd through mode O=sin d has exactly zero mixed response with it in the symmetric trace. This does **not** force zero coupling to one wall's dressing. The two endpoints are exchanged. The independent physical reviewer found the identity
$$
 O\,\operatorname{Im}(M_L-M_R)=(1-\cos d)\,\operatorname{Re}(M_L+M_R).
$$
The measured $\langle O(t-h)\operatorname{Im}(M_L-M_R)(t)/2\rangle$ is .00164863 at h=0 and .00030628 at h=1. A rival takes $M_L=[a+b(1-\cos d)](1+e^{id})$, $M_R=M_L^*$ and uses only θ. Fix a,b by the two contact means (real symmetric endpoint and odd product). The fit gives .013887 and .003095. Across h=1…6 the largest residual is 2.57 errors for block length 16. A one-parameter fit to the odd contact alone misses h=1 by 4.19 errors. These are post hoc tests of one statistic. The two-parameter model does not reproduce all Wilson observables. The reviewer used the original inverse, and the [joint implementation](joint.py) recomputes the comparison.

For an ideal arm tag and two equal-length paths around a tangential face the relative phase is φ. The ideal balanced tag and port outcomes $s,t=±1$ have probabilities $(1+st\langle\cos φ\rangle)/4$. Discarding the tag suppresses the fringe, postselection costs half the trials, and relabeling by the tag keeps both complementary outcomes. This identity uses a prescribed rail, tag and analyzer. It measures the available phase on a dynamical ensemble. The [separate real-time Wilson experiment](../LAW-0182/charge/README.md) supplies the numerical losses of its own gated system.

## What can share the measure?

- **Gravity and vacuum.** Change square mass squared by .0001 on every retained face whose base site has y<3. The change of minus log Z is $-\log\langle e^{-ΔS}\rangle$. The local insertion is $∂S/∂x^2=2(x^2+2)[(x^2+2)^2-2]/(b-\cos φ)$. If the action is continued to curvature by $x^2→x^2+g\mathcal R$, the derivative is multiplied by the arbitrary g. Flat samples do not fix g. A constant shift per face moves absolute free energy without changing this same-size difference. The reported mean action is not vacuum energy.
- **Clock.** For an illustrative first-event race set the field rate to the axial effective gap and the matter rate to the square root of the difference of the two squared charged gaps. Independent exponential latches give field-first probability $1/(1+R)$. These rates are a detector assumption. This comparison repackages R, with no independent timing information. The independent [triggered instrument](../LAW-0182/instruments/README.md) and its loss channel remain separate.
- **Distance.** Measure the real Polyakov pair normalized by the squared mean and divide its logarithm by 12. Combine both axial directions and both reflected unit diagonals before taking log drops. Compare an external sheet of identical springs with two ground springs at each site and unit nearest-neighbor springs. Its static Green function shares the geometric kernel $1/(2+\hat k^2)$. This is a control for common boundary screening. At L=6 the original (4,±4,2) is not a distinct unwrapped bulk diagonal. Its four readers require the larger parent comparison.
- **Strong field.** The insertion $U_F=\exp(iF\sum_{y,z}θ)$ raises each normal link flux by F with zero interior divergence. The real correlation of the insertion and its inverse measures the normalization for a finite interval of imposed flux. We require both t=1 and t=2 signals to exceed five errors before dividing any response. All nonzero F fail. The pulse does not prepare a stationary winding eigenstate.
- **Color.** A conditional SU(3) probe V on a tangential face has Haar density proportional to $|\det(1-r e^{iφ}V)|^{-2}$, $r=\exp[-8\operatorname{asinh}(x/2)]$. Expand the holomorphic factor in symmetric powers $(n,0)$, which are inequivalent. Orthogonality gives normalization $1/(1-r^2)$ independent of φ. In the product of 3 with $(n,0)$ only $(n+1,0)$ overlaps another symmetric power. In the adjoint product the original representation occurs once for n≥1 and never for zero, by $8=3\otimes\bar3-1$. Hence $\langle\operatorname{tr}V\mid φ\rangle=r e^{-iφ}$ and $\langle χ_8\mid φ\rangle=r^2$. [Weyl integration](color.py) checks both and the normalization. Contrast setting φ=0 independently. The conditional probe preserves the sampled U(1) law by construction. It has no shared color links or running gauge coupling. A genuine non-Abelian sea requires changing the action.
