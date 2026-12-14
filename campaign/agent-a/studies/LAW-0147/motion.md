# All nine geometry velocities at nonzero amplitude

For each of $a_{16}$ and $a_{23}$ separately at 0111, the entire bundle-only Atiyah map vanishes in this model. [motion.py](motion.py) extends the [Laurent test](limit.md) to the ten invariant monomials spanning nine complex-structure directions. [Exact checks](motion.log)

At either $ta$, for every monomial variation U, set
$$v=v_{-1}/t+v_0-tp.$$
The code verifies $dv_{-1}=0$, $dv_0=-\{a,v_{-1}\}$, $dp=Ua+\{a,v_0\}$ and $\{a,p\}=0$ on cochains. Hence $(d+t\{a,\cdot\})v=-tUa$ exactly for $t\ne0$.

* For $x_0y_0$ use the polar term and primitive in the [limit calculation](limit.md).
* For $x_0y_1$ on $a_{16}$ take $v_0=2a_1$ with no pole. For $x_1y_0$ on $a_{23}$ take $v_0=2a_7$ with no pole. Omitting these homogeneous solutions can falsely suggest a higher obstruction.
* Otherwise $v_{-1}=v_0=0$ suffices.

These are **infinitesimal geometry velocities at fixed nonzero t** wherever the twist gives a holomorphic bundle. The equations allow the bundle to move. They give no finite continuation in geometry, no global vacuum selection, and no cancellation of the separate complex-structure F equation. Mixtures of bundle directions require their own test.
