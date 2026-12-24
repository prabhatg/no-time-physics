# Heat through a wall and charge out of a droplet

## Model and channels

Use the cold canonical fields of [LAW-0467](../LAW-0467/interior.md) in flat 3+1 dimensions. For $X\propto f e^{-iwt}$ and neutral field s use amplitudes in units v, frequencies in units $\mu$, and lengths in units $1/\mu$. Set $\hbar=c=k_B=1$. The scaled potential is

$$
V=\tfrac12 m f^2-\tfrac12 d f^4+\tfrac14 f^6+
\tfrac12(l-f^2)s^2+s^4/12,\qquad (m,d,l)=(1.5,1,1).
$$

A has $s=0$. B has ordered s. For a planar interface choose the zero-pressure bulk $x=f^2=(3+\sqrt{33})/4$, $s^2=3(x-1)$ and $w^2=1+(x-1)^2(x-3)/(2x)$. [waves.py](waves.py) solves $f''=V_f-w^2 f,\ s''=V_s$ from vacuum to bulk on $[-24,24]$ with $\int f^2 dz=24x$ to fix translation. The inferred $w=0.8591351352$ agrees with the bulk value. The first integral $f'^2+s'^2=2V-w^2 f^2$ holds to $2\times10^{-7}$. A sharp discontinuity is a separate matching control.

Take charged radial and phase quadratures $a\cos\nu t-i b\sin\nu t$ in the rotating frame and a neutral quadrature $c\cos\nu t$. After Fourier decomposition at tangential momentum p, the linear system is $Y''+K Y=0$ with $Y=(a,b,c)$,

$$
K=(\nu^2-p^2)I+
\begin{pmatrix}
g+4d f^2-6 f^4 & 2w\nu & 2fs\\
2w\nu & g & 0\\
2fs & 0 & -l+f^2-s^2
\end{pmatrix},
\qquad g=w^2-m+2df^2-\tfrac32 f^4+s^2.
$$

The exterior labels $+,S,-$ have charges $+1,0,-1$ and squared normal momenta $(\nu\pm w)^2-m-p^2$ and $\nu^2-l-p^2$, with positive lab energies whenever open in the tested bands. At p zero for the cold wall, the neutral threshold is 1 and the antiparticle threshold is 2.08388. The mixing $2fs$ vanishes identically on A. Above the antiparticle threshold A can still exchange two units through its rotating charged quadratures.

The real symmetric matrix conserves the spatial Wronskian. A symmetric flux-normalized S is reciprocal for this reduced problem. A rotating background is not generically time-reversal invariant. Reversing a physical rotation also exchanges particle labels. This reciprocity must be rechecked for gauge fields, absorption and new couplings.

## Independent matching and numerical checks

For the sharp wall form the outgoing wave-number matrices by taking the principal square roots of the two K matrices, retaining imaginary roots. Stack the open eigenvectors, each times $\sqrt{k}$, as C. Continuity of field and derivative gives $S=2C^T(\sqrt{K_L}+\sqrt{K_R})^{-1}C-I$. The smooth calculation uses a banded Numerov system in $(I+h^2 K/12)Y$ with the discrete outgoing lead phase $\cos\theta=6/(1+h^2k^2/12)-5$ and flux factor $\sqrt{\sin\theta}$. Closed channels decay into the leads. A regular s-wave on a sphere uses the same system for r times the perturbations, with zero at the origin, no bulk port and the actual radial boundary solution. The two geometries have different rotations and boundary conditions.

At normal incidence from a neutral wave, the probabilities are

|Geometry and frequency|Positive charge out|Neutral out|Negative charge out|Transmitted|
|---|---:|---:|---:|---:|
|Sharp wall 1.5|0.008439|0.003882|closed|0.987679|
|Smooth wall 1.5|0.001349|0.002518|closed|0.996134|
|Smooth wall 2.5|0.001366|0.001471|0.035086|0.962076|
|B sphere 1.5|0.533387|0.466613|closed|no bulk port|
|B sphere 2.5|0.101626|0.897035|0.001339|no bulk port|

[Raw waves](waves.log) include every incidence direction on the wall at both frequencies. For example the reciprocal bulk-to-neutral probabilities at 1.5 are 0.127059 and 0.869075. Each computed S must pass both unitarity and transpose symmetry within $10^{-7}$. Large finite-sphere conversion can arise from return and interference. We do not infer it by multiplying planar probabilities.

In [LAW-0468](../LAW-0468/lab.md) exact parity may require an opposite-parity partner. For B we assume a localized classical branch with accessible final parity sectors and negligible splitting on the energy resolution used. Linear waves assume a large charge reservoir, small perturbations and negligible recoil per event. A planar support or the massive droplet absorbs normal momentum. In a finite-body calculation the next recoil energy is of order squared momentum transfer over twice the rest mass. Neither a momentum sink nor a pump can create free energy.

## What the reservoirs measure

Count the **whole object** and its interior excitations. Let $e_i=1$ for exterior ports, zero for bulk. Define $z_i$ as the exterior charge, zero on bulk ports for this ledger. Bulk collective modes need not have zero microscopic charge. Their motion remains inside the object. For $i\to j$ put

$$
J=z_j-z_i,\qquad K_h=\mu\nu(e_i-e_j),\qquad \Delta E_{\rm body}=K_h-\mu w J.
$$

For a coherent sphere every channel is external. Thus $K_h=0$ even when $J\ne0$. A rotating object supplies chemical work. A planar transmission counts as deposited heat only if the receiving medium equilibrates it. A closed linear wave calculation cannot assert that equilibration.

At temperature T use $n_i=[\exp(\mu(\nu+w z_i)/T)-1]^{-1}$ for a zero-charge-potential exterior and bulk occupations relative to the condensate. At equal T reciprocity gives

$$
j_Q=\sum_{i<j}|S_{ji}|^2(z_j-z_i)(n_i-n_j)\ \ge 0.
$$

Every term has this sign since occupation decreases with exterior charge. An initially pure neutral beam can have either sign and is not a thermal average. The same expression with $K_h$ gives net inward heat. The exterior energy trace is checked separately for each mode in [flux.py](flux.py). In chemical balance at exterior potential $\mu w$ all occupations coincide and both currents vanish by unitarity. This control needs an extra reservoir condition. A and B at the same charge do not have identical chemical potentials.

Around chemical balance use the two-component mark $d_{ij}=(J,\nu(e_i-e_j))$ with forces $( (\mu w-\mu_{\rm bath})/T_{\rm ext},\,\mu(1/T_{\rm bulk}-1/T_{\rm ext}))$. To first order the dimensionless response is a sum of $|S_{ji}|^2 n(1+n)d_{ij}d_{ij}^T$ over unordered pairs and phase space. It is symmetric and positive semidefinite. In units of the common phase space factor $\mu^3$, the two patches yield $(L_{11},L_{12},L_{22})=(0.003071,-0.004470,0.013188)$ and $(0.000977,-0.001992,0.011844)$. The open-circuit heat response divided by the charge coefficient, $\det L/L_{11}^2$, changes from 2.18 to 7.97. Reciprocity does not fix a universal transport ratio.

## Rate gate

Use the prior illustrative $\mu=0.391486$ GeV, $v=19.0093$ GeV, $Q=q(v/\mu)^2$, q=12,375, T=0.75 GeV and $H=6.6283\times10^{-19}$ GeV. Integrate $\mu d\nu/(2\pi)$ over 1.2–1.8 and 2.4–3.0. The wall includes $\mu^2 d(p^2)/(4\pi)$ up to $p=0.5$. For the sphere take only $\ell=0$ with degeneracy one. Charge contributions from omitted propagating channels cannot cancel the selected current under the stated reciprocity, stationary bath and positive-frequency conditions. The quadrature is numerical, not an interval proof. Coupled nonlinear channels and a depleted bath need their own calculation.

For the wall the two patches give an outward current density $7.22\times10^{-5}$ GeV³, net inward heat $-4.27\times10^{-5}$ GeV⁴, and differential heat conductance per area $4.09\times10^{-4}$ GeV³ by varying bulk temperature at fixed exterior occupations. The finite heat flow at equal temperature is driven by chemical imbalance. Estimate heat relaxation with the B half-density radius $R=28.42$ GeV⁻¹ for area and a proxy heat capacity $C=3(2\pi^2/15)(4\pi R^3/3)T^3$ for three relativistic bosons. These are supplied extrapolations, not a derived bulk equation of state. At fixed background the patch gives

$$
H\tau_{\rm heat}=2.56\times10^{-14},\qquad H\tau_{1\%}=2.64\times10^{-13}.
$$

Heat can relax before losing 1% yet the charge is still far too mobile for a Hubble interval. Their ratio is 0.097 in this proxy. If all rates were multiplied by a common attenuation g, the inequalities require $2.56\times10^{-14}<g<2.64\times10^{-13}$ for this local comparison. No such attenuation was derived. A separate aperture of that size would change the model.

[Dynamic test](dynamic.log) uses the LAW-0469 leading common thermal potential $m=1.5-9y+36y^2$, $d=1-9y$, $l=1-y$, $y=T^2/(12v^2)$. Recompute stationary profiles, momenta and current as q decreases. Integrate $(v/\mu)^2dq/j_Q$ over the first 1% loss, keeping T fixed over that small fraction of an expansion time. Refining step 0.125 to 0.08, quadrature order 48 to 96 and charge intervals four to eight gives

|Branch, q|Coarse time in seconds|Finer time in seconds|Finer $H\tau$|
|---|---:|---:|---:|
|A, 1,277.456|$9.18\times10^{-17}$|$9.21\times10^{-17}$|$9.28\times10^{-11}$|
|A, 12,375|$1.66\times10^{-15}$|$1.67\times10^{-15}$|$1.68\times10^{-9}$|
|B, 12,375|$2.14\times10^{-17}$|$2.14\times10^{-17}$|$2.16\times10^{-11}$|

The [cold controls](flux.log) also vary mesh, integration order and both endpoints of the previously predicted mixed strip. The first percent exceeds the 106-unit width at 12,375. A 1% clock is not an evaporation lifetime. The claim requiring retention through the transition has already failed. We do not extend the local loss rate to a time of complete destruction. No halo prediction follows. Confinement, reabsorption of emitted particles, nonlinear dressing or an absent thermal exterior could change the result. A mechanism enforcing such conditions is missing.
