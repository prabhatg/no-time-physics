# Six components of the 1110 cubic obstruction at fixed geometry

Use the singlet indices of the coupling table. Set

$$u=(x_2,x_3,x_4,x_5,x_{14}),\quad b=(x_{15},x_{16},x_{23})=(q,r,p),$$
$$v=(x_8,x_9,x_{10},x_{11},x_{19}),\quad d=(x_{20},x_{21},x_{22})=(s,t,h).$$

The quartic is symmetric under exchange of U=(u,b) and V=(v,d), and homogeneous of degree two separately in each. Eight coordinates are absent, including four that change the lepton mass rank. All dimensions below count **affine** singlet coordinates over the complex numbers including these eight. All components mean closures of the indicated open strata within the reduced zero set of the full gradient subject to ph=0. We differentiated before restricting. Neither the cubic equations nor their linear mass ranks certify a finite bundle vacuum.

| Dense stratum | Dimension | Generic ranks L,Q,Qc |
|---|---:|---|
| b=d=0 | 18 | 2,0,0 |
| d=0, p nonzero | 17 | 4,2,0 |
| b=0, h nonzero | 17 | 4,0,2 |
| d=0, p=0, b nonzero | 17 | 3,1,0 |
| b=0, h=0, d nonzero | 17 | 3,0,1 |
| p=h=0, b,d both nonzero | 13 | 4,1,1 |

## One zero block

The center b=d=0 is a linear solution space. Its transverse Hessian is generically nonsingular by the displayed exact determinant in the log. With d=0 the equations reduce to $p^2x_{19}=0$ and three equations linear in v. For p nonzero normalize p=1 and remove $x_{19}$. There are seven base parameters and four fiber coordinates. The matrix has generic rank three. The rank at most 2,1,0 loci have dimensions at most 5,3,empty by the minors. The exceptional fibers therefore occupy dimensions at most 7,6,empty, below the generic dimension 8. Every irreducible component has dimension at least 8 by the three-equation bound. The full rank locus is a vector bundle over an irreducible open set and gives the unique component of this chart.

For p zero and b nonzero, normalize q or r to one. The corresponding base dimension is six with five fiber coordinates. Rank at most 2,1,0 base dimensions are at most 4,3,1 on either chart. The exceptional totals are at most 7,7,6. Again there is just one component, since the two charts overlap on a dense open. Restoring the scale and eight absent coordinates gives 17 in each case. Their closures differ because generic p=0 solutions here permit nonzero $x_{19}$, while p nonzero forces it to vanish. For example at q=1, r=0, taking generic u makes the first four rows of the five-by-three matrix span all three columns. Exchange gives the other two components.

For the rank-two bound, the maximal minors have gcd one, excluding a height-one component in the polynomial ring. For the other two bounds compute elements in the corresponding ideal of minors by partial standard basis reduction up to degree eight. The ideal of just their leading monomials is contained in the full initial ideal. Its dimension is therefore an upper bound. No assertion that this partial basis is complete is needed.

## Both blocks nonzero

If p is nonzero but h=0, normalize p=1 and s=1, or p=1, s=0, t=1. Both Jacobian ideals have reduced Gröbner basis 1. Exchange deals with p=0 and h nonzero.

For p=h=0 and qs nonzero normalize q=s=1. Exact reduction gives $rt=-1$. Solving the ten equations for derivatives in u,v fixes six variables using a minor $16/r$. The remaining conditions, with $A=x_2,B=r x_9,T=r^3$, are
$$
(T-1)(AB+1)=2A(T+1),\qquad (T+1)(AB+1)=2B(T-1).
$$
Neither $T=1$ nor $T=-1$ is possible. Multiplication gives $(AB-1)^2=0$. On the reduced locus $A=(T-1)/(T+1)$ and $B=1/A$. Thus r, $x_{14}$ and $x_{19}$ are free on this open set, giving dimension 3+2+8 after restoring both scales. Its rank uses nonzero r and t.

If s=0, q=t=1, reduction gives $x_{19}=r=x_{14}=x_8=x_3=0$, $x_{11}=-1$, $x_9=x_4=1$, $x_2=-1$. The two remaining active coordinates $x_5,x_{10}$ are unrestricted. These are limits of the preceding solution by rescaling V by −r, setting $x_{14}=2r x_5^{*}, x_{19}=-2x_{10}^{*}$ before rescaling, and taking r to zero. Exchange handles q=0,s nonzero. The q=s=0 case with r=t=1 is empty by direct substitution into the equations (the script checks this chart). There is no further component on ph=0. The rank bounds use the recorded linear matrices with the freely varying singlet coordinates, including those absent from the quartic.

## Scope and replay

Run **python components1110.py** beside quartic1110.csv and couplings.csv with SymPy and the Singular command available. SINGULAR_BIN can specify the executable. The script uses characteristic zero and the input quartic. The first direct standard basis attempt on the remaining chart exceeded available resources. Bihomogeneity allows independent normalization of p and h to one whenever both are nonzero. [joint.py](joint.py) differentiates before substitution and passes [all 16 equations in 14 variables](joint.in) to msolve in characteristic zero. The [reduced basis is 1](joint.out), so that open chart is empty. This exhausts the six components. The result uses the software’s rational reconstruction, without an independent kernel certificate of the unit ideal. The maximum sum of linear ranks is six. The component with both blocks nonzero satisfies $qs+rt=0$ and $p=h=0$. In the single-block strata the necessary condition $p^2 x_{19}=0$ or its exchange holds. These identities and the center make [the leading geometry F term](limit.md) vanish on all components.

## Local component certificates without the closed-set constraint

**python local1110.py** checks the full Jacobian ideal at rational points on these strata. The two single-block points and their exchanged partners have Hessian rank seven, bounding local dimension in 24 variables by 17. The central point has rank six by the transverse determinant. For the mixed point the Hessian rank is only ten. Fix q=s=1, r=2 and $x_{14}=3, x_{19}=4$ in the mixed parametrization. Use the corresponding five transverse equations on the original gradient, translate this point to the origin and compute a local standard basis with Singular's ds ordering. The local quotient in the remaining eleven active variables has dimension zero and length three. Thus before slicing, the local dimension is at most five active plus eight inert by the height theorem. All six closed-set components therefore are irreducible components of the full reduced locus as well. Any further components must meet the open chart ph nonzero. This argument does not classify that open chart.
