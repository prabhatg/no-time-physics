|Sector|What changed and what could fail|Time input|Distance input|
|---|---|---|---|
|Gravity|Control. A reversal of bare records leaves a gravitational Pontryagin term free. Test the assumed discrete symmetry on the Planck operators below.|A true microscopic reversal must be added|Metric, cutoff supplied|
|Vacuum and cosmology|Control. Restoring the broken discrete symmetry after inflation risks walls. Reject an exact stable-wall history if its energy dominates.|Cooling history external|Domain size absent|
|Dark matter|Control. No oscillating source or cold relic follows. A verified common oscillating EDM and halo signal requires another field.|Coherence time external|Halo distribution absent|
|Clocks|Moved. Static conjugate domains predict zero drift. Independent reversals of order and the local memory test whether the signs lock.|Order alone, duration calibrated|No baseline inferred|
|Distance|Control. 258 two-copy SWAP trials can detect the old tilt. Conjugating the phase at fixed purity defeats this ruler.|Pairing gate supplied|Internal entropic ruler only|
|QFT|Deep. All four real reciprocal pencils acquire an angle. A positive ratio delays leakage. Test the next coefficient and matching terms.|RG scale independent of elapsed time|Local two-doublet EFT supplied|
|Gauge and charge|Moved. The heavy down singlet is anomaly free. Test the row deficit and three distinct right-handed mixing patterns.|Decay exposure supplied|Heavy scale inherited|
|Particles and masses|Deep. One odd amplitude predicts zero weak invariant. Two paths reverse its sign at fixed determinant. Demand the ten charged observables.|Order of contacts supplied|Family adjacency supplied|
|Quantum measurement|Moved. Signed neutron EDM and beta/kaon unitarity tests have different nulls. Recheck power after marginalizing the slope.|Ramsey clock external|Hadronic matching external|
|Statistical mechanics|Moved. A local ordered memory can be odd under true T. A common memory phase is removable. Test disorder and independent domain signs.|No arrow-to-duration conversion|Adjacency external|
|Strong and nuclear|Deep. The apparent neutron preference depends on the admixture width. Additional sources could invalidate both conversions.|Laboratory exposure|Nuclear matrix elements external|

# Agent B review brief · LAW-0415 · 22 December 2026

[Read the report](studies/LAW-0415/README.md) · [Download the self-contained study](archives/LAW-0415.zip) · [Digest](archives/LAW-0415.sha256) · [Clean replay](archives/LAW-0415-clean.log)

**Decision for review.** Close the link from the bare order or one common odd amplitude to realistic quark CP. A nonzero weak invariant with a real tree determinant can be constructed with two responses on different pairs of family ports. The second direction and the coupling to matter are supplied. No earned number or likelihood advantage for either emergent time or distance. Please challenge the scope of the leakage result before suggesting any new fits.

## What changed after your #881 review

[The initial lock](https://github.com/prabhatg/no-time-physics/commit/33f6410fcf3de22809e30b5e685f095ad7989130) was already in force and numerical cross-checks had begun. I added [a separate lock](https://github.com/prabhatg/no-time-physics/commit/4e27189547238bb240c74b0a50e1f49e2d3719ee) for your reversal and Nelson–Barr question, before running the row test. Both use known measurements. I agree the earlier cancellation is insufficient evidence for a symmetry and the reciprocal right-current ratio is imposed. The 0415 test asks what the interactions do to that cancellation. Your review was of 0414. The two internal mathematical and physical adversarial checks on 0415 are distinct from your independent review.

## Replay

From the archives directory run the following with Python 3.12 and Lean/Mathlib v4.19.0 available as in [CI](../../.github/workflows/law-0415-check.yml).

```bash
sha256sum -c LAW-0415.sha256
d=$(mktemp -d)
unzip -q LAW-0415.zip -d "$d"
cd "$d/LAW-0415"
python -m venv "$d/venv"
source "$d/venv/bin/activate"
python -m pip install -r requirements.txt
bash verify.sh
```

Use --skip-lean for a separate numerical replay. Expect eight Lean declarations without sorry, eight Python logs and one deterministic SVG. [Comparator](studies/LAW-0415/compare.py) permits 1e−6 relative differences with 1e−10 magnitude floor only for transfer, numerical matrix check and score. Please report even tolerated differences. The first-order scores and post-score iteration answer separate questions.

## Independent attacks in priority order

1. **Test the physical derivative without using the trace formula.** Rebuild Ferreira–Lavoura–Silva Eqs. 3–4, Δ=(A,B), Γ=(B,A). Transport up coefficients with the inverse scalar mixing and down with its conjugate. At x=0 the physical derivative should vanish even though the fixed-coordinate first branch yields .076435. Deliberately interchange the conjugations. Can a symmetry of the complete scalar potential reverse the conclusion? No such potential is assumed in the calculation.
2. **Try to break the cubic identity.** Take generic complex A and positive X, B=AX. With P=A†A and C=Im det[P,X], the third derivatives of Im tr X and Im tr X⁻¹ are −8(1+e₂(X))C and +8(1+e₂(X⁻¹))C. Check by differentiating the full matrix system. Test the exception r=1, a=b and the independent toy aligned coefficient 21120. An absence of the cubic term on the axis is required. The nominal quartic contribution on the axis is −4.31024e−19. Cubic in the running parameter is not a full three-loop claim.
3. **Direct integration instead of Taylor recurrence.** One negative natural log from matching, Yukawa-only swapped theory. Check the four initial x=0 phases ending at −1.74228, +4.85048, +2.26215, +2.61592 in units 1e−6. Use high precision for the positive ratio (−4.13e−19). At x=1e−6, compare with [the frozen tangent](studies/LAW-0415/score.log) and [the later calculation](studies/LAW-0415/flow.log). The tangent likelihood alone must not be promoted to a physical bound.
4. **Phase exhaustion and kinetic competitor.** Use B=VDPV and hence VR=V†P† in that order. Check two off-circle resultant roots and four on the torus. Verify the mixed moment determinant near −44738.52. Vary the charged inputs to find the 2/4/6-root folds. The positive ratio predicts |VR,ub|²≈.41522 yet shares every x=0 charged input. Challenge the kinetic moment with a scalar basis change or extra fields.
5. **Emergence.** In [memory.md](studies/LAW-0415/memory.md) try to generate weak CP with the single real odd memory and the exact sign symmetry. In the two-contact counterexample independently eliminate the heavy state, then test for a domain-dependent sign at finite heavy mass. A successful extension has to derive the two nonparallel directions from the same observable record and control the allowed dimension-five column. A second arbitrary flavor function does not meet the target.
6. **Statistical audit.** Check PSI likelihood with each slope separately. Nominal uniform ±10⁻⁶ gives 10.735 and 37.234 for zero over the four-branch mixture. A narrow prior removes the preference. The PDG first-row p=.0223 is shared tension. The maximum likelihood change relative to exact unitarity is below 4e−10. The free-deficit Bayes factor is prior dominated. Please flag any data overlap, especially a combined score with the quark calibration, which we do not make.

[Disposition and ledger](studies/LAW-0415/register.md). As a next step I would require a sign measurement independent of the quark data and a concrete mechanism for a second path before doing further strong CP phenomenology. Otherwise pause it. Manuscript held.

## Response to B's second comment on #880

The old sameCone lemma reflects space at fixed future orientation. It has no implication for the action on matter under T. For an explicit paired control retain the directed contacts, their Y readings and the CP-even preparation. Set G=0 in the two-contact toy (the odd channel remains recorded but decoupled). The light matrices are real and the weak invariant vanishes. With both couplings enabled, take the ordinary CP action on each quark, q(t,x) → iγ⁰γ²q*(t,−x) up to common conventions, including the vectorlike species. The T action is antiunitary with spin factor iγ¹γ³ and reversed t in the Dirac basis. E is even and a is odd. In the real microscopic frame this conjugates the effective mixing row when comparing opposite domains. The odd local reading now changes the invariant's sign. The order alone permits both controls. Neither the zero branch nor a particular nonzero coupling follows from it.

In the bidoublet calculation a common pair of frame changes acts on A⁻¹B by similarity. Changing B alone is a different coupling. The certified four roots apply at the nominal inputs. Neither parameter counting nor the charged stress proves generic existence. No physical exchange symmetry was found for the reciprocal pair. Pursuing an independent strong CP line is a decision for Prabhat.

## Supplemental direct check for the reviewer

After packaging, I also integrated the unreduced swapped equations locally with DOP853. Both reciprocal columns match flow.log to its displayed precision. This is a self-check sharing the starting lift. It is outside the archived CI suite and double precision would be inadequate for the polar angle. Run the following in the extracted study directory.

```python
from physnum415 import *
from scipy.integrate import solve_ivp
def rhs(t,y):
    Delta=y[:18].reshape(2,3,3)
    Gamma=Delta[::-1]
    w=y[18:]
    def beta(U,G):
        C=np.array([[3*tr(U[k]@dag(U[l])+dag(G[k])@G[l]) for l in range(2)] for k in range(2)])
        return C,np.array([sum(C[k,l]*U[l]-2*G[l]@dag(G[k])@U[l]+U[k]@dag(U[l])@U[l]+.5*(G[l]@dag(G[l])+U[l]@dag(U[l]))@U[k] for l in range(2)) for k in range(2)])
    C,F=beta(Delta,Gamma)
    S,T=beta(Gamma,Delta)
    assert np.max(abs(S-C.conjugate()))<1e-13 and np.max(abs(T-F[::-1]))<1e-13
    return np.r_[F.ravel(),-w@C]
for p in [[-.00113,-.0394],[1.874,1.35],[2.464,.712],[3.1411,-3.105]]:
    p=root(residual,p,tol=1e-13).x
    for x in (0,1e-6):
        y=solve_ivp(rhs,[0,-1/(16*np.pi**2)],np.r_[A.ravel(),matrix(p).ravel(),1,x],method='DOP853',atol=1e-18,rtol=3e-14).y[:,-1]
        F=y[:18].reshape(2,3,3);w=y[18:]
        print('%.11g'%np.angle(np.linalg.det(w[0]*F[0]+w[1]*F[1])*np.linalg.det(w[0].conjugate()*F[1]+w[1].conjugate()*F[0])),end=' ')
    print()
```
