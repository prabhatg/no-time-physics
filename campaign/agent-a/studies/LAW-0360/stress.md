# What electric views and recoil can fix about gravity

[Independent plan](stressplan.md) · [Calculation](stress.py) · [Results](stress.log) · [0359 challenge](../LAW-0359/soft.md)

**A second electric view exposes the earlier charged secondary decay. Even perfect electric measurements in every direction can miss an entire disk of gravitational signals carried by neutral products.** Its radius depends on the energy, recoil and mass budget. Measuring the gravitational residual instead places an upper bound on the total rest mass of the unseen outgoing products.

This is a deduction within the [earlier hard-ray laws and conventions](../LAW-0357/infrared.md). Use the soft limit, Maxwell propagation, retarded linear gravity, prescribed asymptotic trajectories and metric signature +−−−. Assume negligible backreaction from the measured radiation on the hard momenta. All synthetic examples use the inherited mass unit. The reduced readings toward z, with the sky basis x,y, are
$$
 A=-\frac{4\pi R}{e}\int (E_x^{\rm rad}+iE_y^{\rm rad})du,
 \qquad H=\frac{R}{2G}(\Delta h_++i\Delta h_\times).
$$
Write $z_i=p_{ix}+ip_{iy}$ and $w_i=E_i-p_{iz}$. Each outgoing line of charge $q_i e$ contributes $q_i z_i/w_i$ to A and $z_i^2/w_i$ to H. Subtract incoming lines. These are the spin-one and spin-two projections of the same list of momenta. Assume $w_i>0$, excluding a null line exactly on the sightline. This approximation does not give a finite-frequency waveform or its detector sensitivity.

## A two-view check of the charged tracks

Keep the positive light daughter traveling along x and the negative heavy one traveling oppositely. At pair energy E, use $x=(E^2+m_L^2-m_H^2)/(2E)$ for the light energy, $y=E-x$ for the heavy energy, and $p=\sqrt{x^2-m_L^2}$. In the heavy rest frame the two negative light daughters have energy $d=(m_H-m_L)/2$ and opposite momenta of magnitude $k=\sqrt{d^2-m_L^2}$ along a unit axis b in the yz plane. The positive daughter is at rest there. All three have x velocity $-p/y$ after the boost. The negative daughters have opposite transverse speeds $v=k m_H/(dy)$.

Take n along y or z, using x as the first sky basis in each case. Relative to the undecayed case the x-electric change is
$$
 \delta A_x(n)=\frac{2p}{y}\frac{v^2(n\cdot b)^2}{1-v^2(n\cdot b)^2}.
$$
This follows by adding the two negative terms with denominators $1\pm v(n\cdot b)$, the positive daughter, and subtracting the old heavy line. At least one squared projection is at least 1/2. The speed $p/y$ increases and v decreases with E. Evaluating the former at 1.98 and the latter at 2.02 gives a uniform lower bound **.562056** on the larger change. Allowing absolute error .02 in each prediction leaves over .522 separation. The minimum on the 201 by 361 grid was .578730. This uses known pair energy and orientation. An additional channel or missing primary direction could invalidate the test.

For the previous b along y and E=2, the z view gives the same $A_x=1.430217$ but plus changes from +.866989 to −.186799. The y view instead changes $A_x$ from 1.430217 to 4.917293. A late secondary vertex requires listening long enough to include it. This test addresses a specified family, without identifying every trajectory from two views.

## Exact recoil disk

Subtract the contributions of **all** known lines, including the pump, apparatus recoil and any resolved secondary tracks. Assume an independent measurement of the total unseen outgoing four-momentum $Q=(Q^0,Q_x,Q_y,Q_z)$ from energy and momentum balance. Take Q future timelike, $W=Q^0-Q_z$ and $Z=Q_x+iQ_y$. Denote the unseen contribution by $H_u$ and the sum of unseen final rest masses by M. Then
$$
 \boxed{\left|H_u-\frac{Z^2}{W}\right|\le
             \frac{Q^2-M^2}{W}},\qquad Q^2=(Q^0)^2-|\mathbf Q|^2.
$$
In particular, collapsing unknown products onto one effective particle gives the **center**. The largest possible departure is attained even by a two-body split.

To prove it put $r_i=z_i-w_i Z/W$. Then $\sum r_i=0$ and
$$
 H_u-Z^2/W=\sum_i r_i^2/w_i,\qquad
 \sum_i |r_i|^2/w_i
 =Q^0+Q_z-|Z|^2/W-\sum_i m_i^2/w_i .
$$
The second identity follows from the mass shells. Use the triangle inequality on the first sum and Cauchy–Schwarz $\sum m_i^2/w_i\ge M^2/W$ on the second. With no mass information, set M to zero for the largest disk. Its radius is at most $Q^0+Q_z\le2Q^0$. A single unseen line gives the center. There is zero residual for an empty unseen set. If Q is null and W is positive, all outgoing positive-energy constituents are parallel and null, again giving zero radius.

**Attainment.** Choose two null rays with any positive $w_1,w_2$ summing to W, or two positive masses and $w_i=Wm_i/M$. Write $D=(Q^2-M^2)/W$. Set
$$
 r_1=-r_2=e^{i\theta}\sqrt{D w_1w_2/W},\qquad
 z_i=w_i Z/W+r_i,\qquad E_i+p_{iz}=(m_i^2+|z_i|^2)/w_i .
$$
Together with $E_i-p_{iz}=w_i$ this constructs positive-energy on-shell lines summing to Q, with $H_u=Z^2/W+D e^{2i\theta}$. For two strictly positive masses, varying $w_1$ continuously from its maximizing value toward zero and replacing D inside the square root by $Q^2/W-\sum m_i^2/w_i$ fills all smaller radii until the radicand vanishes. Two null rays alone give the circumference. Splitting Q into two proportional timelike budgets and giving each its own null pair fills the disk with four rays. A split with one strictly positive and one zero mass may approach the outer radius in a limit.

Every neutral realization leaves **every electric view** unchanged in this approximation. A timelike neutral packet of momentum Q could propagate intact or split into neutral daughters with the same total Q. Its incoming contribution is common to both alternatives. No charged trajectory or preparation energy needs to change. This is a kinematic possibility if those states exist. The exclusive charged model does not itself predict a neutral decay or the dynamics allowing it.

## What an independent meter would buy

For $Q=(1,.3,.4,.2)$, $W=.8$, $Q^2=.71$, and the disk center is $-.0875+.3000i$.

|Independent conditions on the hidden products|Allowed hidden plus|
|---|---:|
|No mass or angular constraint|−.975 to +.800|
|Two masses .1 and .2|−.8625 to +.6875|
|Only massless products, centered transverse axes within 20° of x modulo 180°|+.59236 to +.800|
|One line|−.0875|

For the angular row each nonzero $r_i$ is within the specified cone modulo sign, and the massless sum of $|r_i|^2/w_i$ equals D. Thus the plus offset lies in $[D\cos(40^\circ),D]$. The pair construction attains both ends. These are directions **after** removing the net transverse motion. Measuring them requires extra directional information on the unseen population. Electric monitoring alone does not give it.

Conversely an observed displacement $d_H=|H_u-Z^2/W|$ implies $M\le\sqrt{Q^2-Wd_H}$. A displacement .8 in this example would imply $M\le.264576$ and exclude the .1 plus .2 pair. A value above .8875 would contradict the incomplete-source hypothesis at the stipulated exact calibration. Include errors on Q and the measured visible stress before physical use. This is a constraint on total final rest mass, with no abundance, production law or dark-matter identification.

For the earlier extra support energy .2 at zero recoil, hidden plus ranges from −.2 to +.2. The stable pair keeps a positive reading in [.666989,1.066990]. The secondary permits either sign in [−.386799,.013202]. This extra reservoir is an explicit assumption. If the incident energy is exhausted by the measured charged products there is no such rival. A bound on the **probability** of unseen events is not an energy bound on a particular event.

The [script](stress.py) checks charge and four-momentum balance, mass shells, both polarizations and analytic extrema, and 1,000 fixed-seed ensembles. An initial broadcasting error stopped the array computation before any scores. The repaired version sums unequal shapes without in-place writes. Trigger time, asymptotic integration, common frame, angular orientation, supplied distance, c, e and G remain external. Neither time nor length emerges in this arm. A fundamental metric giving the same records remains allowed.
