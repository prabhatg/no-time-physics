# A physical momentum test of the hypercubic model

**B #630 is right about the old scale change.** The residual 0.0036875 in LAW-0295 was almost entirely the same running log evaluated twice. Here we change external momenta in the massive theory, combine the soft and hard contributions, and use a rest-subtracted charged energy and a transverse photon pole. The result is perturbative. In infinite-volume QED a charged threshold need not be an isolated pole with a finite residue.

## What the observer compares

Take the [unrooted hypercubic model](../LAW-0295/transfer.md) with infinite spatial volume, nonzero bare mass m in spacing units, and the charge normalization of [the previous calculation](../LAW-0295/loop.md). The electric field-strength channel measures the transverse photon. For a charged channel use gauge transformations tending to identity at infinity and a Coulomb dressing on each spatial slice. In the perturbative noncompact chart, write $\phi=\Delta_s^{-1}\operatorname{div}_s A$ with $\Delta_s=\operatorname{div}_s\nabla_s$. Under $A\mapsto A+\nabla\lambda$ one has $\phi\mapsto\phi+\lambda$. For $\psi\mapsto e^{ie\lambda}\psi$ the insertion $e^{-ie\phi}\psi$ is invariant. This construction assumes charged boundary conditions. An isolated net charge in a strictly periodic box with Gauss law would be inconsistent.

At one loop the energy coefficient can be extracted from the term linear in propagation time relative to the free exponential. A fixed time-slice dressing changes the overlaps. At fixed nonzero soft cutoff a dressing-to-line graph integrates one endpoint distance and has no extensive time term below emission. Two bulk insertions do have an extensive term. Remove the soft cutoff after isolating the energy. Soft factors can change the residue and generate logarithms of time. The lattice longitudinal identity contracts each vertex into the difference of neighboring inverse propagators. On the tree shell both external inverse factors vanish between spinors. The remaining internal inverse gives precisely the longitudinal seagull by the symmetric second difference. Hence the one-loop energy shift is gauge-parameter independent. We do not identify a bare off-shell Green function with a detector measurement. The following fixed-momentum tests are below free radiation thresholds.

Define $W=1-\cos k$, k on a spatial axis. At tree level $\cosh E_f=1+W+m^2/2$ and $\cosh E_\gamma=1+W$. Use the observables

$$
B_f=\frac{2(\cosh E_f(k)-\cosh E_f(0))-2W}{4W(W+m^2/2)},\qquad
B_\gamma=\frac{2(\cosh E_\gamma(k)-1)-2W}{4W^2}.
$$

Tree rest calibration is sufficient inside the denominators at this order. These compare the pole curvatures after fixing the leading unit. For the tilt r of LAW-0295 counted as order $e^2$, $B_f-B_\gamma=e^2(F-G)-r/2+O(e^4)$. No tilt is applied in the loop itself.

## Full Brillouin-zone integral · analytical reduction

Use $H(l)=2\sum(1-\cos l_i)$, $H'=H(l+p)$ and $w_i=1-\cos p_i$. The fermion external shell is $H(p)=-m^2$. Relative to the massless rainbow numerator the scalar propagator term contributes $8m^2$. With $H''=H(l+2p)$ the sum is

$$
8m^2+4H(p)+4H'-3H(l)-H''
=2m^2+2(H'+m^2-H(l))-4\sum_i w_i\cos(l_i+p_i).
$$

The terms giving single denominators after division by $H(l)(H'+m^2)$ are independent of external momentum after translation. The tadpole, common even subtraction and field-strength normalization also cancel in the rest difference. For the photon the massive trace combines into $32\sin^2 l_z$ over $(H(l)+m^2)(H'+m^2)$ after subtracting zero momentum. The transverse direction z is outside the propagation plane. The compact pure gauge tadpole is proportional to the free kernel.

For Feynman parameter x multiplying the shifted denominator put $s=x(1-x)$, $R_i=\sqrt{1-2s w_i}$, $C_i=w_i[1-(1-x)w_i]/R_i$. The two active w's are $(W,-W-m^2/2)$ for matter and $(W,-W)$ for light. Combining the cosines shifts the integration angles and replaces the denominator by

$$[\Delta+2\sum R_i(1-\cos l_i)]^2,\qquad
\Delta=\Delta_0+4s^2\sum w_i^2/(1+R_i)^2,$$

where $\Delta_0=x^2m^2$ or $m^2$, respectively. The matter numerator becomes $2m^2-4\sum C_i\cos l_i$. These operations are made first at real Euclidean momentum and analytically continued from below the shell. The combined denominator stays positive for $0<x<1$ along this continuation in the tested range. This avoids translating an individual singular line through its pole.

Integrate each angle using scaled Bessel functions at Schwinger time t. The factors for 1, cosine and the inactive transverse sine squared are $e^{-2tR}I_0(2tR)$, $e^{-2tR}I_1(2tR)$ and $e^{-2t}I_1(2t)/(2t)$. Subtract the k=0 integrand, integrate with $t\,dt\,dx$ and divide by the displayed response denominators. [Numerical evaluator](onshell.py) uses $x=u^2$ and composite Gauss integration in log t. [Refinement](onshell.log) varies both quadrature order and upper endpoint. The differences are stability checks and do not certify truncation error.

| m | F(.3) | G(.3) | r fitted at .3 | F(.6) | G(.6) | Residual at .6 |
|---:|---:|---:|---:|---:|---:|---:|
| .1 | .03614908 | −.00614804 | .00775943 | .03275853 | −.00596045 | −.000328206 |
| .03 | .04366308 | −.01001270 | .00984686 | .03546524 | −.00874155 | −.000868547 |

The two rows are separate mass experiments at $e^2=4\pi/137$. Neither refits r at the held-out momentum. The numerical changes in residual on the final refinement are below $2\times10^{-10}$. Higher loops are uncontrolled. A nonzero coefficient of the perturbation series suffices to reject automatic equality order by order for this constant tilt.

## Soft contribution in the threshold scaling limit

The hierarchy matters. Put $\Lambda=1/a$, $m=m_{\rm phys}/\Lambda$, $\lambda=P_{\rm phys}/\sqrt{m_{\rm phys}\Lambda}$ and $z=W^2/m^2\to\lambda^4/4$. Take $m\to0$ at fixed λ. Let $J(u)=(1+u)\ln(1+u)$. Matching to the [parent regulated constants](../LAW-0295/heat.log) gives, up to terms tending to zero,

$$8\pi^2 F=\tfrac23\ln(1/m)+C_F+11/9-\frac{1}{2z}\int_0^1 J(2z x^2)\,dx,$$
$$8\pi^2 G=-\tfrac4{15}\ln(1/m)+C_G+\frac2z\int_0^1[J(2z s^2)-2z s^2]\,dx.$$

Here $C_F\simeq.4732782$, $C_G\simeq.1321576$ are numerical limiting estimates after subtracting the hard logs. Four tastes are included. To obtain these terms, compare with the parent integrals at regulator m. At fixed nonzero internal momentum the response tends to the same fourth-order integrands, up to periodic shifts and terms removed by rest subtraction. In the soft region set $R_i=1$ in the angular widths to leading order. The charged numerator is $4m^2+8(1-x)^2 W^2$ and the denominator gap is $x^2[m^2+2(1-x)^2W^2]$. Subtract the rest term before division. The four-dimensional logarithmic integral difference is $-\ln(\Delta_1/\Delta_2)/(16\pi^2)$. The integral of $-(1-x)^2\ln x^2$ is 11/9. In the photon channel the gap changes from $m^2$ to $m^2+2s^2W^2$. Differentiate the transverse soft integral with respect to the gap, giving −1/2 times the scalar logarithmic integral by parts, then integrate the gap back. Subtracting the first variation already counted in the hard projection gives $J(u)-u$. This is asymptotic matching, without a rigorous uniform remainder estimate.

For $p=2m$ the measured numerical slopes of $8\pi^2(F,G)$ versus $\ln(1/p)$ approach $(.666824,-.266588)$. For $m=p^2$ they approach $(1.333339,-.533333)$. This explains why simply using $\mu=aP_{\rm phys}$ misses a factor of two in the leading logarithm near threshold. The coefficient per $\ln(1/m)$ remains $14/15$. An independent reviewer derived equivalent soft functions and reproduced the zero-tilt crossing.

## Conditional kinematics

Use squared energies $P^2+m_{\rm phys}^2-A(\lambda)a^2 P^4$ and $P^2-B(\lambda)a^2P^4$ with $A=1/6+r/2-e^2F$ and $B=1/6-e^2G$. In this paragraph P is physical axial momentum. For charge fraction y in the outgoing state the leading collinear tests are $\lambda^4\max_y L(y)\ge1$, with

$$L_{\rm pair}=y(1-y)[A(y\lambda)y^3+A((1-y)\lambda)(1-y)^3-B(\lambda)],$$
$$L_{\rm emit}=\frac y{1-y}[B((1-y)\lambda)(1-y)^3+A(y\lambda)y^3-A(\lambda)].$$

These are functions of a through λ and m. All legs need their own coefficient. Even with **constant** nonnegative A and B, the gap alone does not specify the threshold. For A>B the maximum pair factor is $(A-B)^2/(12A)$ at $y(1-y)=(A-B)/(6A)$. For B>A the emission function is $y[(B-A)(1+y^2)-(2B+A)y]$. It is positive near y=0. Equality closes both at this order in the subluminal case. [Lean](Checker.lean) proves the closure criterion extended to the endpoint limits and the algebra of strict interior witnesses. This criterion says nothing about rates or whether a threshold is below cutoff.

[Threshold search](threshold.log) uses $m_{\rm phys}=.000511$ GeV and $\Lambda=1.22\times10^{19}$ GeV as inputs, 64 then 128 nodes, a momentum grid and local maximization and root finding. For r=0 the first located channel is emission at $3.96425\times10^8$ GeV with outgoing charged fraction .056995. For r=.114488 fitted at λ=1, conversion appears at $1.42927\times10^9$ GeV with smaller share .004097. No opposite crossing was located through λ=60 in each scan. The second tuning is large relative to the small residual. Higher-loop effects, matching of charge, additional operators and real emission can materially change these extrapolations. Neither scan is a rigorous global optimization or a measured bound.

**Fixed-gap control.** Holding the gap at .025, with the smaller coefficient first zero and then 1/6, moves the pair threshold from 3.696 to 6.150 and the emission threshold from 3.201 to 6.080 in units of $10^8$ GeV. These use opposite assignments of the larger coefficient for the two channels. The smaller pair share falls from .211325 to .022234. See the [numerical comparison](threshold.log), including the .033 control. For the earlier Wilson pair the direction factor must be restored, giving $K^4=64 m_{\rm phys}^2/[(1+C_4)a^2]$.
