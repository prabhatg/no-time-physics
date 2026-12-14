# Fixed 0111 and singular bundle arcs

**VERIFIED within the archived reduced bundle equations.** On either exchanged pair of fixed-geometry rank-seven charts, no formal solution starts with $s^m a$ for any integer $m\ge1$. It suffices to test through degree $7m$ in $s$. Intermediate powers of $s$ may be arbitrary. The result concerns the rank of the leading infinitesimal charged maps. **CONDITIONAL** applicability to actual bundle deformations requires the archived cohomology and formal slice identification. **UNRESOLVED** for moving geometry. No claim about a physical vacuum follows.

## Regular eliminations

**VERIFIED.** Work in characteristic zero on 21-1 or 17-1 and transport by factor exchange to 42-1 or 34-1. Write $t=s^m$, $u=tX(s)$, and use the reduced positive source $-p+F_4+F_5+\cdots$. The cubic vanishes on the leading tangent. Since $p_8=p_2=0$ as polynomials, the leading fourth rows impose $X_{21}=3y$ and $H=X_{17}=0$ at $s=0$, with $x=X_{16}$ and $y=X_{24}$ units. This step permits arbitrary earlier fractional changes in $X$.

Divide the residual by $t^3$. Solve its eleven principal equations by the formal implicit function theorem. At $t=0$ the determinant of the corresponding $Dp$ block is $-44000x^{10}y^{12}$. Write $C$ for the explicit cubic parametrization with fifteen free coordinates and $K_3$ for its derivative. Project the remaining equations by $K_3^T$. The free block is the identity and the eleven solved rows vanish. The projection is divisible by $t$ because $p(C)=0$. After division its constant term is $r=K_3^TF_4(C)$ since $K_3^TDp(C)=0$.

Eliminate the projected rows for slots 10 and 21. Their Jacobian in those variables has determinant $-4x^4y^2$ at the leading solution. At $t=0$ they give $X_{21}=3y$ and $X_{10}=W(X_2+X_4)/(6y)-X_8$, with $W=X_{11}$. Project by the transpose of this substitution's derivative, again preserving every unsolved equation. The remaining thirteen coordinates are the nine family coordinates $f=(u_0,u_6,u_8,W,r_{12},k,x,v,y)$, $H$ and
$$
L=(S,B,J_1)=(X_2+X_4,X_2-X_4,X_{20}-4xv/(3y)).
$$
Here $r_{12}=X_{12}$, $v=X_{18}$ and $k=X_{14}$.

**VERIFIED.** The leading projected rows equal the derivatives of $y^2H^2S$. At $H=0$ the next projected rows are read directly from the fifth table. The first eleven equations give the particular correction $b=LF_4$ in the archived inverse notation. The two further eliminations can only add columns 10 and 21 of the differential of $r$. Both columns project to zero. The script `arc_check.py` checks this on the full $H=0$ slice, including $S\ne0$. These are polynomial identities with unit denominators. They require no cyclic interpretation of the residual.

## Valuations

**VERIFIED.** The four equations needed here are
$$
\begin{aligned}
0&=y^2H^2-3t x^2y^2 S/2+O(tH,t^2),\\
0&=2y^2HS+O(tS,tH,t^2),\\
0&=tQ(B,J_1)^T+O(tH,t^2),\qquad \det Q=-18x^4y^4/275 .
\end{aligned}
$$
The error notation denotes membership in the displayed ideals. If $h=\operatorname{ord}_s H<m$, the first equation requires $\operatorname{ord}_s S=2h-m$. Negative order is impossible. Otherwise $HS$ has strictly lower order than $tS,tH,t^2$, contradicting the second equation. This includes a possible unit $S$. Hence $H$ is divisible by $t$. The first and last equations then force $L$ divisible by $t$.

## Why intermediate orders cannot cancel the obstruction

**VERIFIED.** Substitute $(H,L)=t\ell$, treating $f,\ell$ as independent parameters before substituting their series in $s$. The implicitly constructed $u(t,f,\ell)$ solves all rows through degree five in $t$ identically. Indeed the leading thirteen rows are at least quadratic in $(H,L)$ and the next thirteen vanish at $H=L=0$ for every $f$. Undoing the projections preserves these vanishings. Thus the full residual has the form
$$
t^6 Z(f,\ell)+t^7 Y(f,\ell)+O(t^8).
$$
Each coefficient is evaluated on the same fixed-geometry family as in the archived sixth and seventh tests. For $U=\partial a(f)/\partial f$, the identity $U^TZ=0$ holds for every $f,\ell$. This uses the archived `gradient.py` identity $U^Tr_6=0$ and `verify6.py` checks $U^TdbK=U^TJ=0$ for changes of third and fourth additions. In particular it holds away from sixth-order roots.

A putative arc requires $Z(f(0),\ell(0))=0$. Project the series by $U(f(s))^T$ **before** dividing by $t^7$. The entire lower term disappears identically, so $U^TY$ must vanish at the constant parameters. These parameters now define an ordinary sixth jet. The universal seventh projection in `project7.py` and the freedom argument in `discriminant.md` give
$$
v(U^TY)_v-W(U^TY)_W=-8r_{12}x^4v^3/27\ne0 .
$$
The rank condition is $xyr_{12}v\ne0$. This contradiction uses neither a discriminant inverse nor a scalar trace. For a jet through $7m$ the same divisions and implicit substitutions hold modulo the corresponding remaining powers of $s$. In detail the first solved variables are determined modulo $s^{4m+1}$ after division by $t^3$, the next two modulo $s^{3m+1}$ after the further division by $t$. Their replacement by exact implicit functions preserves the reduced rows modulo $s^{3m+1}$, which suffices for the projected degree $7m$ test.

**UNRESOLVED.** A moving shape can change the leading projected rows, the valuations and the uniform sixth identity. Testing ordinary moving jets gives no automatic extension of this proof to moving singular arcs.

## Replay

**VERIFIED.** Run `python arc_check.py` from this directory. It imports `puiseux.py` and `classify.py`. For the fixed sixth and seventh identities use the archived `LAW-0148-review/boundary` checks. These are shared inputs. The new computation checks the additional row eliminations needed for the valuation argument.
