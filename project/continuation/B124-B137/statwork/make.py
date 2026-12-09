import argparse
import json
import os
import platform
import shutil
import subprocess
from pathlib import Path
from designs import BATCHES
from adapt import intervention, apply

ROOT=Path(__file__).resolve().parent
def git(d,*args):
    subprocess.run(['git','-C',str(d),*args],check=True,stdout=subprocess.DEVNULL)
def case_table(batch,ix):
    if batch==120:
        schedules=[[0,1,2,1],[0,2,1,2,0,1],[2,0,1,0,2,1],[1,0,2,1,2,0]]
    if batch==125:
        schedules=[[1,0,2,1],[2,1,0,1,0,2],[0,2,1,2,1,0],[1,2,0,1,0,2]]
    if batch==130:
        schedules=[[2,1,0,1],[1,0,2,1,2,0],[1,2,0,1,0,2],[0,2,1,2,0,1]]
    if batch==135:
        schedules=[[0,1,2,0],[1,0,1,2,0,2],[2,1,0,2,1,0],[0,1,2,1,0,2]]
    cases=[]
    for j,seq in enumerate(schedules):
        seq=seq[ix%len(seq):]+seq[:ix%len(seq)]
        base=1+(ix%3)
        patterns=[[0,0,0,0],[2,-3,1,-2,4,-1],[-2,1,4,-3,2,-2],[3,1,-2,4,-1,-3]]
        fields=[v*base for v in patterns[j]]
        if batch==130:
            fields=fields[::-1]
        if batch==135:
            fields=[-v for v in fields]
        cases.append(dict(label=['neutral','drive-A','drive-B','new-material'][j],profile=[0,1,-2,2] if j!=2 else [2,-1,0,3],
            beta=[1.,.85,1.25,1.1][j],repulsion=[0,1,3,2][j],neutral_jumps=375,neutral_trials=1000,
            flanked_jumps=150,source_neutral=.375,source_factor=.4,source_spectator=(batch==135),
            fields=fields,bonds=seq,kicks=[1,2,-1] if j<3 else [1,-2,3],phase_unit=[.24,.24,.24,.36][j],
            budget=([2,3,2,4][j] if batch!=125 else [3,3,4,3][j]),token=.125 if j<3 else .1875,
            springs=[2.,3.,5.,4.] if j<3 else [4.,2.5,8.,3.],loads=([0.]*4 if j==0 else [.15,.7,-.2,1.5]),
            rests=([1.]*4 if j<3 else [.85,1.1,1.25,1.05]),feedback=(batch==125),
            error=[.5,.12,.24,.08][j]))
    return cases

SUP=('The simulator stipulates four ordered sites with open ends, nearest-neighbor exposure order, a two-excitation '
     'Gibbs preparation, site potential, pair repulsion, bath inverse temperature, the contact kernel, and one synthetic '
     'neutral calibration per bond class. Detector heat per debit, recoil levers, phase gain in radians per impulse, '
     'local forces, Hooke compliance and length units are supplied. The simulator has event order and no continuous '
     'duration. No laboratory temperature, elapsed time, universal action scale, ℏ, c, G or metric is inferred.')

def freeze(batch, predecessor, decision):
    lane=ROOT/f'B{batch}'
    lane.mkdir(exist_ok=True)
    crossed, adaptation=intervention(ROOT,batch,predecessor)
    decision += " "+adaptation
    if batch>=125:
        decision += (" B120 T326 failed its registered forecast with error 0.0271414557. The independent evaluator "
                     "multiplied sequential hop signs by the three lever entries using zip, stopping after three "
                     "contacts. The registered apparatus instead selects a lever by bond at every contact. Prior "
                     "phase/current diagnostics and phase counter witnesses in B120 are affected. Population, "
                     "jump count, work, heat, funding and rod diagnostics are independent of this error. The "
                     "original archive and failed score are retained. This evaluator implements the registered "
                     "bond-indexed lever for all contacts. Freeze a separate four-hop regression: start with mask 5, "
                     "request successive bond swaps 0,2,1,1 and require all four to succeed. Their signed lever "
                     "sum is +1−1+2−2=0, and the in-phase contrast must be 1, both to 1e−12. The old chronological "
                     "zip would give +2. G400 tests the correction on previously unexamined feedback schedules.")
    for ix,(id,title,key,unit,mode,sep,question,interp) in enumerate(BATCHES[batch]):
        d=lane/id
        if d.exists():
            raise RuntimeError(f'{d} exists')
        d.mkdir()
        for f in (ROOT/'templates').glob('*.py'):
            if f.name!='relaxation.py' or id=='T364':
                shutil.copyfile(f,d/f.name)
        level=('Cross-instrument simulated ensemble forecast from a kinetic calibration' if key in ('rod','phase','current','recorder','funded') else
               'Simulated population test of a local dynamics and calibration-equivalent alternative')
        denom='issued launch'
        primary='spectator' if batch==135 else 'barker'
        rival='barker' if batch==135 else 'metropolis'
        spec=dict(id=id,title=title,observable=key,unit=unit,primary=primary,rival=rival,rival_mode=mode,
                  expected_separation=sep,denominator=denom,interpretation=interp,supplied=SUP,cases=apply(case_table(batch,ix),batch,crossed),
                  level=level,previous_public_commit=predecessor,choice_after_predecessor=decision)
        if id=='T364':
            for c,f in zip(spec['cases'],[0,3,-2,4]):c['relax_field']=f
        (d/'study.json').write_text(json.dumps(spec,indent=2)+'\n')
        alt={'law':'The alternative transition kernel below predicts the same named reading.',
            'common_phase':'Competing counter goes through +phase_unit at every jump, calibrated on one positive unit-lever jump.',
            'blind':'Competing forecast omits the measured mutual information in the exponential weight.',
            'rigid':'Competing spatial forecast is the sum of unloaded segment lengths.',
            'passive_memory':'Competing ideal recorder debits no bank energy.',
            'postselect_identity':'Competing estimate substitutes the mean exponential work of funded returns.',
            'all_funded':'Competing estimate counts every returned trajectory as funded.'}[mode]
        v='The forecast separation must exceed '+str(sep)+' '+unit if sep else 'Both laws must agree to 1e−9 '+unit
        proto=f"""# {id} · {title}

{question}

This registered numerical study follows verified public commit {predecessor}. {decision}

## Primary test

The scored reading is **{key}**, in {unit}, averaged over every issued launch. {alt} The primary ensemble forecast must agree with the independent evaluator to 1e−9 in the stated unit in every case. {v} on at least one held-out case (for a registered null, agreement on *all* held-out cases). Failure is preserved. The neutral, unforced, noninteracting specimen is a control. The other three scheduled configurations are held out from calibration. The independently supplied gains of the final clock/ruler material change in the final case. Numbers in study.json give all signed bond orders, energies, scales and budgets. No random seed is used; all possible paths of the finite system are enumerated.

## Exchange dynamics and alternatives

A four-site open exclusion chain has exactly two mobile excitations. Site labels 0 through 3 are supplied. The initial Gibbs distribution is restricted to those six configurations. In energy units the Hamiltonian is H=(V N_adj + f Σ_i profile_i n_i)/10. At contact j the external control quenches the field to f_j and exposes only bond b_j to a bath at inverse temperature β. A final isolated quench restores f=0. Swapping unequal local occupancies changes internal energy by ΔE. Equal local occupancies cannot move. For a synthetic neutral two-site calibration the stipulated exact ensemble mass is 375/1000 per prescribed exposure (ratio of analytic masses, no sampling uncertainty). With q so calibrated the heat-bath rule accepts with probability 2q/(1+exp(βΔE)); the alternative Metropolis rule accepts with q min(1,exp(−βΔE)). Both satisfy local detailed balance and the same neutral calibration. For the spectator apparatus only, the true heat-bath rule further multiplies both rates by the same factor when an immediate flanking site is occupied. Its second neutral calibration gives 150/1000 for such a bond. The old unblocked heat-bath law retains the isolated calibration but misses this effect. Its residual on the added flanked calibration is reported by those two registered frequencies. In all other batches the source has no spectator multiplier. All transitions conserve particle number. The system has two mobile excitations; this is a finite many-body test.

Rightward hops impart the specified signed lever impulse; leftward hops give its opposite. An in-phase torsional reader with a supplied gain γ radians per impulse reads cos(γΣJ). The jump ticker increments once per accepted exchange. Single rightward jumps at bond 0 agree in both clock constructions. This model supplies their coupling and clock order; it gives no elapsed SI time. Each spring i satisfies k_i(l_i−l0_i)=F_i n_i, with independent supports balancing the section loads. Its direct equilibrium-length read is Σ_i l_i. No speed or radar conversion is used. Spring work to prepare this passive replica is outside the chain-bath energy balance. It has independent load actuators and does not feed back.

## Trajectory work, entropy, recording and clocks

Quenches supply work W; local swaps take heat Q into the chain. Each path must close ΔH=W+Q within 1e−9. The raw table retains every microscopic initial/final state, sequence, branch, work, heat and probability. The independent evaluator prints a reverse-protocol probability for each open-loop history, starting from the final Hamiltonian's Gibbs prior and applying reversed contacts under each recorded field. Check log(P_F/P_R)=βW per path within 1e−9. Its ensemble consequence is ⟨exp(−βW)⟩=1. The reported finite-chain plus bath entropy is ΔS_chain−β⟨Q⟩ in nats; mean dissipated work in nats is β⟨W⟩. These can differ when the final ensemble is out of equilibrium. β is inverse energy; k_B=1 sets entropy units.

Only feedback cases measure site 1 before the third quench with a binary symmetric channel of specified error. Bit 0 reverses subsequent field signs. The informational weight I=ln[P(bit|site)/P(bit)] uses issued frequencies; with the final Hamiltonian shared by all feedback branches the generalized closed-cycle identity predicts ⟨exp(−βW−I)⟩=1. The stored branch bit consumes one additional write in the passive instrument recorder. The controller obtains its own copy with separate ideal power/storage; it can still control a path after that passive recorder exhausts. The two-state memory entropy is listed in nats. This model does not specify a memory-erasure cycle. [Sagawa and Ueda, Phys. Rev. Lett. 104, 090602](https://doi.org/10.1103/PhysRevLett.104.090602)

The terminal receiver registers a return when the left two sites recover their initial total excitation; this is closure of a material sector and has no flight-time interpretation. A finite, initially charged instrument bank debits one token per jump write and an additional token for feedback branching, each consumed token appearing as heat in a separate instrument reservoir. Writes stop when the bank empties. A returned read requires one more token. A missed or exhausted read has zero issued signal. Every positive-weight path remains in all issued denominators. Conditional phase, tick and rod signals use paid returns only. Readings reported on all paths represent independent evaluator/predicted experiments; the paid recorder has access only to its own charge counter, paid local jump record and terminal reading on closure. Ordered hidden path, unvisited sites, Gibbs probabilities and protocol temperatures are unavailable to the recorder. The ensemble forecaster knows the stipulated prepared apparatus, including kinetics and fields; it cannot identify individual hidden moves. This is an ensemble transfer claim. Independently compare the funded, per-trajectory 0.01 target for phase and rod: bin exact evaluator histories by initial mask, jump count, feedback bit and known terminal closure, keep the widest range on each preparation, and report half that range as the best worst-case error of this reduced counter. Ties use first path in enumeration order. A range wider than 0.02 refutes a uniform individual guarantee on that preparation.

## Verification and limits

The frozen forecast propagates binned probabilities of material configurations and integrated observables with tuple occupancies. The independent evaluator recursively enumerates complete bit-mask histories, carries quench work and exchange heat separately, and multiplies reverse conditional probabilities. The spanning quantity and the same-material control must both be retained. Mass and the terminal partition must close to 1e−9. No laboratory measurement was used. {SUP}
"""
        if id=='T364':
            proto += ("\n## Additional held-field relaxation test\n\nQuench once to field 0,3,−2,4 in the four preparations and repeatedly expose "
                      "bonds 0,1,2 in complete sweeps. A separately powered direct right-site population reader on independently prepared ensembles "
                      "samples after 0,1,2,4,8,16,32,64,128,256,512 sweeps. Freeze both predicted population curves from the isolated and flanked "
                      "neutral calibrations. Read the first integer sweep whose residual falls to half the initial distance from finite-chain Gibbs "
                      "equilibrium, assigning 0 for the stationary null. Check the full 513-point source-vs-forecast maximum below 1e−9 and "
                      "terminal equilibrium discrepancy below 1e−6. The source builds a sweep transition matrix from enumerated paths. Positive "
                      "rates make the fixed-field chain ergodic. A supplied update order fixes the sweep count.\n")
        (d/'protocol.md').write_text(proto)
        (d/'forecast.md').write_text(f'# {id} forecast\n\n{question}\n\n{v}. {alt} Numerical population forecasts for every candidate kernel and recorded channel are frozen in forecast.json before starting the path evaluator. The exponents use natural logarithms.\n')
        (d/'README.md').write_text(f'# {id} · {title}\n\nRead [protocol.md](protocol.md) and [result.md](result.md). Reproduce with bash replay.sh under Python 3.11 or later. Unzip paths.csv.gz with gzip -dc. A launch is one complete prepared material cycle. Scores and numeric forecasts use the units in study.json.\n')
        (d/'environment.txt').write_text('Python '+platform.python_version()+'; Python standard library only. sha256sum, bash, git. No numerical packages.\n')
        (d/'replay.sh').write_text('#!/bin/sh\nset -eu\ncd "$(dirname "$0")"\nexport PYTHONDONTWRITEBYTECODE=1\npython3 run.py score\n')
        (d/'replay.sh').chmod(0o755)
        (d/'replay-targets.txt').write_text('counter-witnesses.csv\npaths.csv.gz\nscores.csv\nfigure.svg\nresult.md\nsummary.json\n')
        if id=='T364':
            with (d/'replay-targets.txt').open('a') as fp:fp.write('relaxation.csv\n')
        git(d,'init','-q','-b','main');git(d,'config','user.name','Time in physics research');git(d,'config','user.email','research@users.noreply.github.com')
        env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1')
        git(d,'add','.');git(d,'commit','-qm','Register protocol, apparatus, controls and independent calculations before forecast')
        subprocess.run(['python3','run.py','forecast'],cwd=d,check=True,env=env)
        git(d,'add','forecast*.json');git(d,'commit','-qm','Freeze candidate and competing numerical forecasts before scoring')

def score(batch):
    lane=ROOT/f'B{batch}'
    studies=[]
    for id,*_ in BATCHES[batch]:
        d=lane/id
        subprocess.run(['bash','replay.sh'],cwd=d,check=True)
        git(d,'add','.');git(d,'commit','-qm','Score the frozen forecasts on complete microscopic histories')
        studies.append(json.loads((d/'summary.json').read_text()))
    bits={120:('Do equal equilibrium kinetics give the same event clock?', 'The neutral-edge calibration and cyclic work identity leave kinetic freedom. A held-out relaxation, impulse clock, recorder or ruler measures combinations of actual exchange rates.','Drive the finite chain conditionally on a noisy material record and test whether the work identity needs its information term.'),
          125:('Feedback couples microscopic exchange, drive work and a material record','An independent noisy read changes the drive acting on the same material and therefore the distribution of work, phase, length and memory heat.','Reverse a complete microscopic protocol and ask how much of its fluctuation identity survives finite paid readout.'),
          130:('Reversal and the finite recorder in a driven exclusion chain','The reverse path product tests the fluctuation relation per path. Selecting the afforded material returns introduces a second path weighting.','Expose a blocked exchange to a spectator excitation; test whether a symmetric kinetic barrier can preserve reversibility yet change the clock and ruler.'),
          135:('A spectator changes clock readings and length while preserving the cyclic identity','A third-site occupancy can suppress both edge rates and evade a fluctuation-identity test. Isolated and flanked neutral contacts supply separate mobility calibrations.','Swap a fourth-site spectator between the two ends while keeping the nearest flanking occupation fixed, and test the range of the calibrated barrier.')}
    title,interp,nxt=bits[batch]
    finding=' '.join(x['id']+' '+x['finding']+' Registered checks '+x['status']+'.' for x in studies)
    out=dict(title=title,finding=finding,interpretation=interp,supplied=SUP,next=nxt,studies=studies)
    (lane/f'B{batch}.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('op',choices=['freeze','score']);p.add_argument('batch',type=int);p.add_argument('--predecessor');p.add_argument('--decision')
    a=p.parse_args()
    if a.op=='freeze':
        assert a.predecessor and a.decision
        freeze(a.batch,a.predecessor,a.decision)
    else:score(a.batch)
