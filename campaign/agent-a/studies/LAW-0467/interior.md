# A different state inside the same charge

## Why the hot proposal changes the cold ground state

Write $f=F/v$, $s=S/v$, $x=f^2$ and $k=g/\lambda$. Measure lengths in $1/\mu$, energies in $v^2/\mu$, charges in $(v/\mu)^2$. For homogeneous fields minimize the neutral potential first. The minimum is $s=0$ for $x\le1$ and $s^2=k(x-1)$ above it. The energy cost of charge in a large ball follows from the minimum of $2V/F^2$. Above the boundary the dimensionless square is

$$
h^2=\frac{2V_{\min}}{\mu^2 F^2}=1+\frac{(x-1)^2}{2x}(x-k).
$$

At $k=9/2$, $4x h^2=(x-3)^2(2x-1)$. At larger k the proposed vacuum loses to $x=3$. Below this k the empty state is the unique zero of the potential. But inverse thermal ordering requires $k>3/2$. Therefore **all allowed members of this scale relation have a cold configuration below the old bulk charge cost**. For any $1<x<k$, $h<1$. This is independent of the portal cutoff and the observational target.

At $k=3$, the derivative has sign set by $(x-1)(2x^2-3x-3)$. Its minimum above one is at $x=(3+\sqrt{33})/4$. This gives $|s|=1.8864$ and $h=0.859135$. The older value $h=1$ and its zero incremental trace criterion applied to a constrained branch. They cannot be imported as statements about the preferred phase. For example, with $U=V_{\min}/(\mu^2v^2)$ the adiabatic sound speed squared on the relaxed branch is $x U''/(2U'+x U'')$ where derivatives are in x. At the new minimum this gives 0.69769. The relaxed branch has $U''=1.5x-2.5$. Recheck the sound speed before using a laboratory analogue based on 1/3.

## Finite radius can prevent ordering

Use $r=\mu r_{\rm phys}$ and $w=\omega/\mu$. The two classical radial equations with regular centers and vanishing exterior are

$$
\begin{aligned}
 f''+2 f'/r&=f(1.5-2f^2+1.5 f^4-s^2-w^2),\\
 s''+2 s'/r&=s(1-f^2+s^2/3),\\
 Q&=4\pi w\int_0^\infty f^2r^2\,dr.
\end{aligned}
$$

On the original branch a small neutral perturbation decouples. Its first angular momentum channel is the s-wave since higher channels add $\ell(\ell+1)/r^2$. For $u=r\,\delta s$ the operator is

$$
L_0=-d^2/dr^2+1-f(r)^2,\qquad u(0)=0.
$$

Local negative curvature does not imply a negative eigenvalue. At the LAW-0465 charge the central $f^2=1.10058$ but the lowest eigenvalue is **positive**. The eigenvalue changes sign on the computed continuation near 14,624. This is a statement about the new neutral direction. It does not prove full dynamical stability in every channel.

## Compare at equal total charge

[base.py](base.py) adapts LAW-0465 with a seed approaching the exact inner stationary value. A direct use of the older seed hit the mesh cap near thin walls. The regular center expansion and final tolerance $10^{-8}$ are retained. [cold.py](cold.py) obtains a separate candidate at fixed charge by minimizing a discretization in $rf,rs$ with rotational term $Q^2/(2\int f^2d^3r)$. The minimizer supplies only a seed. A coupled boundary solve adjusts the frequency and solves for cumulative charge. Check $G+3(V-T)=0$ to $2\times10^{-6}Q$, with G the total gradient energy, T rotational energy and V integrated potential. Reintegrate both actions on 16,001 radii. The first center is at 0.001. The matched solutions give $E/Q=1.0735705$ at the crossing with unequal slopes $dE/dQ=w=1.04707$ and 1.02153.

|Test|Coarser|Finer|
|---|---:|---:|
|Energy crossing, outer radii 35 and 42, tolerances $2\times10^{-7}$ and $4\times10^{-8}$|2,153.80511|2,153.80511|
|Mode threshold, 1,800 and 12,000 intervals, radii 36 and 60|14,624.35|14,624.43|
|Reference squared frequency in the same grids|0.1425760|0.1425776|

An independent trial profile with no differential-equation solve gives 1.04070 at $Q=4325.235$ versus 1.05729 on the old branch. The explicit functions and quadrature are at the end of cold.py. The relaxed ordered seed at 1,277 returned to the original branch. This cannot exclude a separate distant minimum. [Numerical record](cold.log).

**Open test.** Energy ordering precedes loss of linear stability. The calculation neither proves a nonzero barrier nor determines which solution forms, persists or tunnels. A finite quantum parity eigenstate has zero diagonal expectation of S. Classical signs represent localized configurations. A physical one-spectator event may require an off-diagonal transition to the opposite-parity state and enough energy for its splitting. No substitution of a classical order parameter for that unknown matrix element is used in the finite rate.
