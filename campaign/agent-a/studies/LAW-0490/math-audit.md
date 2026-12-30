# Independent mathematical audit for LAW-0490

Reviewed LAW-0489 at 862830267b782d7f82996c8503e1a63184faecea, including model.md, Work.lean, checks.py and machine.py. Run [mathcheck.py](mathcheck.py) with Python 3 from this directory. The finite checks are independent illustrations. The arguments below give the scope of the conclusions.

## What survives in three dimensions

Suppose every pair of probes has a positive scalar satisfying $\rho_{ik}=\rho_{ij}\rho_{jk}$ for every triple. Fixing a reference $o$ gives $\rho_{ij}=f_j/f_i$ with $f_i=\rho_{oi}$ in any dimension. The hypothesis concerns the scalar across *all* triples. Relay on a single ray does less.

For example, let the travel time for a displacement $x$ in a homogeneous medium be $\|x\|_4$. Use straight rays, probes coasting from a common origin at subunit speed and counters proportional to medium time. Sender independence (X1) holds. Reception time is proportional to emission time by homogeneity (X3). Yet the squared norm violates the parallelogram law, giving $2\sqrt 2$ versus $4$ on two coordinate axes. A reflection-symmetric quadratic cone would require a quadratic squared norm. This tests the step **without X2**. The medium supplies a clock and geometry solely to construct a counterexample.

One sufficient repair assumes invertible affine changes of coordinates that preserve the same Minkowski null cone and compose consistently. With linear part $M$, set $Q=M^T\eta M$ for $\eta=\mathrm{diag}(1,-1,-1,-1)$. Testing $e_0\pm e_i$ forces $Q_{0i}=0$ and $Q_{ii}=-Q_{00}$. Testing $5e_0+3e_i+4e_j$ for each spatial pair forces $Q_{ij}=0$. Thus $Q=c\eta$, with $c>0$ by inertia. The scale $\sqrt c$ multiplies under composition, even for non-collinear boosts. [Zeeman (1964)](https://www.math.tecnico.ulisboa.pt/~jnatar/nonarxivpapers/Zeeman1964.pdf) gives another route for global bijections preserving Minkowski causal order in both directions. X1 by itself supplies neither global maps nor that order.

Even with ordinary unit-speed propagation, take a counter rate $R_i=r_i/\gamma_i$ in medium time. For parallel wavefronts of direction $n$, the reception-to-emission count ratio is $F_j(n)/F_i(n)$ with $F_i(n)=R_i/(1-n\cdot v_i)$. This follows by differencing the common wavefront coordinate $t-n\cdot x$. It telescopes at fixed direction for arbitrary positive material factors. Turning the ray changes the factors. At speed $3/5$ against a stationary calibrated reference, the conventional counter gives reciprocal-experiment ratios $2,2$ and a medium-time counter gives $5/2,8/5$. Enforcing X2 against a like stationary probe eliminates this freedom for that family. A transverse carrier clock additionally requires the arm length and reflection response to be specified. Length $L(v)$ alone introduces $r=L(0)/L(v)$ even with identical carriers.

## Test composition by recording which interaction wins

Use independent exponential races sharing a precursor, with rest partial rates $\lambda w,\lambda(1-w)$, $0<w<1$. Under motion multiply the rates by $g r_1,g r_2$ respectively, with $g$ common and $r_i(0)=1$. The normalized parallel rate and channel-one probability are

$$A=wr_1+(1-w)r_2,\qquad p=wr_1/A,\qquad
\frac{p/(1-p)}{w/(1-w)}=\frac{r_1}{r_2}.$$

A second clock completes both stages in sequence with rest mean stage durations $w/\lambda,(1-w)/\lambda$ and the same respective motion factors. Its normalized inverse mean is

$$H=(w/r_1+(1-w)/r_2)^{-1},\qquad A-H=\frac{w(1-w)(r_1-r_2)^2}{(1-w)r_1+wr_2}.$$

These weights require separate rest calibration in the two designs. With $g=4/5$, $w=1/2$, $r_1=1$, $r_2=5/4$, one obtains $A=9/8$, $H=10/9$ and $p=4/9$. A rival assigning both channels $r_*=A(v)$ preserves rest calibration and reproduces the **entire unlabelled race lifetime distribution** at every velocity. It predicts $p=1/2$ and $H=A$. Thus sharing a precursor and the carrier permits unequal motion scales unless a further dynamical constraint ties the hazards.

Freeze the rest fraction and motion law before examining channel labels in a second velocity bin. Conditional on $N$ independent completed races, the channel-one count is binomial with parameter $p$. Propagate calibration uncertainty and adjust for relative efficiencies, backgrounds, migration and changing initial populations. Label odds are first-order sensitive to differential rates and blind to common changes. Motion-dependent branching dynamics can mimic a clock effect. The winning label requires no timestamps, though exponential competition already assumes a common ordering parameter. This benchmark establishes distinguishability under stated conditions. It does not derive time or report observed counts.

## Sign audit

With $[K_1,K_2]=\mu J$, $[K_1,P_1]=\nu H$, $[K_2,H]=P_2$, $[J,P_1]=P_2$ and $[K_2,P_1]=0$, the cyclic Jacobi sum is $-(\nu+\mu)P_2$. The Lean convention therefore requires $\mu=-\nu$. LAW-0489's solver uses a minus sign in the definition of the boost-boost coefficient, giving equality in that convention. The independent check enumerates 1,000 ordered generator triples for each of 25 integer coefficient pairs. The bracket assumptions and a nonzero spatial translation are essential.
