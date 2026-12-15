# A count of the whole diamond changes the trace equation

**CONDITIONAL setting.** Keep the [spatial-ball analysis](../modular/README.md) except that the count fixes the *spacetime* volume of the causal diamond. Replace the random count by its expectation at constant density. Take the area of the intersection of the two null sheets. Work to first order about Minkowski space (−+++), neglecting caustics and keeping the same flat CFT state variation. This is a different constraint from the spatial volume in [Jacobson's equilibrium argument](https://arxiv.org/abs/1505.04753). Neither the substitution nor neglect of additional metric-dependent matter terms follows from record compatibility.

**VERIFIED linear identity.** At unperturbed tip times ±R put $K=4\pi R^4/15$, $V_4=2\pi R^4/3$, $A=4\pi R^2$. Thus $\delta A|_{V_4}=\delta A-3\delta V_4/R^2$. Any first-order displacement of either tip cancels because the background scalars depend only on tip separation. This also gives gauge invariance. For a Fourier perturbation measured in the u frame define $x=R|\mathbf k|$, $y=R\omega$, $X=x^2$, $Y=y^2$, $Z=X-Y$. With $\mathcal R$ the linearized Ricci scalar,

$$
-\delta A|_{V_4}/K = F(x)\delta G_{uu}+C(X,Y)\mathcal R/6,
\qquad
-\delta A|_{V_3}/K=F(x)\delta G_{uu}.
$$

Here $B=3(\sin x-x\cos x)/x^3$, $F=15[(3-X)\sin x-3x\cos x]/x^5$,
$$
j={\cos y-\cos x\over Z},\quad H=-24\partial_X j,\quad
C=360\partial_X^2 j={30(H-B)\over Z}.
$$
Use analytic limits throughout, differentiating at fixed Y. In particular $C(X,X)=F(x)$. At small frequencies $F=1-X/14+\cdots$, $C=1-(3X+Y)/56+\cdots$. The extra term is already present at leading curvature order. Its first mismatch with the ball kernel is $C-F=Z/56+\cdots$.

## Two independent scalar perturbations

**VERIFIED.** For a conformal perturbation $g=(1+2\phi)\eta$, null sheets are unchanged. The fractional area variation is twice the spherical average of φ, the fractional four-volume variation four times its diamond average. The latter average has multiplier
$$
H=4\int_0^1 s^3 B(xs)\cos[y(1-s)]\,ds,
$$
since R s is the spatial radius at time ±R(1−s). One obtains the formula for H by differentiating $xj=\int_0^1 \sin(xs)\cos[y(1-s)]ds$. The normalized result is $30(H-\operatorname{sinc}x)\phi/R^2$, with unnormalized sinc. Use $30(B-\operatorname{sinc}x)=2XF$, $\delta G_{uu}=2X\phi/R^2$, $\mathcal R=6Z\phi/R^2$.

**VERIFIED.** Independently perturb only $g_{00}=-1-2\psi$. In a direction n the radial increase on a null sheet at s is $R\int_0^s \psi(\pm R(1-t),Rt n)dt$. This follows by integrating the null condition on an unperturbed ray since the transverse deflection enters only quadratically. The waist takes the mean of the two shifts. Its time displacement has no first-order effect on the induced area or integrated volume. Define $p(t)=\operatorname{sinc}(xt)\cos[y(1-t)]$. Per unit mode the area variation is $8\pi R^2\int_0^1 p(t)dt$, and the volume variation is $V_4 H + 8\pi R^4\int_0^1 s^2\int_0^s p(t)dt\,ds$. The two terms count the altered measure and moving boundary. Consequently
$$
\delta A|_{V_4}=2\pi R^2(L-H),\qquad
L=4\int_0^1 t^3p(t)dt=-4\partial_x^2(xj)/x,\qquad
L-H=-16X\partial_X^2 j.
$$
Here $\delta G_{uu}=0$, $\mathcal R=2X/R^2$, giving the same C. For nonzero spatial wave number two scalar diffeomorphisms eliminate the longitudinal spatial shear and scalar shift. The remaining scalars are spanned by these two probes. Rotations about the wavevector annihilate the vector and tensor contributions to a scalar average. Continuity in the original metric components covers zero spatial frequency.

## One size with all boosts, and the price of a trace

**VERIFIED within the model.** Put $E=\delta G-(2\pi/\eta_{\rm area})\delta T$ with conserved stress. Equilibrium at every translation imposes $F E_{uu}+C\mathcal R/6=0$. Consider a single real nonzero four-wavevector. Boost toward a null ray n with $n\cdot k\ne0$ along a sequence $x=\pi/2+2m\pi$. Then Z is fixed and $C/F\to1$. Indeed for $f(X)=\cos\sqrt X$,
$$
C=-360\int_0^1 t^2 f'''(Y+tZ)dt=3\int_0^1 t^2 F(\sqrt{Y+tZ})dt.
$$
Uniformly in t the argument differs from x by $O(1/x)$ and $F(x)\sim-15/x^3$ on this sequence. Thus $E_{uu}$ stays bounded. Divide by squared boost factor to get $E_{nn}=0$. By continuity this holds on all null rays. Axis and mixed rays force E proportional to the metric, then conservation at nonzero k forces E zero. Nonvanishing C along the sequence finally forces $\mathcal R=0$. This per-mode argument needs arbitrarily large boosts or exact analytic continuation from an open set. It offers no stable inversion in finite noisy records.

**REFUTED under these hypotheses.** The unchanged prescription cannot admit generic inhomogeneous traceful Einstein sources. For constant curvature and stress perturbations the local equation would instead read $E_{ab}=g_{ab}\mathcal R/6$, giving $-5\mathcal R/3=(2\pi/\eta_{\rm area})\delta T^a{}_a$. A constant reference shift can affect that sector. Real massive matter need not obey the assumed CFT entropy variation.

**CONDITIONAL repair.** If the trace vanishes independently, the two-radius ten-frame inversion survives. Otherwise each frame gives a two-column system for $E_{uu}$ and $\mathcal R/6$ with determinant $F(x)C(4X,4Y)-F(2x)C(X,Y)=3Z/56+O((X+Y)^2)$. Null modes make the columns coincide exactly. On those modes the ten frames still determine $E_{ab}-g_{ab}\mathcal R/6$, with conservation forcing zero trace at nonzero k. General inversion needs its own rank and conditioning checks. Adding $+\eta_{\rm area}K C\mathcal R/6$ to the entropy variation restores the original equation at every frequency, exactly equivalent here to using fixed spatial volume. **UNRESOLVED** whether microscopic records supply this term. A radius-independent local scalar correction with ball weight F fails at generic finite frequency.

**VERIFIED replay.** Run `bash replay.sh`. [Frozen protocol](protocol.md), [symbolic checks, quadrature and Z3](trace.py), [output](trace.log). The checks test the kernel identities and null-ray algebra. The geometric and limiting steps above are analytical.
