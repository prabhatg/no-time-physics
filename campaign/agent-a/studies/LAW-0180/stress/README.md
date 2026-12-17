# Where mobile charge puts its energy

**A measurable difference between the two bands.** Monitor whether a defect starting on one even site reaches any odd site. Scan an energy incentive for odd occupancy. The detuning that maximizes the fourth-order coefficient of the probability on the 64³ array is **2.97900944 J** with the full orbital, **.97900944 J** after projection. In the full model each hop puts 2J into internal excitation in addition to heating or exciting the medium. This is a coherent excitation, without a claim of irreversible heat. The interaction pays both costs at zero incentive.

Internal physical review. The [parent Hamiltonian](../protocol.md) and earlier [static charge work](../../LAW-0179/ward/README.md) were shared, with no new scores. [Prospective protocol](protocol.md) · [audit](audit.py) · [results](audit.log). J=ℏ=1 in the calculation, and τ=Jt in the formulae below. The preparation, clock, neutralizer, readout and detuning switch are supplied. The numerical trials are synthetic.

## Charge and energy at first departure

Use one mobile defect with an opposite uniform background. Impose vertex ring charge equal to the defect density minus that background. The oriented positive Wilson hop changes the ring charge by head minus tail and preserves the joint constraint. Take the uniform internal orbital and any normalized spin on one even site x with the ring oscillators in their minimum-energy charge sector. This localized state requires preparation with the intersite contact disabled or an equivalent measurement. The static charge contributes positive work relative to the neutral background. The contact has zero expectation at opening.

With C the mean-free vertex restriction to each face and $L_f$ the cycle Laplacian, the static momentum displacement is
$$
 n_x=L_f^+ C (C^\dagger L_f^+ C)^+\rho_x,\qquad
 \rho_x=\delta_x-1/L^3.
$$
A hop in direction i shifts it by $u=B^\dagger Rj/4$, where j is the oriented edge current with its uniform component removed. The omitted constant has zero divergence and enforces the harmonic constraint. Using the [static symbol](../../LAW-0179/ward/README.md) $s=\sum X_i-3\sum_{i<j} X_iX_j/16$, $X_i=4\sin^2(k_i/2)$, the excess in the field per hop in J units is
$$
 m= u^\dagger L_f u+2u^\dagger L_f n_x
 =\frac32-L^{-3}-L^{-3}\sum_{k\ne0}X_i/s.
$$
The unprojected shift on the four incident rings costs $4\cdot6/16$. Its constant component costs $L^{-3}$ since the uniform edge pattern on each involved face has cycle eigenvalue two. The cross term is twice the neighbor-minus-self Green function. The final static minimum equals the initial one by translation, so m is the energy above the new minimum. For charge e the field term scales by $e^2$. Reversal of the charge preserves this energy. Direct real-space matrix assembly at L=8 matches the sum and the endpoint charge to 1e−10. At L=32 and 64 the values are .97899166 and .97900944.

Under full hopping the norm squared per outgoing bond is 1/4, because projection onto one corner of the uniform state succeeds with this probability. The final corner state has zero internal hopping expectation versus −2 in the initial state. Under uniform-band projection the norm squared per bond is 1/16, with no orbital energy change. Let z be the sum over all six bonds and let a be the orbital excess. Write the detuning as $-bJ\Pi_{odd}$ where odd and even refer to vertex parity. At order $\tau^2$, in units of J, the field, internal, detuning and hopping energies change by
$$
 z m,\qquad za,\qquad -zb,\qquad -z(m+a-b).
$$
The last term follows by conservation of the time-independent total Hamiltonian. For the full unit-charge case at b=0, L=64, this gives +1.46851417, +3, 0 and −4.46851417. Setting the contact to zero kills all transfers. A sudden closure or a projective site readout that removes the negative contact expectation must supply the associated energy. The detuning represents a static potential, not a free work reservoir. Work to establish it or reverse it belongs to the apparatus.

**Entropy of the site record.** Each neighbor has probability $z\tau^2/6+O(\tau^4)$ and the original site has probability $1-z\tau^2+O(\tau^4)$. Other sites have total probability $O(\tau^4)$. Counting every preparation gives the Shannon entropy
$$
 S_{site}=z\tau^2[1-\log(z\tau^2/6)]+O(\tau^4|\log\tau|).
$$
This is a measured position record. At nonzero charge different sites have orthogonal Gauss sectors for the medium. Tracing those out in the extended tensor representation makes the reduced site state diagonal. At zero charge this inference fails even though the leading position statistics agree. The full pure state retains zero von Neumann entropy. Equilibrium temperature would use the full generator including the contact. No Gibbs relaxation, heat bath, or new empty-vacuum heat coefficient follows from one mobile charge.

## Independent calorimetric discriminator

In even and odd blocks of the dimensionless generator write
$$
 H_b=\begin{pmatrix}A&V^\dagger\\V&B-bI\end{pmatrix}.
$$
For any normalized even preparation ψ let $z=\|V\psi\|^2$, $u=\Re\langle V\psi,V A\psi\rangle$, $v=\langle V\psi,B V\psi\rangle$. The first three odd amplitudes are
$$
 -i\tau V\psi-\tfrac{\tau^2}2(VA+F V)\psi+
 \tfrac{i\tau^3}6(V A^2+FVA+F^2V+VV^\dagger V)\psi,\qquad F=B-bI.
$$
The fourth-order probability coefficient is $c_4(b)=c_4(0)+[2b(v-u)-b^2 z]/12$. It has a unique maximum $b_*=(v-u)/z=m+a$ for this flat initial state with z positive. The third-order term, if present for other preparations, is independent of b. All odd sites and all field excitations are included. Measuring the difference of probabilities at b=+1 and −1 gives $z b_*/3$ after dividing by $\tau^4$ and extrapolating to zero. Even sites count as null outcomes. This is a short-time theorem, with no claim to statistical resolution at finite duration. The scan uses matter counts rather than reconstructing the work from the same electromagnetic phase.

## Energy continuity and the unresolved stress

Assign to each site $h_x$ its internal and rest terms, half of each incident hopping interaction, and its share of the medium energy. In particular split each squared face density difference between its two ends and each squared phase mismatch between the endpoints of that side. Both terms are invariant under vertex phase changes. This gives $\sum h_x=H$ at zero detuning. For the static generator define current $I_{x\to y}=i[h_x,h_y]$. Antisymmetry gives
$$
 \dot h_x=-\sum_y I_{x\to y}.
$$
The identity holds on the common oscillator domain for these local polynomials and translations. Unprojected terms commute at disjoint support. On the finite torus the harmonic subtraction in open hops extends that support. This argument neither proves strict nearest-neighbor energy transport after projection nor constructs a symmetric Lorentzian stress tensor. Static background charges also require external supports. No gravitational field equation has been derived.

**Two redshift rules with identical flat experiments.** Couple a positive lapse U by $H[U]=\sum_x U_x h_x$. A uniform lapse scales every transition frequency, including the contact, by U. For a rival assign rJ of a defect's additive rest energy to the six neighbors equally. The change is
$$
 \delta H=rJ\sum_x\left(\tfrac16\sum_{y\sim x} U_y-U_x\right)\Pi_x .
$$
The rival agrees for any uniform lapse or affine profile away from seams. For a checkerboard $U_x=1+\epsilon(-1)^{\sum x_i}$ it adds $-2r\epsilon$ to the even and $+2r\epsilon$ to the odd block. Thus $b_*$ shifts by **$4r\epsilon$** with all other terms identical. The result holds for any common even preparation with z nonzero, including charged ones with a perturbed medium, and is exact in the detuning scan. It presumes the same coordinate-energy calibration of b in both rules.

**Failed forecast.** The protocol predicted .02 for moving one full J at ε=.01. That counts only one endpoint. The corrected shift is .04. Moving half a unit gives .02 as an exploratory control. A direct neutral check uses a rest offset 6J and the exact eight-by-eight even/odd orbital blocks at each momentum and spin helicity. Off-diagonal singular amplitude is $2\sqrt{\sum_i\sin^2 k_i}$ times the corner projector. A localized even state averages momenta uniformly, and the spin sign drops out. The measured optima from the quartic coefficients are 2 in flat space and 1.90, 1.92 and 1.94 at r=0, .5 and 1 on the alternating profile. The 6J offset is a fixed-number convention, sufficient to make the neutral band positive. The coupled problem has a finite lower bound by bounded hopping plus positive field energy. Its energy origin need not be 6J. Changing this origin changes the assumed gravitational coupling, another limitation.

Run **bash replay.sh** using parent dependencies. Z3 checks seven algebraic exclusions and a feasible half-unit control. The scripts do not formalize operator domains, the interpretation of lapse, or a physical readout.
