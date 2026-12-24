# A face rule, its counterexample and a conditional spin-2 construction

## 1 · What actually glues

Use #979's spatial cells, unit pitch and half-step, with oriented shared links. A spatial region R has charge $Q_R=\sum_{\partial R}F_f$ for an outward oriented register F. A spacetime slab also has end caps and a transfer register I. Require $Q'_R-Q_R+\sum_{\partial R} I_f=W_R$ with a signed source exchange W. The neighbor reads the **same** number with opposite sign. Summing eliminates the interior face at every step. Separate copies with independent zero points are insufficient. This is an incidence identity for each component of energy and momentum. It prescribes no value for a face.

[Lean](Work.lean) verifies the two-patch and eight-entry sums, time differences and an arbitrary cancelling source pair. In particular a nonzero kick $\lambda(u+v)^3(a+b)$ from any rational two-mode sample and generator is deposited with the opposite sign. This proves cancellation whatever the mixed Fourier phases. [faces.py](faces.py) uses the #981 phases, rationalizes samples and generators to $10^{-9}$, and checks the exact deposit for two nonzero couplings. Separately the floating Fourier check gives the old odd-torque contrast $\sqrt2$ against zero. Both glue. A phase charge cannot be promoted to translation by cancelling its bookkeeping entries.

For an interior quadrupole use second differences of a centered point record, with opposite x and y signs. In one dimension the three coefficients $f,-2f,f$ have zero mass and dipole and second moment $2f$. Lean verifies this and the time-difference identities. In three dimensions let D be a centered derivative, $T=\mathrm{diag}(1,-1,0)\delta$, and use $\rho=aD_iD_j T_{ij}$, $j_i=-\dot a D_jT_{ij}$, $\sigma_{ij}=\ddot a T_{ij}$. Forward time differences at the same reference step commute. These signed perturbations obey both continuity equations for any sequence, including a forced one. The code checks 19 changes, quadrupole $4a$, and zero monopole and dipole. The formal proofs address components of the face algebra. They do not construct a full interacting spacetime evolution.

### First failure at gate 2

Even the wave transfer can be explicit. On the eight-cell ring set $m_i=(z_i+x_i)/2$ for new and old real characteristic amplitudes. Advance by

$$
 z_i-x_i=-s h(m_{i+1}-m_{i-1})/2,\qquad s=\pm1 .
$$

Multiplication by $2m_i$ gives a balance for $x_i^2$ with right flux $s m_i m_{i+1}$. Sum characteristics for energy, take the difference for momentum. These identities hold for arbitrary input and any matching exchange term with a second reservoir. A midpoint force contributes $2h m_i f_i$, so debit this actual work from the driver. In [48 exact rational updates](faces.log) the two four-cell patches agree including a nonzero through flux. This particular implicit solve is global.

Use the very same scalar amplitudes to give both transverse arms equal strain. This breathing mode carries positive energy and passes every cancellation. For example the source-free scalar action $(\dot b^2-v^2|\nabla b|^2-m^2b^2)/2$ has the usual conserved stress and dispersion $\omega^2=v^2k^2+m^2$. A breathing response $h_{xx}=h_{yy}=b$ for propagation along z is an allowed detector coupling. A local scalar can be added alongside a tensor sector, sharing the same face orientations. A scalar density and current can even source the corrected surface charges below. **The strong necessity claim ends here.** The solver produces both massless and massive witnesses. Excluding them requires extra information.

## 2 · A stronger rule that removes the scalar

The remaining sections are conditional. Assign each face two vector responses $En,Bn$ linear in its normal n. Test them against dilations and rotations on arbitrarily small empty regions. If constant test vectors measure no enclosed source we have zero divergences. If all rigid rotations and isotropic dilations also have zero work, the antisymmetric parts and trace vanish, by localizing the divergence theorem. Impose these tests on **both** fluxes. These are local requirements on vacuum records over and above gluing. They select symmetric trace-free (STF) moments. With k along z at nonzero derivative symbol the third row and column vanish, leaving $E_{xx}=-E_{yy}$ and $E_{xy}$, and similarly B. A transverse rotation acts with twice its angle.

Use flat oriented 3-space, common time, $c=4\pi G=1$. The symmetric curl C is the symmetrized ordinary curl down each column, D now denotes the STF symmetric gradient. Take vacuum evolution $\dot E=CB,\ \dot B=-CE$. This is the familiar linear spin-2 curvature system. Each column curl is already symmetric on transverse STF fields, $C^2=-\Delta$ there, and the first-order equations pair E and B. There are two propagating polarizations with $\omega^2=k^2$. No independent trace mode or longitudinal wave survives in this chosen sector. This counting excludes homogeneous modes and zeros of a lattice difference. Isotropy, parity, the field content and front speed are inputs.

## 3 · Couple moving sources without inserting a tensor propagator

Write $\sigma=S+pI$ for symmetric spatial stress, $\mathrm{tr}\,S=0$, and impose $\dot\rho=-\nabla\cdot j,\ \dot j=-\mathrm{div}\,\sigma$. In a restricted first-derivative ansatz require

$$
\begin{aligned}
\mathrm{div}\,E&=a\nabla\rho+b\nabla p+d\,\mathrm{div}\,S,&
\mathrm{div}\,B&=e\,\mathrm{curl}\,j,\\
\dot E&=CB+fDj+h\dot S,&
\dot B&=-CE+lCS .
\end{aligned}
$$

Use $\mathrm{div}\,C=\mathrm{curl}\,\mathrm{div}/2$ and $\mathrm{div}\,Dj=\Delta j/2+\nabla\mathrm{div}\,j/6$. Comparing independent derivatives gives

$$
 b=0,\qquad h=d,\qquad f=e,\qquad a=-2e/3,\qquad l=d-2e .
$$

Choose the common charge normalization $e=-1$. The divergence of $E_0=E-dS$ is $2\nabla\rho/3$. The remaining d is a contact convention. Use d=−1 for the Weyl convention. In empty space all d agree. For static conserved stress, set $P=I-\hat k\hat k^T$, $\Lambda S=PSP-P\,\mathrm{tr}(PS)/2$. The solution decaying at infinity is

$$
 E_d=(\rho-3dp/2)(\hat k\hat k^T-I/3)+(2+d)\Lambda\sigma .
$$

Indeed $S=\Lambda\sigma-(3p/2)(\hat k\hat k^T-I/3)$ and the transverse equation gives the second term. Requiring a static conservative STF Hessian for *every* such stress selects the readout $E_{-2}=E_0-2S$ with active density $\rho+3p$. This implies $\Delta\Phi=\rho+3p$ after fixing the trace and a decaying boundary condition. A point mass gives $\Phi=-Gm/r$ in physical units and attraction for acceleration $-\nabla\Phi$. This uses a reciprocal test-body law. It does not derive G.

### Surface charges on cuts through matter

For arbitrary cuts define the improved face matrices

$$
 F^E=E_0-2\rho I/3,\qquad F^B_{ij}=B_{ij}+\epsilon_{ijk}j_k.
$$

Each has zero divergence including in matter. Differentiate the weights, using the symmetry of B and tracelessness of $E_0$, to obtain

$$
 M_R=-\tfrac12\oint x\cdot F^E n\,dA,\qquad
 b\cdot P_R=-\tfrac12\oint (b\times x)\cdot F^B n\,dA
$$

for any constant direction b. The volume values are $\int_R\rho$ and $\int_R b\cdot j$. Translation of the origin drops out. Exterior faces need only E,B. An interface through matter also requires the source terms. A translating regulated density $\rho(x-vt)$, $j=v\rho$, $\sigma=vv^T\rho$ gives $P=Mv$. It is the conserved continuum current that gives this answer. The eight-cell lattice still has the sine-generator ambiguity.

For centered differences use the face value $[w_i\cdot F_{i+1}+w_{i+1}\cdot F_i]/2$ in each normal direction with the two adjacent values of the weight and flux column. Subtracting the left face gives exactly $w\,D F+(D w)F$. Lean verifies this identity. Linear weights differentiate exactly away from the periodic seam. [The packet study](packet.md) tests surfaces through nonzero stress and explains why a finite-spacing propagation problem remains.
