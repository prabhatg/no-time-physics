# A reversible source for a causal response

[Audit protocol](ward-plan.md) · [Independent checks](ward-check.js) · [Results](ward-check.log)

A retarded reduced equation can conserve the joint energy. Keeping its response and deleting the free matter fluctuation breaks the canonical commutator. This example tests one geometric amplitude coupled to one matter amplitude. Its conservation identity does not establish a gravitational Ward identity for a spacetime.

## What must be varied?

Take $q=(x,y)^T$ with geometric deformation x and matter coordinate y, unit inertia, and identical updates on successive dependency layers. Put
$$
 K=\begin{pmatrix}1&g\\g&2\end{pmatrix},\qquad C=I-K/2,\qquad
 S=\sum_n\left(\tfrac12|q_{n+1}-q_n|^2-\tfrac12q_n^TKq_n\right).
$$
Interior variation gives $q_{n+1}=2Cq_n-q_{n-1}$. Two initial slices determine the solution. This local action is symmetric in the interior equations, with propagation direction chosen by the initial data. For $g=0,1/2$, the eigenvalues of K lie in (0,4), so the canonical map is stable. A clock unit and spatial conversion of x into length remain supplied. A fundamental metric giving the same records remains possible.

Define $U_j=\sin(\pi j/2)$ and $h_n=U_n y_1-U_{n-1}y_0$. For $n\ge1$,
$$
 y_n=h_n-g\sum_{m=1}^{n-1}U_{n-m}x_m,\qquad
 F_n=-g y_n=-g h_n+\sum_{m=1}^{n-1}A_{nm}x_m,\qquad
 A_{nm}=g^2 U_{n-m}1_{m<n}.
$$
Induction uses $U_1=1$ and $U_{j+1}=-U_{j-1}$. This elimination holds the initial pair fixed. The single-history term $x^TAx/2$ gives the symmetric part. Its force at 1 has susceptibility $g^2/2=1/8$ to the future $x_2$ at g=.5. The retarded force gives zero. An ordinary scalar Hessian in these x variables cannot equal A when g is nonzero.

Instead use average history X and difference history D, independent until variation. With $X_0,X_1$ fixed, vary the doubled functional
$$
 S_{\rm d}=\sum_{n=1}^{N-1} D_n\big[X_{n+1}-X_n+X_{n-1}-F_n[X]\big].
$$
Variation in D enforces each new step. Variation in X admits $D=0$, including the final endpoint. Read the physical solution there. This response functional enforces the equation. Its existence alone guarantees neither energy conservation nor a quantum state. Both require further structure.

## Physical ledger and rival phases

The conserved edge energy is
$$
 E_n=\tfrac12|q_{n+1}-q_n|^2+\tfrac12q_n^TKq_{n+1}
 =\tfrac12|p_n|^2+\tfrac12 q_n^T(I-C^2)q_n,\qquad p_n=q_{n+1}-Cq_n.
$$
With operator variables symmetrize edge products. For the two free edge terms obtained using the diagonal of K, $E^x_n-E^x_{n-1}=-g y_n(x_{n+1}-x_{n-1})/2$ and similarly with x and y interchanged. Their sum cancels the increment of $g(x_n y_{n+1}+y_n x_{n+1})/2$. Eliminating y stores this interaction and matter energy in the history and its initial data.

Clamp x to zero before release with $x_0=x_1=y_0=0$ and $y_1=\pm1/2$. Both preparations have energy 1/8 and identical linear susceptibility. The reservoir paid that initial energy. The hidden launch phase differs. Relative to zero drive they give $x_2=\mp1/4$ at g=.5. Opposite signs persist at step 64 with magnitude .068316. A prior signed momentum measurement on another identically prepared copy would distinguish the pair. Omitting interaction energy produces an apparent energy surplus 1/32 at the first transfer. The maximum missing magnitude reaches .035132. All four releases including g=0 agree exactly with retarded elimination, energy conservation and reversal in rational arithmetic.

## A quantum cost fixed by the retarded term

In canonical variables the step is $(q,p)\mapsto(Cq+p,(C^2-I)q+Cp)$, symplectic because C is symmetric and commutes with its square. For a product preparation in $q_0,p_0$ rather than fixed $q_0,q_1$, $y_1=p_{y0}-gx_0/2$. Include the resulting $g^2 U_n x_0/2$ initial term in F. The remaining free noise is
$$
 \eta_n=-g[\cos(\pi n/2)y_0+U_n p_{y0}],\qquad
 [\eta_n,\eta_m]=-i\hbar g^2 U_{n-m}.
$$
Thus the covariance determinant on adjacent noise records is at least $\hbar^2g^4/4$ by the canonical uncertainty inequality. This bound concerns the quantum state ensemble, without simultaneous sharp measurement of both quadratures. At fixed $x_0,p_{x0}$ the contribution of $y_0,p_{y0}$ to $(x_1,x_2)$ has rows $(-g/2,0),(-g/2,-g)$ and determinant $g^2/2$. The x contribution has rows $(1/2,1),((g^2-1)/2,1)$ and determinant $1-g^2/2$. Deleting free matter operators leaves $[x_1,x_2]/(i\hbar)=7/8$ at g=.5. A commuting random drive cannot repair the missing bracket.

For ℏ=1 start with the uncoupled x ground state and mean y occupation 0 or 1 in the uncoupled thermal oscillator. The retarded A is identical. At g=.5 the noise determinants are .015625 and .140625, and $\operatorname{Var}(x_2)$ is .670453 or .982953. Turning on g changes the canonical energy through $I-C^2$. For the centered product input the mean change is $-g^2\langle x_0^2+y_0^2\rangle/8$ relative to the uncoupled preparation. The switch receives that energy. Conservation holds after release. Full commutators and reversal passed the 64-step numerical gate. No thermalization, physical clock, covariant gravity or measurement efficiency follows from this chain.
