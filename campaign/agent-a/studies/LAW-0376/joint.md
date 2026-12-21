# Moving markers and a timed filter in the same test

[Plan](jointplan.md) · [Arb replay](joint.py) · [Log](joint.log) · [Earlier moving markers](../LAW-0375/check.md) · [Earlier filter](../LAW-0375/order.md)

**Conditional result for B #794.** Active causal comparisons eliminate a longitudinal motion error in a width measurement. Transfer this width to a stationary four-path experiment. A single extra tone then rejects every filter on the old delay grid, including the seven-tap fit. Changing the grid defeats that test. This exercise assumes controlled preparations and computes synthetic means. It establishes neither emergence from a bare order nor discovery of a particle.

## Which records cost extra

Use the 0375 plane pulse at $x=.6$, $\sigma=\sqrt2\,x\,10^{-6}$ and $q_A=1,\ q_B=2/9$. In the flat region after the pulse, let $t=u-1$ and $B(t)=\cos x-t x\sin x$. With $y_A=0,\ y_B=b\ell,\ \ell=.0003$, use

$$
X_i=B y_i,\quad v_i=V_i+\tfrac12 BB' y_i^2,\quad
V_i=\frac{e^{2q_i\sigma}-1}{4q_i\sigma}+\frac12\lambda_i^2 t,\quad
(\lambda_A,\lambda_B)=(a e^\sigma,e^{2\sigma/9}).
$$

Before the pulse use $X_i=(0,\ell)_i$ and $v_i=t/2$ up to a common offset, with t then local to the early pair. Unperturbed markers have $a=b=1$. The separate interventions prepare new coasting initial data with an A velocity shift ($a=1.04$) or B transverse displacement ($b=1.05$), or both. These settings require separate runs. The velocity shift alters A's proper duration over fixed affine fronts. It does not model a detuned oscillator.

Given two fronts separated by $h>0$, let

$$
Q_{ij}=2h(v_j^1-v_i^0)-(X_j^1-X_i^0)^2.
$$

For the first post pair with $h=.1$, the conventional differences $Q_{AA}-Q_{AB}$ and $Q_{BB}-Q_{BA}$ are respectively $1.380\,10^{-7}$ and $-2.041\,10^{-8}$. Neither gives the desired instantaneous squared spacing.

At each final site provide targets on a longitudinal null ray displaced by integer steps $z\epsilon$ in v. A strict causal comparison with the initial site returns $Q_{ij}+2h z\epsilon>0$. Bracket $H_{ij}=-Q_{ij}/(2h\epsilon)$ by bisection. The generator uses $\epsilon=\sqrt2\,10^{-11}$. The reader only sees the comparison outcomes and the step labels. The log gives lower bracket integers in AA, BB, AB, BA order, with upper bound one higher. Each of 16 thresholds costs 34 bisections plus two endpoint tests, or 576 comparisons per setting. Adaptive tests require repeatable preparations or a densely labeled set of possible targets.

Local densities of unmarked events can vary independently, even adversarially. Inserting or deleting those events leaves every answer unchanged if the induced order among tags stays fixed. This argument needs direct causal comparability, not link counts or an observed chain passing through unmarked intermediates. Missing or mistimed tags lie outside the argument.

## Separate duration and width

The combination $J=H_{AB}+H_{BA}-H_{AA}-H_{BB}$ cancels all v coordinates. For collinear signed widths $d_0,d_1$, expansion gives $J=d_0d_1/(h\epsilon)$. For a rotating separation the numerator would be a dot product. Take J before, and M, N, O from the post pairs $[0,h],[h,2h],[0,2h]$. For positive widths and stable pitch,

$$
T=\sqrt{H_{AA,\mathrm{first\ post}}/H_{AA,\mathrm{pre}}}=a e^\sigma,\qquad
D=\sqrt{MN/(2OJ)}=d(h)/\ell=b B(h).
$$

The factor two removes the longer baseline. T uses inertial A on both coasts and equal supplied u steps. D uses three width products to isolate the middle width. With finite brackets all four preparations meet the planned relative tolerances of $10^{-7}$ for T and .001 for D. Flags at 1.02 and 1.025 times the respective unperturbed reading distinguish each intervention including both together. The baseline values are about 1.000000849 and .791457. A 5% increase in post pitch alone multiplies both readings by $1/\sqrt{1.05}$, verified within the finite brackets. Thus this protocol trades sensitivity to unmarked density for reliance on affine marking. A fundamental metric giving these records remains possible.

## A held-out physical control

Copy the transverse projections at each chosen front into a held rest array. This requires a transverse reference and independent placement control. Do not integrate steady tones while the markers coast. In units $L=.000375$ use pre spacing $d=.8$, post spacing $Dd$, and sources flanking the receiver pair with near path $r=.85$ and far path $r+d$ in each configuration (using its actual spacing). For the earlier potential measurement write $Z_{ij}=S_i D_j e^{iky_{ij}}/y_{ij}$ at path length $y_{ij}$, with $k=\sqrt{(\omega/.88)^2-.75^2}$ on the outgoing branch. Form $R=Z_{11}Z_{22}/(Z_{12}Z_{21})$ with near paths on the diagonal. Nonzero separable gains cancel at each tone. At any propagating frequency,

$$
C(\omega)=\tfrac12\log|R(0)/R(\omega)|=\kappa d.
$$

Calibrate C before at 1.4. Predict $C_{\rm post}(2\pi)=D C_{\rm pre}(1.4)$ for unchanged inverse range. The baseline prediction encloses .47487424. The displaced target is .49861795. All absolute errors are bounded by .0001, and allowing ±.01 independently in both measured contrasts retains overlap with the scalar and separates zero. These are tolerances on contrasts, without a detector noise guarantee.

A path with response $\sum_j c_j e^{i\omega(\tau+j)}$ has identical modulus at DC and $2\pi$, even for arbitrary path-specific onset and coefficients. Hence any such fit with nonzero DC predicts zero C. This requires a drive locked to the assumed tap cadence, plus stable paths and linear response. The code interpolates complex values at DC and both signs of .36, 1.4 and 5.1 by a real polynomial in $e^{i\omega\Delta}$ after removing the onset phase. The seven-tap fit at $\Delta=1$ fails the challenge. At $\Delta=.37$ the nine interpolation nodes including both signs of the challenge are distinct. Conjugate symmetry makes the unique coefficients real. This causal nine-tap fit also reproduces .47487424, with no constraint on required gain or passivity. The construction repeats at each path length. Finite tone data alone cannot rule out unrestricted path filters.

The affine pitch, front schedule, longitudinal direction, geometry transfer and laboratory frequency reference are supplied. Motion cancellation and the extra tone address two specific ambiguities together. Establishing the required controls from the order itself remains open.

In particular, [0375's conformal density rival](../LAW-0375/order.md) preserves all causal comparisons when the marks track a common effective metric. A changing conformal factor generally changes affine steps along the null rays. If it is constant near whole early and late tag regions with different plateau values, coordinate steps identical in the two records need no longer represent the same physical calibration. The tag schedule alone cannot certify that calibration. This is why the density immunity above applies to unmarked sampling at fixed geometry and does not eliminate the conformal rival.
