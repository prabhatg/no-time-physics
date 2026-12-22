# LAW-0415 · Independent parity and polar-flow checks

## A common frame is a weak restriction

Take invertible three-family A,B and X=A⁻¹B. There are common invertible L,R with LAR and LBR Hermitian iff HX=X†H for some invertible Hermitian H. Necessity follows with H=R⁻†(LAR)R⁻¹. Sufficiency follows with L=HA⁻¹ and R=I.

The criterion is equality of conjugate Jordan profiles. Necessity follows by similarity to X†. In Jordan coordinates put the reversal matrix on each real block and use it off diagonal on paired conjugate blocks, then pull back by congruence. In dimension three any nonreal roots of a real characteristic polynomial are simple, so reality of det(I+xX) suffices. This simplification need not extend to dimension four. Positive H requires diagonalizability with real spectrum by similarity via H¹ᐟ², and the converse follows by taking the eigenvectors orthonormal in H. Positive H and HX require strictly positive real eigenvalues as well. See [Mostafazadeh](https://arxiv.org/abs/math-ph/0207009) for the broader indefinite-metric problem.

If a fixed frame requires A=L H₁ R and B=L H₂ R with L,R positive and H₁,H₂ Hermitian, the extra condition is that for some such H, AH⁻¹ be diagonalizable with positive real spectrum. Indeed H=R H₁ R gives AH⁻¹=L R⁻¹. Conversely diagonalize AH⁻¹=T d T⁻¹ and take L=T d T†, R=T T†. Example A=diag(i,−i,1), B=A diag(1,2,3) has positive real determinant pencil near zero, yet H must be real diagonal so the extra condition fails. Allowing a change of right frame removes this obstruction by polar decomposition. An anomalous chiral phase must be tracked in the bare color angle throughout.

## Isometry test

With positive kinetic metrics normalized, exchange parity preserving each real channel requires a unitary Q with AQ and BQ Hermitian. Equivalently H=AQ is Hermitian, H²=AA† and BA⁻¹H=H(BA⁻¹)†. Sufficiency uses Q=A⁻¹H. Distinct singulars give at most eight signs. In that frame diagonalizing the Hermitian pair gives V_R=S_u V_L S_d up to mass-state conventions. Complex Hermitian pairs can violate weak CP.

Even a unitary scalar rotation preserving the closed pair must equate the spectra of the summed left and right Grams. Thus

    Δ = tr(AA†BB† − A†AB†B)
      = ½ tr[(AA† + BB†)² − (A†A + B†B)²]

must vanish. This is only a necessary test. In the reciprocal arm with |V_R|=|V_L|ᵀ, doubly stochastic row and column sums fix the antisymmetric part, giving

    Δ = (|V12|²−|V21|²) det[(1,u_i²,d_i²) by row].

In the polar arm P=A†A and B=AX with X=X† give Δ=tr(P²X²−PXPX)=½||[P,X]||²_F. If this vanishes, a simultaneous basis makes both real diagonal. The central reciprocal and polar moments are −7.35199738×10⁻¹³ and +2.52718524×10⁻⁵. These are algebraic obstructions at central inputs, with no statistical significance assigned here.

In the exact examples D=diag(1,2,3), H has diagonal (4,5,6) and upper entries (1,i,1) in order (12,13,23). The pair (D,H) passes and has nonzero imaginary weak commutator determinant. The pair (D,DH) has Δ=98. Replacing D in the first slot by D times the unit-determinant positive block [[1,1],[1,2]]⊕1 leaves common positive Hermitianizability and a real pencil, yet Δ=82 and the crossed derivatives of the two imaginary ratio traces are −48 and −4/35.

## Why the polar cancellation ends at cubic order

Restrict [Ferreira, Lavoura and Silva, Eqs. 3–4](https://arxiv.org/abs/1001.2561) to the swapped quark pair and omit gauge and lepton terms. Write D=16π² d/d ln μ, J=AA†−BB†, P=A†A, Q=B†B, S=P+Q, G=P−Q, R=A†B, a=3 tr S, b=6 tr AB†. Then

    DA = J A + A G + a A + b B
    DB = −J B − B G + a B + b* A
    Db = 4ab.

At polar input b is real and remains so. Direct differentiation gives

    DX = [X,S] − 2{G,X} + b(I−X²)
    DG = 4(P²−Q²) − 2[R,R†] + 2aG
    DS = 4(P²+Q²) − 2{P,Q} − 2{R,R†} + 2aS + 2b(R+R†).

At X=X†, Q=XPX and R=PX. In the X eigenbasis, any trace with at most two P factors separated by real functions of X is real, by the pairing Pij Pji. Thus tr X, tr X² and tr X⁻¹ have real derivatives through order two by degree in P. For the third derivative start from D tr X=−4 tr GX+b tr(I−X²). The second term contributes no imaginary part. In D² tr GX, tr (D²G)X is real. The term with 2 DG DX keeps only the commutator in DX. In tr G D²X, retain only the anti-Hermitian part of D²X. The terms −2 tr G[{G,X},S] and −2 tr G{G,[X,S]} sum to −6 tr G²[X,S] by cyclicity. Terms containing a or b multiply real traces. Hence

    D³ Im tr X = −4 Im tr[(2 DG−6G²)[X,S]+G[X,DS]]
                = −8 (1+e₂(X)) C
    D³ Im tr X⁻¹ = 8 (1+e₂(X⁻¹)) C

with C=Im det[P,X] and e₂ the second elementary symmetric polynomial. To verify the middle contraction, in diagonal X coordinates the only cubic imaginary cycles are ±Im(P12 P23 P31). One test matrix with this cycle nonzero therefore determines the coefficient for three arbitrary real eigenvalues. The script checks it symbolically. Swapping A,B gives [Q,X⁻¹]=−[P,X]. A separate Taylor recurrence on (D,DH) gives imaginary trace derivatives (0,0,0,138240) and (0,0,0,−15360/7).

Weak CP violation forces C≠0 in this polar ansatz. For distinct P eigenvalues, diagonalize P and choose A=√P by a left unitary. Then C=0 implies X has a real off-diagonal cycle and rephasings make X real, including when a link vanishes. Degenerate up masses already kill the weak commutator invariant. Positive X makes both factors 1+e₂ strictly positive. This rules out all-direction stability of the individual polar pencil. For the product the actual coefficients must be checked together.

Let s and t denote the two third derivatives and r=det X. The phases of det A,det B have zero derivatives through third order because their first logarithmic derivatives have only b tr X or b tr X⁻¹ as potentially complex terms. At any nonsingular real admixture x near zero the third derivative of the phase of det(A+xB)det(B+xA) is

    (xs+x²rt)/det(I+xX) + (xt+x²s/r)/det(I+xX⁻¹).

Any smooth real transport of x gives the same leading term because the lower-order imaginary coefficients vanish identically in x. At nominal inputs C=1.09330455×10⁻¹¹, s=−2.48463860×10⁻¹⁰, t=4.20954174×10⁻⁷. Multiplying by −1/[6(16π²)³] gives −1.77943998×10⁻²⁰ at x=10⁻⁶ for one downward log. This is an iterated one-loop coefficient. Genuine multiloop terms, the scalar potential, complex vev evolution and finite thresholds remain outside this calculation.
