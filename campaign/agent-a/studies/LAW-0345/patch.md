# Independent flat-patch row and source audit

[Plan after seeing the lead results](patch-plan.md) · [Two-dimensional evaluator](patch.py) · [Scores](patch.log)

In units $H=1$ put the receiver at conformal time $-1$ and an earlier event at $-t$ with coordinate radius r. Inside its past cone, $0\le r<t-1$ and $z=(1+t^2-r^2)/(2t)=\cosh\tau$ where τ is the timelike distance. This last identity follows by taking the embedding inner product, or by mapping the geodesic to the comoving line. The causal interval is contained in the patch. For comoving endpoints at $-1,-e^\tau$, integrate $(4\pi/3)t^{-4}\min(t-1,e^\tau-t)^3$ from 1 to $e^\tau$, splitting at the midpoint. The result is $(4\pi/3)(x+e^{-x}-1)$ where $x=\log[(1+z)/2]$.

**Keep the patch boundary in the outer integral.** Transform $4\pi r^2dr\,dt/t^4$ at fixed t using $|dr/dz|=t/r$ and put $w=1/t$. The measure per dx is
$$
g(x)=4\pi(z+1)\int_0^a\sqrt{1-2zw+w^2}\,dw,\qquad a=z-\sqrt{z^2-1}.
$$
An antiderivative gives $2\pi(z+1)[z-(z^2-1)\operatorname{atanh}(1/z)]$ for g. The separate evaluator integrates over $w=a(1-v^2)$, using $a=e^{-x}/(2-e^{-x}+2\sqrt{1-e^{-x}})$ to avoid overflow. It integrates the full signed layer kernel without subtracting a compensator. The numerical cutoff is $100$ in $4\pi x/(3q^4)$, $q=Hk$. The omitted moments have exponential decay with at most fourth-degree polynomial factors.

Let $y=4\pi(x+e^{-x}-1)/(3q^4)$, $P=1-9y+8y^2-4y^3/3$, $J[P]=q^{-4}\int g e^{-y}P\,dx$ and $c=4/(6\sqrt6 q^2)$. The row ratio to $-6H^2$ is $b=c(1-J[P])$. If a **local substitute** assigns $f(R)=Rb$ at $R=12H^2$, then $f'=b+qb'/2=2cJ[Q]$ with $Q=P(1-y)+yP'$. In the constant-curvature metric equation $M^2(f'R_{ab}-fg_{ab}/2)=-\rho g_{ab}$ this requires $\rho/(3M^2 H^2)=2b-f'$. This is a variation of the substituted action. Computing a row on a family of past patches does not fix a nonlocal metric variation, boundary terms or causal response to a local perturbation.

## Absolute estimate

Put $u=1/z$ and expand $g=4\pi(1+u)\sum_{j\ge0}c_j u^{2j}$ with $c_j=[(2j+1)(2j+3)]^{-1}$ from the inverse hyperbolic tangent. Then $dx=-du/[u(1+u)]$ and $\sum_{j\ge1}c_j=1/6$ by telescoping. Consequently
$$
\int_0^\infty(g-4\pi/3)dx=4\pi\left(\log(2)/3+\sum_{j\ge1}c_j/(2j)\right)\le5\pi/3 .
$$
Replacing the constant by $(4\pi/3)(1-e^{-x})$ raises the bound on the nonnegative difference to $3\pi$. This last function contributes zero to J for both polynomials, since its measure becomes dy and $\int e^{-y}P\,dy=0$ over the positive half-line, while $e^{-y}Q=(ye^{-y}P)'$. With $e^{-y}y^j\le j!$, P and Q weighted by the exponential are bounded by 34 and 198. Thus
$$
2b-f'\ge2c(1-232\cdot3\pi/q^4)>0\quad(q\ge8).
$$
This independently supports the more conservative source bound in the lead calculation. It decays with q and gives no positive uniform floor as q tends to infinity. At $q=8$ the direct quadrature gives $b=.0042446481$ and $2b-f'=.0084734890$. In all seven cases refinement changed the answers by less than $9\times10^{-16}$ and all six comparisons to the lead's printed values agreed within $4\times10^{-12}$ absolute. These are deterministic numerical checks of the row and its local surrogate. No stochastic action or nonlocal field equation was evaluated.
