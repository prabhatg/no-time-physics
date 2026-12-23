# Can a passive local store retain the predicted wave law?

**Three different locality tests give three different answers.** We use the fixed return spectrum [from LAW-0441](../LAW-0441/memory.md). In Laplace frequency s, write $m(s)=\int s\tau/[\lambda(\lambda+s\tau)]\,d\mu$ for the excess modulus. Here $\lambda$ denotes a relaxation rate in tick units, independently of the kinetic parameter in [the balance law](balance.md). At positive angular frequency use $s=0^+-i\omega$ so that $-\mathrm{Im}\,m>0$. Fix the low-frequency tensor speed to c for the transfer test. None of the arguments below sets the strength of the memory.

## 1. The second-order spatial correction fails

For $k\ne0$, $P=I-kk^T/k^2$. Define the trace-free transverse projector on symmetric matrices by $\Lambda J=PJP-P\,\mathrm{tr}(PJ)/2$. The local spatial Einstein operator is

$$
GJ=\tfrac12 k^2[PJP-P\,\mathrm{tr}(PJ)].
$$

The apparent inverse powers cancel. To see uniqueness at this derivative order, take the five terms $ak^2J+bk^2 I\,\mathrm{tr}J+d I(k^TJk)+e\,kk^T\mathrm{tr}J+g[k(Jk)^T+(Jk)k^T]$. Transversality gives $a+g=b+e=d+g=0$. Reciprocity gives $d=e$. The transverse trace eigenvalue is $(a+2b)k^2=-ak^2$. Thus the only such spatial operator is proportional to G. It is positive on the two shears, negative on the transverse trace and zero on longitudinal fields.

Multiplying G by m preserves the divergence identity but a passive shear now gives **negative absorbed work** on transverse expansion. Projecting the drive to vacuum would conceal this. Even conserved external perturbations can excite the problem. With lapse and shift zero take $h=LF(x)\cos\omega t$ for a smooth compact F, $p=(\dot h-I\,\mathrm{tr}\dot h)/(2a)$ in the notation of the balance law. Define $\rho=R/(2ag), j=-\mathrm{div}\,p/g$ and $\sigma=[\dot p+b(1+m*)G h]/g$. These sources obey both continuity equations by differentiation. In Fourier space $L$ gives $k^2P$, the negative eigenvector. The inertial work averages to zero over a cycle. The dissipative term has the wrong sign. This is a signed small-signal source test, without a full material realization.

## 2. A transverse spatial response costs extra derivatives

For an isotropic parity-even reciprocal response with only transverse traceless output, the multiplier is $f(k^2)\Lambda$. The four-k term is $k_i k_j k_l k_m/(2k^4)$. Equivalently, a quadratic trace-free multiplier in the five-term construction forces all coefficients to vanish. Thus the first nonzero even local polynomial has order four,

$$
K_4J=k^4\Lambda J=AJA-A\,\mathrm{tr}(AJ)/2,\qquad A=k^2I-kk^T.
$$

This operator is globally positive by Fourier decomposition. With $\tau\dot q=h-\lambda q=r$, a memory force $K_4 r/\lambda$ has integrated storage $\langle r,K_4 r\rangle/(2\lambda)$ and dissipation $\tau\langle\dot q,K_4\dot q\rangle$. Sum over the return measure. This uses a spatially coupled energy functional. It does not supply a separate positive heat meter at each site.

**Independent positive local stores impose a stronger condition.** If $K=\sum B_i^\dagger B_i$, every local row must separately annihilate longitudinal and pure trace inputs. Otherwise a positive square would remain on a null input. A row is a symmetric matrix polynomial $B(k)$ with $Bk=0$ and $\mathrm{tr}B=0$. [Z3](solver.py) equates each monomial coefficient exactly for degrees zero through three with no isotropy assumption on individual rows. Degrees 0, 1 and 2 give only zero. Degree 3 admits a witness. By decomposing into homogeneous parts this excludes local polynomial square factors of $K_4$ with positive constant weights. It does not exclude constrained auxiliary fields or nonpolynomial factors.

For a constructive cubic row family, let $CJ=(i[k]_\times J-Ji[k]_\times)/2$, the symmetrized curl. The operator $B=2CG$ is a normalization of the linearized Cotton tensor. In the frame $k\parallel z$, C annihilates both scalars and has squared eigenvalues $k^2$ on the shears and $k^2/4$ on the two vector components. Therefore $B^\dagger B=k^6\Lambda$. This supplies a local square realization at sixth order. [Numerical checks](modes.log) use three wave vectors.

**Consequence for the measured quantity.** Normalize the extra derivatives using the same assumed grain $\ell=3.3881458981\times10^{-35}$ m. The shear equation with extra term $c^2\ell^{2j}k^{2+2j}m$ gives, at weak coupling on the unperturbed wave shell,

$$
X_{2+2j}=X_2(\omega\ell/c)^{2j},\qquad X_2\propto f^{3/2}.
$$

At 100 Hz and 400 Mpc the old exponent is 0.05759. Integrated passivity with the minimal TT polynomial gives $2.90\times10^{-82}$ and independent cubic drives give $1.46\times10^{-162}$. Their frequency powers are 7/2 and 11/2. The normalization is conditional. Larger independent scales change the comparison. Neither higher-order continuum equation has a finite high-frequency cone if extrapolated. A finite mesh has a finite dependence radius per update, with a separate stability and conversion cost. For an illustrative maximal symbol $k^2=12/\ell^2$ the sixth-order leapfrog sufficient bound is $c\delta t/\ell<0.0390$. This is not a proof of a shared physical signal speed.

## 3. A different local hypothesis with a vector signal

The mathematical reviewer proposed a way outside the strictly spatial TT class. Couple a passive memory to **the curl of the physical strain rate**. A longitudinal gauge shift cancels in $v=\dot h-\mathrm{symgrad}(\mathrm{shift})=2a(p-I\,\mathrm{tr}p/2)$, with symgrad denoting the sum of both derivatives. Under a normal gauge change v changes by a Hessian, which C annihilates. This selects a tensor variable to drive the bath. Direct optical or matter damping is absent by model choice. Universality of the source charge alone neither enforces nor forbids such selectivity.

Let $Z(s)=m(s)/s=\int\tau/[\lambda(\lambda+s\tau)]d\mu$. In physical time use

$$
\dot q_\lambda=Cv-\lambda q_\lambda/\tau,\qquad
\dot y=\int q_\lambda/\lambda\,d\mu,\qquad
\Pi=p+(b/2)C^\dagger y .
$$

Use $\Pi$ in the momentum balance and evolve $\dot\Pi=-bG+Ln+g\sigma$ as before. Since $\mathrm{div\,div}\, C^\dagger=0$, the scalar propagation identity is unchanged. In the p equation the new stress is $-(b/2) C^\dagger Z C v$. Integrated auxiliary energy $(b/4)\int\|q_\lambda\|^2/\lambda\,d\mu$ has rate equal to the power removed from the wave minus $(b/2\tau)\int\|q_\lambda\|^2d\mu$. Heat can be credited to a bath. A covariant completion including that bath's own stress and fluctuation spectrum remains open.

For a shear the equation gives $s^2+c^2k^2[1+m(s)]=0$, recovering the previous propagation law. For a vector component V with one longitudinal index it predicts

$$
\frac{p_V}{\Pi_V}=\frac{s}{s+c^2 k^2 Z(s)/4}.
$$

Since $\mathrm{Re}\,Z>0$ for $\mathrm{Re}\,s>0$, the vector denominator has no unstable root there. For a persistent current at fixed nonzero k the low-frequency ratio tends to zero. The estimate $s_*\sim[c^2 k^2 C_0\sqrt\tau/4]^{2/3}$, $C_0=6^{3/2}/(4\pi)$, gives an inverse scale of 6.8 s at $1/k=1$ cm and about 118,000 years at Earth radius. A Fourier component at rest in the bath is assumed. Source motion, switching history and a finite low-rate cutoff matter. These are crossover scales, not established decay times or predictions for an existing instrument. A direct search would need a source-current model and an independently calibrated frame-dragging readout.

This branch pays two prices. It couples to vector currents as well as tensor radiation, and the extrapolated continuum tensor front remains $c\sqrt{1+\chi_0}=1.5863c$ with $\chi_0=1.516386$. Thus it fails the strict H6 front requirement. There is no complete surviving common-cone theory here. Its [bench test](lab.md) is independently falsifiable without relying on a fit to gravitational waves.
