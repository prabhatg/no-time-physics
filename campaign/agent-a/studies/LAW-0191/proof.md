# What the physical pair can weigh

[Protocol](protocol.md) · [Parent action](../LAW-0190/stability.md) · [Finite bounds](bounds.csv) · [Independent check](independent.py) · [Smaller disk and large N](cap/README.md)

## Claim and domain

For the original disk action, at each **fixed** positive replica count, let $M=2\operatorname{asinh}m$ tend to zero in face units. For any fixed $0<r<2$, the total local positive spectral weight of the normalized neutral flavor operator at energies $\le rM$ is $o(M^4)$. This is an analytical implication with explicit assumptions below. It is uniform in the gauge coupling and every positive contact, including both LAW-0190 trajectories. The comparison scale is twice the **bare free line energy**. At finite charge we do not know the physical two-charge edge. The conclusion applies to a mobile branch with appreciable overlap, even when its detailed dispersion is unknown.

Take finite Dirichlet principal restrictions, no symmetry-breaking sources, then an infinite time and spatial exhaustion. Use exterior zero corner fields, retaining the face transports at cut edges. All entry bounds below hold before the limit. For the spectral consequence assume a stationary positive-transfer vacuum limit, as from symmetric open time boundaries and positive slabs in the parent. The spatial momentum reading further assumes spatial translation invariance. We give no uniqueness theorem for these limits. A periodic finite box with a massless comparison zero mode would require another argument.

## Two contractions in one state

Each corner has two complex charged N-vectors. Use the parent's compact half-grid links, face averages, $H_U=(m^2+3/2)I-K_U$ and gauge weight $\exp[-N\beta_0\sum(1-\cos F)]$. Each path matrix element is dominated by its flat value, so $|K_U|\le(3/2)P$ entrywise with P the product of four independent lazy unit steps of probabilities $(1,4,1)/6$. Conjugate the auxiliary convention if necessary. Write

$$
S=\operatorname{diag}(\sigma),\quad
G=\begin{pmatrix}H_U&-S\\-S^\dagger&H_U\end{pmatrix}^{-1},\quad
p(u)=e^{-N[u/g+\lambda f(u/m^4)]},\quad
f(a)=-\log(1-a)-a .
$$

Use flat complex area, $u=|\sigma|^2<m^4$, $\lambda=1$ (the estimate allows any $\lambda\ge0$). The block is positive by the mass gap and the disk, with strict slack from Dirichlet killing even on its closed boundary. Conditional on U, the density of σ is proportional to $(\det G)^N\prod p(u_i)$. Write brackets for this conditional average. Set $Q_x=G_{12}(x,x)$ and $O_x=\sum_a\phi_{2a}^*(x)\phi_{1a}(x)/\sqrt N$. Relative phase symmetry sets the mean to zero. Gaussian contraction gives

$$
 C_{xy}=\langle G_{11}(x,y)G_{22}(y,x)\rangle+N\langle Q_x\overline Q_y\rangle .
$$

Dropping the second term would discard the correlation that can carry binding. For $\lambda=1$ differentiate the density with respect to $\bar\sigma_z$, multiplying first by $\bar\sigma_y$. With $V'=1/g+\lambda f'(u/m^4)/m^4$ this gives the contact equation

$$
 N\langle\bar\sigma_y(V'_z\sigma_z-Q_z)\rangle=\delta_{yz}.
$$

For bounds use $\tau(u)=\int_u^{m^4}p(w)dw/p(u)\le m^4$ by monotonicity. The numerator vanishes at the rim and its Wirtinger derivative is $-\sigma p(u)$. Integration by parts therefore gives the following identity including the determinant derivative

$$
 \langle\sigma_z h\rangle=\langle\tau_z(\partial_{\bar\sigma_z}h+NQ_z h)\rangle,\qquad
 \partial_{\bar\sigma_z}G_{ab}(i,j)=G_{a2}(i,z)G_{1b}(z,j).
$$

[Two-site integration](stein.py) checks both products, the contact and its deletion. The finite check is numerical. A first diagnostic used a wrong second flavor index in the diagonal test and failed. The corrected rank-one calculation agrees with the independent Gaussian integrals at both quadrature orders.

## Bounds before any averaging over links

Write $P_U=H_U^{-1}$. On the infinite flat lattice let A be its zero-connection kernel, D its massless counterpart, and let $D_t=D(t,\mathbf 0)$, similarly for A. Define

$$
 F=(A*D)(0),\quad B_0=(A*A)(0),\quad v=m^2F,\quad L=D_0+Nv .
$$

The positive path series gives $|P_U|\le A$. In the flavor expansion the paths with j switches cost at most $(m^2)^j A^{*(j+1)}$. Their sum is D and the off-diagonal blocks require at least one switch. Thus $|G_{ab}|\le D$ and $|G_{12}|,|G_{21}|\le D-A=m^2 A*D\le v$. The last inequality follows from the nonnegative Fourier transform. The transient walk gives $D(x,z)D(z,y)\le D_0D(x,y)$ by counting visits to y after the first hit on z. Indeed $D(x,z)/D_0$ is the hitting probability. The spatial Fourier representation below bounds each kernel by its value at zero spatial displacement, decreasing in absolute temporal lag.

Expand $G_{1b}(x,y)=\delta_{1b}P_U(x,y)+\sum_z P_U(x,z)\sigma_zG_{2b}(z,y)$. Apply the identity once. For $b=1$ the derivative costs $D_0D(z,y)$ and the determinant costs $NvD(z,y)$. Hence $|\langle G_{11}\rangle-P_U|\le m^4L(A*D)\le m^2LD$, also for flavor two. With a second factor $G_{22}(y,x)$ present, hitting that factor costs at most $D(z,y)D(y,z)D(z,x)\le D(z,y)D_0D(x,y)$. Including the estimate on the first unexpanded term, for a temporal separation t,

$$
 |\langle G_{11}(x,y)G_{22}(y,x)\rangle-|P_U(x,y)|^2|
 \le m^2(2L+D_0)D_t^2 .
$$

For $Q_x$ expand with $b=2,y=x$ and keep $\overline Q_y$ as spectator. Differentiating $G_{22}(z,x)$ costs $D_0(D-A)(z,x)$, the determinant costs $NvD(z,x)$, and the spectator has modulus at most v. Differentiating the spectator costs $D(y,z)^2$. Write $T(z)=A(z)D(z)$ pointwise, of total mass F. Then $D^2\le2T+v^2$. In the convolution of two T factors at least one time displacement is at least $h=\lceil t/2\rceil$, so $(T*T)(x-y)\le2F D_h^2$. Combining terms,

$$
 N|\langle Q_x\overline Q_y\rangle|
 \le Nm^4\{[D_0(F-B_0)+Nv F]v+4F D_h^2+v^2F\}.
$$

These inequalities survive averaging over **any** positive marginal on U. Only the final spectral interpretation needs reflection positivity. They give a necessary condition even if the physical electric response is selected exactly by a separate experiment. They neither compute that response nor assume a perturbative relation to the bare coupling.

## Why the result extends below every fixed fraction of the bare edge

At fixed $c>0$, take $t=\lceil c/M\rceil$. The symbol $H_0(k)=m^2+\frac32[1-\prod(2+\cos k_\mu)/3]$ has a single quadratic minimum, so $F=O(1+|\log m|)$ by radial integration in four dimensions. For $b=\prod_{i=1}^3(2+\cos k_i)/3$ integrate out the time frequency to obtain

$$
 A_t=\int\frac{d^3k}{(2\pi)^3}\frac{2 e^{-Et}}{b\sinh E},
 \qquad E=2\operatorname{asinh}\sqrt{[m^2+1.5(1-b)]/b}.
$$

The integration is the decaying solution of the tridiagonal temporal inverse at fixed spatial momentum. The massless version gives $D_t=O(t^{-2})$ since $E\gtrsim |k|$ and $b\ge1/27$. Consequently both error bounds divided by $M^4$ tend to zero at fixed N, even for $N m^2(1+|\log m|)^2\to0$. Change variables $k=M u$. Since $E\gtrsim\sqrt{M^2+|k|^2}$ uniformly for small m, an integrable exponential dominates for each c. Then

$$
 \lim A_t/M^2=\int_{\mathbb R^3}\frac{2e^{-c\sqrt{1+u^2}}}{\sqrt{1+u^2}}\frac{d^3u}{(2\pi)^3}\le C e^{-c}\quad(c\ge1)
$$

with C independent of c by factoring out $e^{-c}$ at $c=1$. At trivial links this leading comparison saturates. Let W denote the local positive spectral measure. The site vector has spatial norm one, flat momentum measure $d^3p/(2\pi)^3$ and transfer powers at lag t. Thus $W([0,rM])e^{-rMt}\le C_{xy}$ after gauge averaging. Taking the upper limit in m gives $W/M^4$ bounded in limsup by $C^2 e^{-(2-r)c}$. Send c to infinity **last**. This establishes the claim. The order of limits is different from a saddle at infinite N.

For a pole with coefficient $Z(p)/(2E(p))$, its integrated Z below that cut is therefore $o(M^5)$. A nonzero limiting fraction of a ball of radius M with $Z\gtrsim M^2$ there is excluded. A single momentum, a source rescaled with m, a vanishing residue or a dressed threshold above this window can escape. In particular a weak-binding model with an independently fixed physical mass cannot be identified with this bare trajectory without checking mass matching and overlap.
