# From a field constraint to a physical record

The experiment asks two separate questions. Can the observer predict an outcome before the other station produces it? Can it later certify what is true of the remote apparatus on the state in which it reads the local result? The first needs a preparation law. The second can follow from a constraint even without solving the dynamics.

## Kinematics

Use a compact U(1) electric lattice on a line with sites $0,\ldots,L$, worker at 0 and home at L. Each oriented link has integer flux E and an operator $U|e\rangle=|e+1\rangle$. A sign is an integer charge label in this model, with no identification of its unit with electron charge. Each of the worker W and energy store D has a neutral empty state and two occupied states with charge ±1, each of energy J. R and F are neutral gap-J sources. The single carrier can have charge $0,\pm1,\pm2$. All other systems are neutral. The physical subspace obeys

$$G_x=E_x-E_{x-1}-Q_x=0,\qquad E_{-1}=E_L=0.$$

This is a stripped-down Hamiltonian lattice gauge model in the tradition of [Kogut and Susskind (1975)](https://doi.org/10.1103/PhysRevD.11.395). There is no magnetic plaquette on this line. The gauge constraint and compact group are postulates. Physical states can be entangled superpositions of charge configurations.

**Certificate theorem.** Let $V_s$ require a carrier of charge $2s$ at home in a designated valid local state, $s=\pm1$. Let $P^W_{-s},P^D_{-s}$ project onto the occupied states of that sign. Then, on the physical subspace,

$$V_s=P^W_{-s} P^D_{-s} V_s.$$

Sum the divergence law. The two charges must add to $-2s$ and each has magnitude at most one. Both must saturate with the required sign. This proof on basis configurations extends linearly since the projectors commute. It covers every physical density operator and every dynamics preserving the sector. Denominators must be nonzero to condition. [Lean](Gauss.lean) checks the scalar implication for arbitrary chain length. A mechanical displacement follows only if independent apparatus calibration identifies the charged W level with that displacement.

The proof uses only neutrality and capacity. The local gauge law additionally fixes the field between the charges. Changing flux or interaction strengths cannot evade the certificate within the stated sector. Adding an accessible hidden charge reservoir can. A neutral screening pair whose **total** is always zero leaves the global implication intact while changing the field. The [attacks](review.md) separate both cases.

These are correlations on one physical state. In a local event description the charge ledger must close on a complete cut including every in-flight excitation and boundary. A copied verdict after the token departs is outside the theorem. The model neither supplies a Lorentz-invariant notion of distant present nor allows an observer to send a signal by freely choosing the remote state in a fixed saturated sector.

## Dynamics

Use a static generator with energy unit J

$$\mathcal H=H_{\rm bare}+J\sum_\ell f(E_\ell)-J\sum_{i\to j}g_{ji}\left(|j\rangle\langle i|\otimes T_{ji}+\mathrm{h.c.}\right).$$

Here i labels a carrier position and internal station, and the payload maps perform the local operations below. Use $f(e)=\kappa e^2$ initially. A hop of charge q to the right lowers the crossed flux by q, using $U^{-q}$. Its left inverse raises the flux. The charge changes at both endpoints match the divergence changes. Local transfers change the carrier and material charges by opposite amounts at the same site. Thus every term respects the constraints. The graph of enabled operations, energy gaps, inertia pairs, phases and the initial state are additional inputs.

- At the first home edge an A comparator writes an independent degenerate predictor sign. A neutral carrier transports one paid excitation R over L links. At the receiver four tag stations generate B. This is a prepared correlation, using no independent future randomness beyond the stated input law.
- At index $p=L+5$ the carrier and the full local source F are at the worker. Either R supplies W then F supplies D, or F supplies W then R supplies D. The two intermediate configurations have different empty sources. Every pairwise transfer raises the carrier charge by B and deposits charge −B on the recipient. The charge label is part of the exchange vertex, so the term also acts on the local carrier. Both paths end at $b=p+2$ in the same state. The first excitation activates a marker and a work and reaction pair with $L_{\rm work}=\eta B\hbar$, $L_{\rm reaction}=-\eta B\hbar$ and mounting sign η. The matched kinetic gap is $\hbar^2(1/I_1+1/I_2)/2=J$. The second excitation fills D.
- The carrier travels L links home. The first arrival site is $a=b+L$. The next step writes the equality of A and the token sign by XOR into a ready verdict. The next h home states including that first written state are valid, with $h=2(a+1)$. On exit, a second XOR clears validity-associated output and puts the carrier in the release channel. The observer reads its local validity state and charge while the verdict is present. The finite dwell region is deliberately supplied. Increasing it can inflate occupation.
- The release channel carries the same physical charge back. At site 0 the reverse contact restores both charged bodies to neutral states and returns the stored energy to R and F, with separate final stationary labels. Neutral stations can uncompute the comparison and return the carrier. There is a reflecting end. All edges, including the return route and computation, have adjoints. The separate final branch is accessible through the home comparison, but a partial outgoing trajectory can also retrace the entrance before any verdict. Release after comparison is not compulsory on every history. The protection during validity is the proved statement.

A genuine lock follows from charge conservation on the constrained sector. A local operation cannot neutralize W or D while the key is home unless it transfers charge to some other system. This is why the available charge spectrum is a critical experimental input. The mechanism has no timer or externally issued unlock pulse.

## Reduction and stationary reading

The two contact arms have hopping $-J/\sqrt2$ per edge. Their equal superposition couples with hopping −J while the antisymmetric combination is dark for aligned phases. Repeat at the exit. At zero phase and with identical operations along the arms in the combined input-output map, pulling back payload operations by the inverse transport maps removes them on the accessible subspace. The A and B labels can be kept coherently by using isometries completed to unitaries, with the path-specific operations reversed in the returning branch. The authorized comparison is a separate flag, so distinct records remain orthogonal. The carrier charge and field are uniquely assigned along each branch. Sign symmetry of f makes the scalar path identical for both signs.

Let $N=4(a+1)$ and $x_i=\max(0,\min(L,i-b,N-1-i-b))$. Once common bare energy is removed the effective H has unit negative hops, diagonal $4\kappa x_i$, and endpoints 0 and $N-1$. The validity projection P selects $a+1$ through $a+h$. The scalar graph counts positions and program labels, not physical length. [Expanded contacts](audit.py) retain the distinct intermediate occupations and verify the Gauss relation on each configuration and all nonzero edges. [Transport analysis](transport.md) proves the range and spectral results.

We evaluate $F(\tau)=\|P e^{-iH\tau}|0\rangle\|^2$ and its energy-dephased value $\bar F$. Here $\tau=Jt/\hbar$ uses an external mathematical parameter. No gate reads it. Dephasing means projecting onto full distinct energy subspaces and adding the resulting weights. This equals an infinite uniform parameter average. Neither the carrier nor the observer samples that average. A uniform distribution in a new nonlinear time parameter can give a different answer.

## A forecast made before the target

The two neutral four-level references have amplitudes $\sqrt{2/5}\sin((j+1)\pi/5)$ on $(j,3-j)$ and share one signal excitation. Preserve signal overflow. For the product Z of four fair Markov signs with independent bond means 3/5, $E[Z]=9/25$. The [ladder sum](audit.py) evaluates all 16 words and gives

$$P(A=a,B=b\mid Z)=\tfrac14(1+abZ\cos(\pi/5)).$$

A is recorded before all the B stations. A fully local controller sets its forecast to A. The transport factor is the same for each complete sign and tag history in the primary model. Thus whenever F is positive

$$P(B=A\mid V,A)=\tfrac12(1+\tfrac9{25}\cos(\pi/5))=0.64562305898749\ldots.$$

Here $V=V_++V_-$. A fixed or independent balanced guess gives .5 and reversing A gives .35437694. The weight of valid correct predictions per launch is $0.645623\ldots F$, including arbitrary common mixtures of parameters. At $L=8,\kappa=1/16$ the dephased valid fraction is .282344 and the correct fraction per preparation .182287. With independent 10% launch failure, 20% readout loss and 5% sign error among detections the ledger gives 12.468% correct uncorrupted, 6.844% incorrect uncorrupted, .360% false matches, .656% false mismatches and 5.082% missed valid records. The remaining 10% failed to launch and 64.589% are unresolved snapshots. [All outcomes](ledger.csv)

The conditional accuracy is inherited from the input calibration. The new result is that a real charge readout can imply a remote configuration across an entire class of models, while the chance of obtaining that readout depends sharply on the field law. Timing, repeated-use costs and calibration attacks remain separate challenges.
