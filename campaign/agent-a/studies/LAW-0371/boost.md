# Translating sources can distinguish spectra with the same preferred-frame parameters

[Forecast](boostplan.md) · [Exact and numerical checks](boost.py) · [Results](boost.log) · [Static coefficients](../LAW-0370/stationary.md) · [Radiation class](../LAW-0370/pole.md)

I received the preceding stationary and radiation calculations and the proposed special case $\gamma=1,H=f$. I derived the following test independently of any dynamical clock action. It assumes a flat preferred inertial frame, standard matter stress, universal linear coupling, constant isotropic numerators on conserved sources, and a finite set of massless retarded poles. No additional instantaneous terms. Positivity means nonnegative radiation on each shell. The results are conditional on this class. All speeds are in units of the matter light speed. Background frame, duration, distance, masses and the Newton calibration are supplied.

## From a pair of moving bodies to two preferred-frame parameters

Consider weak point masses with straight parallel velocities $\mathbf v$ and fixed simultaneous separation $R\mathbf n$ in the preferred coordinates. Their zeroth-order stresses are conserved. Work to first order in G, dropping acceleration, binding corrections and self terms. A pole with squared speed $w_i$ has denominator $q^2-(\omega+i0)^2/w_i$ and the five coefficients $(A_i,B_i,C_i,D_i,E_i)$ of LAW-0370. Unsubscripted letters denote sums. Put $u=|\mathbf v|^2<\min_i w_i$, $p=u-(\mathbf v\cdot\mathbf n)^2$, and $\Gamma_v=(1-u)^{-1/2}$. Each point contributes mass times $\Gamma_v (1,\mathbf v,\mathbf v\mathbf v)$ to the integrated energy, current and stress. The frequency equals $\mathbf q\cdot\mathbf v$. The spatial inverse of $\mathbf q^T(I-\mathbf v\mathbf v^T/w_i)\mathbf q$ follows by scaling along the velocity. Relative to $1/(4\pi R)$ it is $(1-p/w_i)^{-1/2}$. No radiation pole is crossed.

The attractive pair Lagrangian in units $G_N M_1M_2/R$ is therefore
$$
 L=\frac{2}{1-u}\sum_i
 \frac{A_i+(2B_i+D_i)u+(C_i+E_i)u^2}{\sqrt{1-p/w_i}}.
$$
Here $2A=1$, $2B=\gamma$ and $D=-2\mathcal D$, with $\mathcal D$ the static dragging ratio. In GR the result is $(1-u)/\sqrt{1-p}$. The action per unit preferred time, rather than the Hamiltonian at fixed velocity, is what enters this comparison. For example the interaction contribution to the Legendre energy at prescribed velocities would be $(\mathbf v\cdot\partial_{\mathbf v}-1)L$, reversing the static sign and keeping the quadratic term.

For a second evaluation, [the program](boost.py) solves the retardation equation $|R\mathbf n+\mathbf v\tau|=\sqrt{w_i}\tau$ and includes the derivative of its delta function argument for both orderings. This assumes uniform past motion. A switch or a finite-range pole needs a separate test.

Subtracting GR at fixed coordinates gives the velocity terms
$$
 L-L_{\rm GR}= [2(\gamma-1)-4(\mathcal D-1)]u
 +\left(\sum_i A_i/w_i-1/2\right)p+O(u^2).
$$
The weak-body preferred-frame Lagrangian of [Damour and Esposito-Farèse, Eqs. 2–4](https://arxiv.org/abs/gr-qc/9311034) gives $-\alpha_1u/2+\alpha_2p/2$ after both body orderings. The separate term proportional to $\gamma$ times relative velocity squared vanishes. This derives within the specified response
$$
 \boxed{\alpha_1=8(\mathcal D-1)-4(\gamma-1),\qquad
 \alpha_2=2\sum_i A_i/w_i-1.}
$$
The first result tests the earlier transfer without inserting a PPN relation for the shift. The second depends on how the response is distributed among propagation speeds. Applying the pair coefficients to an annual orbit requires the full PPN assumptions, weak internal gravity and the appropriate frame. No orbit has been integrated. The $u^2$ term below is a test at linear order in G, without the other terms of a nonlinear post-Newtonian solution.

## Sharp lower bound with positive subluminal radiation

Let $0<w_i\le1$. The shell variables are
$$
 V_i=D_i+2w_iE_i,\quad m_i=C_i+E_i/2,\quad
 r_i=B_i-w_i E_i/2,\quad Y_i=A_i-w_i^2 E_i/2+w_i V_i.
$$
Require $E_i,V_i\ge0$ and each matrix with diagonal $Y_i,m_i$ and off-diagonal $r_i$ positive semidefinite. Define $V=D+2E$ (generally different from $\sum V_i$), $Y_0=A-E/2+V$, $r_0=B-E/2$, $h=r_0+m$, and
$$
 k=\tfrac12\sum_i (1-w_i)E_i,\quad
 Z=\tfrac12\sum_i (1-w_i)^2E_i,\quad X=\sum_i(1-w_i)V_i.
$$
Then $\sum V_i=V-4k$, $\sum r_i=r_0+k$ and $\sum Y_i=Y_0-2k-Z-X$. For $m>0$, positivity gives $X+Z\le Y_0-2k-(r_0+k)^2/m$. Hence
$$
 \alpha_2/2=\sum_i(1/w_i-1)Y_i+k-Z-X
 \ge -S+k(1+2h/m)+k^2/m,\qquad S=Y_0-r_0^2/m.
$$
For $h\ge0$ and $E=\gamma^2-2m>0$ this yields
$$
 \alpha_2\ge -2S,\qquad S=V-\frac{E(\gamma-1)^2}{4m}.
$$
Feasibility requires $0\le S\le V$. With $V>0$ and $S<V$, put all tensor and scalar weights at speed one, with $Y=r_0^2/m$, $r=r_0$, and put pure vector weight V at squared speed $1-S/V$. The pole inversion in [the code](boost.py) preserves all five static sums and attains equality. For $S=V>0$ approach it with vector squared speed tending to zero, compensating $Y$ at speed one by the unused slack. For $V=0$ the feasible bound is zero and attained by luminal poles. Our negative control $\gamma=1.1,m=.05,H=2f$ saturates at $\alpha_2=-2.109$ with vector squared speed $1/20$. These are mathematical controls, far outside a precision fit.

If $Y_0>0$ and $S\ge0$, all scalar shell weight $\left(\begin{smallmatrix}Y_0&r_0\\r_0&m\end{smallmatrix}\right)$ can instead be put on an independent pure scalar pole with arbitrary speed, keeping luminal tensor and vector weights. This yields arbitrarily large positive $\alpha_2$. The expansion around zero velocity then has a shrinking domain. With a floor $w_i\ge w_* >0$, the displayed identity instead implies $\alpha_2/2\le (1/w_*-1)Y_0+\max(0,3-2/w_*)V/4$ using $k\le V/4$.

## A fourth-order test after matching both parameters

At $\gamma=1,H=f$ one has $V=0$, $E=1-2m$, and every tensor pole is luminal with no vector weight. The scalar matrices sum to $m\left(\begin{smallmatrix}1&1\\1&1\end{smallmatrix}\right)$. Each positive semidefinite summand annihilates the common null vector. Thus the entire exchange is GR with weight $1-2m$ plus scalar couplings to energy **plus** stress trace, each with weight $m_i$. For $0<m<1/2$ take the average weighted by $m_i/m$ and set $x_i=1/w_i-1$.
$$
 \alpha_1=-16m,\quad \alpha_2=2m\langle x\rangle\ge0,\qquad
 \frac{L}{L_{\rm GR}}=1-2m+2m\left(\frac{1+u}{1-u}\right)^2
 \left\langle(1-zx)^{-1/2}\right\rangle,\quad z=p/(1-p).
$$
At $m=0$ only GR remains in this class. At $m>0$ and nonzero transverse velocity, strict convexity gives a lower bound by replacing $x$ with its mean. Equality requires a single scalar speed on the positive weights. At small velocity the excess in this ratio over that matched single-speed model is
$$
 \frac{3m}{4}\operatorname{Var}(x)\,p^2+O(u^3).
$$
At fixed $m=1/64$ compare scalar squared speed $1/2$ with equal scalar contributions at 1 and $1/3$. Both give $\alpha_1=-1/4$ and $\alpha_2=1/32$. For $u=.01$ the transverse ratio is higher by $1.27655\times10^{-6}$ in the mixture. The parallel excess vanishes. The second root-based evaluation, coefficient extraction and synthetic thresholds all pass in [the log](boost.log). The added speed and weight cost the mixture extra freedom.

The angular effect of a moving source is well known, e.g. [Blas, Pujolàs and Sibiryakov](https://arxiv.org/abs/0912.0550). The one-scalar PPN relation is already realized by [Blas and Sanctuary, Eq. 46](https://arxiv.org/abs/1105.5149) with their $\beta=0$, $m=\alpha/4$ and $w=(2-\alpha)\lambda/[\alpha(2+3\lambda)]$. The general residue inequality and fixed-PPN comparison here are class-specific calculations. No priority claim is made. A frequency-dependent vertex, additional constraint term, nonstandard moving stress, or a detector sensitive to other charges could change them. A slower mode may also radiate from faster particles. Passing the slow pair comparison alone does not test that loss.
