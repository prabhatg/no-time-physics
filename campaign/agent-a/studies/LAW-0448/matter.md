# What collisions actually guarantee

## Proposal and resources

**Hypothesis.** A reversible local permutation of energy packets could supply all matter constraints for a universal two-polarization interaction. Energy stored in circulating packets would furnish mass, internal returns would furnish clocks, and packet reachability would furnish distance. Test the strongest version with no external walls, bonds or momentum reservoirs. [Original protocol](gate.md)

Use a cubic graph with three distinguished axes, one global tick, one cell per tick as the speed unit, and eight binary slots per site. Two slots stay, six move along ± axes. Each costs one unit of energy. Momentum equals energy times link velocity. At each collision freeze pairs containing exactly one occupied slot. Cycle the remaining whole pairs in x,y,z,rest order, then stream. Inverse streaming and the opposite cycle undo a tick. This is one deterministic exchange rule with no force parameter. Species, start order, unit packet weight, preferred slicing, ports and homogeneous geometry are assumptions. No irreversible step in the permutation.

More generally the following proof needs only free streaming on that stencil between collisions, local equality of the incoming and outgoing energy and momentum, and positive packet weights. Scattering amplitudes and the collision table drop out.

## Four identities through every collision

Write $a_i,b_i$ for outgoing ± populations at site $x$, tick $n$, and $A_i,B_i$ for incoming ones from $x-e_i,x+e_i$ at the previous tick. Let $R$ count both stay slots and $\rho$ be total site energy. Collision gives $a_i-b_i=A_i-B_i$. The two source placements are

$$
J_i(x+e_i/2,n+1/2)=a_i(x,n)-b_i(x+e_i,n),
\qquad S_{ii}(x,n)=A_i+b_i=a_i+B_i.
$$

All off-diagonal entries vanish. Thus $2S_{ii}=A_i+B_i+a_i+b_i$, $S_{ii}\ge|A_i-B_i|$, $\sum_i S_{ii}=\rho-(R_{in}+R_{out})/2$. Face current differs from site momentum. Differences below are centered over one interval at the indicated stagger. The change in density equals incoming minus outgoing flux. The change in face current is $a_i(x)+B_i(x)-A_i(x+e_i)-b_i(x+e_i)$. Hence exactly

$$
D_t\rho+\sum_iD_iJ_i=0,\qquad D_t J_i+D_i S_{ii}=0\quad(\text{each }i).
$$

Every axis line separately conserves its axial momentum. No shear crosses between lines. Summing with position weights gives affine mixed quadrupoles. A rotating binary with varying $I_{xy}$ already fails. A collision can convert two rest units into two rays with equal opposite momenta, yet no permutation can transfer transverse momentum between lines.

[Integer replay](packets.log) checks every one of 256 Boolean vertices (110 change), 64 steps on a random periodic $10^3$ box and a broken one-slot control with unit residual in each law. Tests cover the microscopic source. A gravity field with an independent kinetic term must still respect those identities.

## A bound on any isolated clock built this way

Use an infinite graph, finite energy $E>0$ and finite second moment, or stop before boundary contact. The center of energy is $R_n=R_0+nu$ with $u=P/E$. Define $W_n=\sum_x\rho_n|x-R_n|^2/E$. At a collision the next and previous packet positions are $x+v$ and $x-v$ respectively. Expand the two squares. The constant and linear terms cancel by vertex conservation. Subtract center motion to obtain

$$
E\Delta_t^2 W_n=\sum_{x,v}(e_{\rm in}+e_{\rm out})|v-u|^2.
$$

This variance identity works for any fixed stream velocities if momentum is $ev$ and all stress transport occurs by free flight. Here $|v|^2=\|v\|_1$ for every allowed link. The triangle inequality applied separately to both ensembles gives

$$
W_n\ge W_0+n(W_1-W_0)+n(n-1)(\|u\|_1-|u|^2).
$$

For every allowed mean velocity except rest and a single extremal ray, the last coefficient is strictly positive. Rest still fails for a periodic circulating clock. Sum the second differences over a period. All packet traffic must vanish. Even a single positive burst on a two-sided bounded history is impossible by convexity. A rest label can be changed by an added internal update, which would import a clock. The result allows a single directed translating ray, distant boundary returns and finite transients. It excludes a self-bound clock made by these exchanges.

For $P=(1,1,0), E=4$, the lower coefficient is $3/8$. The released packet sample has $W_n=7n^2/8$ through step 10. Two resting packets released into the x direction give $W_n=n^2$. In physical units the quadratic coefficient is multiplied by the squared link speed. Merely refining the cells at fixed speed preserves the obstruction. The **minimal change** is to supply an impulse or stress whose contribution to the virial can have either sign. Adding more freely streaming directions fixes some shear defects but leaves the variance identity intact.

## Separate readings

**Time.** Permutations at distinct sites in the same layer commute. The next layer still needs the prescribed streaming boundary. A tagged axial packet on a periodic four-site line returns in four steps, or eight if read every second return. Removing the counter leaves coincidences and their order. Varying the wait between layers preserves every ordered packet record. A fixed-time simulator can reproduce them. There is no isolated internal calibrator for a universal proper time.

**Distance.** With an externally prepared axial path and a reflector, a return count $2L$ measures $L$ in links. The fastest allowed path from $(0,0)$ to $(3,4)$ needs at least seven hops, achievable with routing, while an axial five-link path needs five. Equal Euclidean lengths therefore split even in a refined graph. The actual rule does not freely turn an isolated ray. A periodic return, a reflector and a route through scattering partners are different instruments. A fixed spatial graph with identical ports reproduces every reading. The extra wave stencil in [field.md](field.md) changes the front again. Neither a common distance nor a thermodynamic arrow follows.
