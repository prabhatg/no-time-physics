# What the junction algebra forces

The assumed four-port scattering condition is that all $a_i+b_i$ have the same value and $\sum_i(a_i-b_i)=0$. Summing gives $b_i=(\sum_j a_j)/2-a_i$. The model also assumes three equivalent pair ports, an odd bound mode with the same total energy as a pair, and coherent connection of the outputs to the next inputs.

Let $p$ be the amplitude of the normalized symmetric pair, and $\sqrt3 q$ the bound amplitude. Multiplying the four input amplitudes by $\sqrt3$ produces $(p,p,p,3q)$. A rail swap sends $q$ to $-q$ before scattering. Thus straight and crossed connections act respectively by

$$
O(p,q)=\tfrac12(p+3q,p-q),\qquad
X(p,q)=\tfrac12(p-3q,p+q).
$$

Both preserve $|p|^2+3|q|^2$. Three crossed contacts give $X^3=-I$. Six give $X^6=I$. Replacing just the middle crossing gives $XOX=O$, which sends $(1,0)$ to $(1/2,1/2)$ with bound probability $3/4$ before accounting for attenuation. The minus sign is observable only relative to a coherent comparison path.

## Scope of verification

* [Lean, namespace Junction](Junction.lean) verifies the restriction of the star to the symmetric subspace (`restriction`) and the three matrix identities (`crossedThree`, `crossedSix`, `middleStraight`). Each step in the source carries a factor of two to clear denominators. The latter identity therefore compares an eightfold numerator to four times the one-step numerator.
* For a real signed response $u$ and a shared unit direction $(c,s)$, the matched quadrature dot product is $(uc)c+(us)s=u$. Flipping the direction privately on one side gives $-u$. Lean's `witness` and `privateSign` prove these equalities after clearing a common denominator on the direction.
* [Z3](support.smt2) checks real amplitudes. Queries 1–4 exclude violations of the four-port norm, weighted norm, three-crossing and middle-straight identities. Queries 5–6 exclude violations of the two dot products. Query 7 exhibits a private sign reversal at $u=3/5$ and $(c,s)=(3/5,4/5)$. [Expected answers](support.expected) include six unsatisfiable negations and one satisfiable example.

The real matrix identities extend to complex amplitudes by applying them to real and imaginary parts separately. That extension and the physical measurement model are outside the formal checks. The proofs do not derive the junction, constrain an additional common sector phase, authenticate the reference, or establish a clock law.

Use Lean 4.14.0 with Std and Z3 4.13.3 from the study directory.

```sh
lean Junction.lean
z3 support.smt2 | diff -u support.expected -
```
