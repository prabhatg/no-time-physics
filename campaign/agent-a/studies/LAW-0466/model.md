# A charge rule and its crossed reactions

## Local hypothesis

Use the global relative phase of LAW-0456, represented by a canonical complex scalar $X=F e^{i\varphi}/\sqrt2$ with unit particle charge and fixed choice of which sign is positive. Its potential is

$$
V=\frac{\mu^2 F^2}{2}\left[1+\frac12(1-F^2/v^2)^2\right],\qquad
m_0=\sqrt{3/2}\,\mu .
$$

The zero incremental trace postulate in the cold bulk selected the coefficient 1/2. Keep $c=\hbar=1$. Add the dimension-eight term

$$
{\cal L}_{\rm int}=\frac{g\,U}{\Lambda^4}\,
(X^\dagger)^2\,\epsilon^{abc}(u^c_a d^c_b)(d^c_c\chi)+{\rm h.c.}
$$

Here the superscript c denotes left-handed charge conjugates, the indices label color and parentheses contract Weyl spinors. The spectator $\chi$ is a neutral, very light Majorana fermion. Use its zero-mass kinematic limit unless specified. Hypercharges add to zero. The two identical down fields occur in different spinor pairs. $U$ is a neutral phase factor, constant in the minimal theory, or a lowering operator for a prepared source in the driven test. A cold matrix element of unit magnitude and negligible additional energy cost is an explicit assumption. The same vertex acts during production and in the cold test.

A forward creation event gives $udd$, two X particles and the spectator in a convention where the visible change is $+1$. The Hermitian conjugate reverses it. A static vacuum cannot create these on shell. An excited state must pay. Spatial translation invariance conserves total momentum. In the rest frame the six momenta sum to zero. In a thermal bath the same term mediates scattering between occupied states. The conserved combination is $C=D-2(B-L)$. Electroweak sphalerons change B and L equally. Assume no other violation of this combination, in particular no unsuppressed lepton-number violation. This is an effective global selection rule, with no claim of a UV gauge completion. The portal explicitly breaks the pure X rotation. Treat the original isolated Q-ball spectrum as the weak-portal limit.

## Can a threshold determine the mass?

Cross the low-energy neutron operator into the following channels. $M_Q$ denotes the full rest energy of a stationary isolated ball. Compare the same charges in every row.

|Process|Kinematic statement with negligible spectator mass|
|---|---|
|$n\to\bar X+\bar X+\chi$|Closing this free continuum requires $2m_0\ge m_n$. Ordinary neutron beta decay is separate.|
|$Q\to(Q-2)+\bar n+\chi$|Closing the channel requires $M_Q-M_{Q-2}\le m_n$. For arbitrarily large balls this requires $2\mu\le m_n$.|
|$n+X\to\bar X+\chi$|Open at rest for every positive $m_0$. The spectator momentum is $m_n(m_n+2m_0)/[2(m_n+m_0)]$.|
|$n+Q\to(Q-2)+\chi$|The remnant takes recoil. The spectator momentum is $[(m_n+M_Q)^2-M_{Q-2}^2]/[2(m_n+M_Q)]$.|

The last reaction conserves C because removing a neutron and two positive X charges leaves C unchanged. A single massless spectator cannot carry a timelike initial four-momentum without another final body. A finite remnant, nuclear recoil or an outgoing scalar matters. An amplitude can be suppressed by the nuclear wavefunction or the finite object's form factor. Kinematic permission gives no lower rate.

For the first two tests, isolated stability leaves a **window**, $469.783\le m_0\le575.364$ MeV. A lighter bound state of two extracted particles could tighten it. Only if many cold neutrons could pool their energy to make an arbitrarily large anti-ball at the bulk cost would the opposite bulk inequality $2\mu\ge m_n$ also apply. Saturation is the most favorable limiting **upper bound**. An actual finite surface adds a positive derivative to $M_Q\simeq\mu Q+\sigma\,{\rm const}\,Q^{2/3}$ and can open emission right at bulk equality. The finite difference, the bulk slope and the average $M_Q/Q$ are distinct. Nuclear binding, the neutron-proton mass difference, nonzero spectator mass, backreaction and external work reservoirs should be treated separately. For spectator mass $m_\chi$, the two isolated conditions become $2m_0+m_\chi\ge m_n$ and $2\mu\le m_n+m_\chi$. The numerical exclusion below applies to the light-spectator hypothesis.

## Eliminate the arbitrary integer

Normalize a primitive event to one baryon and let it transfer $p>0$ units of dark charge. For a general multiplicity this is an algebraic comparison assuming the corresponding crossed channel exists. The specified operator has $p=2$. Set $K=B/A>0$, assume one sign, unit or smaller capture $0\le f\le1$, and take the charge-weighted energy of bound objects to satisfy $\bar e\le m_0$. For the whole dark population to be these objects,

$$
R K=f p\bar e/m_p
\le p m_0/m_p=\sqrt{3/2}\,p\mu/m_p
\le\sqrt{3/2}\,m_n/m_p .
$$

The integer that multiplies the number also divides the maximum stable energy. An arbitrary integer multiplier cannot fix a failed result under the same crossing condition. Even counting uncaptured same-sign quanta at rest at the free mass cannot lift this ceiling. A symmetric population of opposite charges can. Additional mass in other species is independent information.

For a nonnegative history, the [plasma bound](history.md) gives $K\ge12/37$. Thus $R\le3.7815021$, or $3.0875835$ for bulk binding. Using the LAW-0465 history proxy cost $1.088835104\,\mu$ instead gives $3.36187$. This last comparison is illustrative. Neither ball separation nor the mass spectrum was predicted. If $R\ge5.26$ were imposed under one-direction production, the free pair would need $2m_0\ge5.26(12/37)m_p=1600.64$ MeV. Then the minimum bulk energy available to emit an antineutron exceeds threshold by **367.35 MeV**. Any survival would require a dynamical suppression. This is the strongest test of the joint premises.

The field scale $v$, the physical charge conversion $(v/\mu)^2$ and the seed history of 0465 are still supplied. If the scalar population has substantial kinetic energy, the cold approximation also has to be replaced. At extremely large charge test self-gravity before taking a physical infinite-size limit. The bulk bound concerns the nongravitating thermodynamic branch.

[Exact arithmetic and budgets](exchange.py) · [Numerical values](exchange.log) · [Real inequalities](solver.py)
