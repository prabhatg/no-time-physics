from pathlib import Path
import hashlib
import json
import platform
import shutil
import sys
import numpy,scipy
from make119 import ROOT,run

def case(name,word,m=1,w=1,q=1,role='held-out',bank=None):
    return dict(name=name,word=word,mass=m,omega=w,charge=q,role=role,bank=len(word)+1 if bank is None else bank)

def spec(batch):
    if batch==124:
        echo=[(1.,0,.94),(0,0,-.94),(-1.,0,0),(0,.96,0)]
        loop=[(1.2,0,.95),(0,.95,-.74),(-.35,0,1.05),(0,-.7,-1.08)]
        half=[(0,.8,.9),(.8,0,.9),(0,-.8,.9)]
        return dict(model='memory',cuts=[14,20],title='Does the material return information as well as energy?',
        studies=[
         ('T335','Ramsey phase after a second encounter with the same mode','spin_y','Ramsey y','Multiple couplings can return coherence to the physical clock.'),
         ('T336','Restoration of spin visibility by a reversible matter memory','contrast','Ramsey contrast','Measure both transverse spin quadratures on separate identical ensembles to reconstruct contrast.'),
         ('T337','Phase on runs heralded by an empty material mode','herald_y','heralded Ramsey y','A vacuum projection on the memory selects a different material ensemble. The herald rate enters the launch denominator.'),
         ('G398','Central recoil energy after return from a resonant memory','central_E','E₀','The arm-tagged central number-energy port reads energy given back by a material mode.'),
         ('G399','Stored energy in the returning material mode','memory_E','E₀','A spatially separate number-energy port distinguishes reversible local storage from energy irreversibly distributed among fresh modes.')],
        cases=[case('uncoupled-cal',[(1.,0,0),(0,1.,0)],role='calibration'),case('one-exchange',[(1.,0,.73)],role='calibration'),
               case('zero-drive',[(0,0,.8),(0,0,-.5)],role='null'),case('unmix-echo',echo),case('mixed-loop',loop),
               case('heavy-revisit',half,2.3,.68,1.28),case('negative-charge',list(reversed(loop)),.72,1.37,-.88),
               case('full-swap',[(1.3,.3,1.5707963267948966),(0,.8,-1.5707963267948966),(.1,.7,.67),(0,.92,.68)]),
               case('memory-eraser',[(1.2,0,0),(0,1.2,0),(0,0,1.18)]),case('bank-exhausted',echo,bank=3)],
        level='The B119 impulse and action calibration transfer to an independently read resonant material mode inside a supplied quadratic quantum model.',
        rival='Replace the same returning mode by a vacuum mode at each new exchange, keeping emitted modes in the trace and conserving total energy. Compare unconditional Y with the actual conditioned Y for T337. On G399 the absorbing calorimeter sums stored and irreversibly emitted energy.',
        supplied='Two frequency-matched modes, a coherent exchange angle per pulse, a phase reference, harmonic traps, known materials and charge, vacuum initial preparations, Fock commutators with ℏ=0.9 p₀L₀/rad, beam-splitter coupling, detector efficiencies and the return protocol are supplied. No mode-resolved continuum bath, light propagation or gravitational interaction is calculated.',
        mechanism='For each (u,v,θ), displace central amplitude a by z=κq(u+iv)/√(2ℏ mω), accumulating Im(z a*) on the driven arm. Then mix the same two modes by the real rotation (a,b)→(a cosθ−b sinθ, a sinθ+b cosθ). The undriven spin arm remains vacuum. Read Ramsey overlap exp[iφ−(|a|²+|b|²)/2], energy of each mode ℏω times occupation, and for a vacuum herald on the memory, conditional y=2 Im(overlap)/(1+exp(−|b|²)). The ideal passive exchange conserves both modes’ joint excitation between driven events. A two-mode number-basis evaluator exponentiates each displacement and mixing generator and sums explicit number projections. The largest boundary populations are saved in every path.',
        next='Test the same impulse on finite-duration interactions for which a trap can move before the drive has finished.')
    if batch==129:
        return dict(model='finite',cuts=[36,52],title='Finite-duration impulses in a trap with an independently specified clock',
        studies=[
         ('T348','Signed Ramsey phase from work during a single extended pulse','spin_y','Ramsey y','Even one extended pulse encloses an interaction-picture area while the oscillator rotates.'),
         ('T349','Ramsey x at fixed analyzer phase in a new spring material','spin_x','Ramsey x','A new oscillator frequency changes phase and contrast during an otherwise identical impulse.'),
         ('G410','Position port at the end of a timed force segment','position','L₀','A separate terminal-coordinate measurement tests the impulse calibration over an extended interaction.'),
         ('G411','Momentum transfer after finite recoil and reversal','recoil','p₀','Integrated applied force need not equal terminal momentum when the restoring trap also exchanges impulse.'),
         ('G412','Regenerative work after a broad positive and negative drive','work','E₀','The energy measured spectroscopically on the driven arm tests work recovered by a finite source interval.')],
        cases=[case('impulse-cal',[(1.,.0001)],role='calibration'),case('undriven',[(0,2.7)],role='null'),
               case('half-turn',[(1.4,3.141592653589793)]),case('full-turn',[(2.4,6.283185307179586)]),
               case('reverse-pair',[(1.35,2.1),(-1.35,1.60)]),case('heavy-return',[(1.17,1.35),(0,.88),(-.84,2.54)],2.3,.68,1.28),
               case('light-long',[(1.5,2.86),(-.95,1.42)],.72,1.37,-.88),
               case('matched-impulse-short',[(1.4,.17)]),case('bank-exhausted',[(1.4,3.14),(-.7,.61)],bank=1)],
        level='Held-out quantum and spatial/mechanical port transfer of the same impulse and action calibration with independently supplied durations.',
        rival='Assign the exact integrated impulse as one sudden kick at the temporal midpoint of each interval. The rival and finite-drive model agree in the impulsive calibration limit and share free evolution, trap parameters and net applied force-time integral.',
        supplied='The external pulse clock fixes dt in ω₀⁻¹, with ω given per reference coordinate time. The harmonic Hamiltonian, linear coupling, mass, charge, length reference, drive amplitude, preparation, detector and all environmental rates remain inputs. The event schedule has an externally supplied physical duration.',
        mechanism='For each (s,dt) hold force F=κqs/dt constant. With θ=ωdt, R=exp(−iθ), b=F/[ω√(2ℏmω)], update a→Ra+b(1−R). Add b²(θ−sin θ)+Im[b(1−R)(Ra)*] to the relative arm phase. The analytic solution assumes a quadratic trap; it retains both the enclosed interaction-picture area and residual displacement. Evaluate independently via exp[−i dt(ℏω n−FX_op)/ℏ] on truncated number states. A common oscillator zero-point energy cancels between the spin arms. Reconstruct position, momentum, free-trap energy above vacuum and Ramsey overlap. After the drive is off the energy difference equals supplied work. The counterfactual midpoint impulse has no finite-drive self phase.',
        next='Test an actively squeezed material response, calibrating the pump independently of the final spin-motion readout.')
    assert batch==134
    return dict(model='squeezed',cuts=[70,104],title='Squeezing a material clock between calibrated displacements',
        studies=[
         ('T360','Ramsey phase under angle-selective parametric pulses','spin_y','Ramsey y','The orientation of material squeezing changes which part of an impulse affects the loop phase.'),
         ('T361','Ramsey x with matched and perpendicular displacement axes','spin_x','Ramsey x','Orthogonal displacements of equal magnitude reach distinguishable motional states and Ramsey contrasts.'),
         ('T362','Motional amplification and a trapped-ion squeezing comparison','recoil','p₀','Measure the simulated recoil on an arm tag. Separately compare two published estimates of squeezing from pump calibration and a spin-motion read.'),
         ('G423','Independent position readout of the squeezed material','position','L₀','The terminal position port measures a signed, material-dependent spatial response with a fixed impulse calibration.'),
         ('G424','Energy drawn by a phase-sensitive regenerative pump','work','E₀','A number-energy port detects how the direction of parametric gain changes final energy at fixed drive magnitude.')],
        cases=[case('gain-cal',[(.65,0,.27,0)],role='calibration'),case('unsqueezed-cal',[(.5,0,0,0),(0,.6,0,0)],role='calibration'),
               case('zero-drive',[(0,0,.39,1.8)],role='null'),
               case('orthogonal',[(0,.82,.48,0)]),case('oblique',[(.72,.27,.44,1.12),(-.43,.81,.52,.63)]),
               case('heavy-closed',[(.69,0,.42,.67),(0,.93,.47,-1.1),(-.69,0,.42,.67),(0,-.93,.47,-1.1)],2.3,.68,1.28),
               case('light-recoil',[(.9,0,.43,1.94),(0,-.68,.38,.65)],.72,1.37,-.88),
               case('isotropic-rival',[(.84,0,.49,3.141592653589793),(.2,.84,-.35,.8)]),
               case('harmonic-matched',[(1.28,.4,.37,.42),(.35,1.20,.41,-.86),(-.55,-.3,.28,.8)]),
               {**case('nonlinear-material',[(1.28,.4,.37,.42),(.35,1.20,.41,-.86),(-.55,-.3,.28,.8)]),'kerr':.82},
               {**case('opposite-splitting',[(1.28,.4,.37,.42),(.35,1.20,.41,-.86),(-.55,-.3,.28,.8)]),'kerr':-.82},
               case('bank-exhausted',[(.5,0,.3,0),(0,.7,.33,1)],bank=2)],
        level='Transfer test of the B119 action/impulse calibration for both harmonic and nonlinear held-out material. T362 also benchmarks a published laboratory calibration, retrospectively.',
        rival='Replace the squeezed material by a scalar amplitude gain exp(r) on every kick. At the amplified-axis calibration this gives exactly the same recoil, displacement and Ramsey response. Only the orthogonal and rotated axes distinguish the maps.',
        supplied='Each squeeze angle, pump duration/gain, phase reference, trap frequency, quadrature Hamiltonian, unit conversion, preparation and ideal regenerative driver are supplied. The external pump can exchange work. The nonlinear fixture includes an integrated Kerr splitting; it agrees identically on energies at n=0,1. There is no independent microscopic derivation of the drive law or of ℏ.',
        mechanism='For each (u,v,r,θ), apply to both arms the squeeze S, displace driven arm 1 by z=κq(u+iv)/√(2ℏmω), then invert the squeeze. The predicted effective displacement is z cosh r + exp(iθ) z* sinh r. Accumulate oriented area and endpoint overlap as for B119. The evaluator instead applies S=exp[(r/2)(exp(−iθ)a²−exp(iθ)a†²)], the untransformed displacement and S† in the truncated Hilbert space. Recover work as terminal excitation energy, including both drive and pump; it does not separately determine their work partitions. On the registered nonlinear held-outs the benchmark applies exp[−iχ n(n−1)/2] after each squeeze/displace/undo block, including the final block, with χ=±0.82 rad. This shifts only multi-quantum states. The external interaction is switched off for the read. The base law calibrated on an ideal harmonic trap continues to issue the same predictions for both signs and the matched unsplit material; preserve its original pass or fail globally. The Kerr channel commutes with the number-energy port during its application but can alter the work of later drives. Fock truncation refinement tests the evaluator independently of the candidate. No modified law is fitted to these observations.',
        next='On fresh paths test whether two-mode material memory can spoil the same quadrature-gain calibration while the gain-axis control and total energy still agree.')

def prepare(batch,prior,extra=None,source=None):
    b=spec(batch)
    if extra:
        b['cases'].append(extra)
        prior+=' The last held-out word uses a signed actuator impulse on a returned predecessor path. Define one source momentum unit as one p₀ for this test port. This additional conversion is assumed. The reader receives the actuator record rather than the evaluator’s traveler momentum. The transfer tests the transducer inside each assigned model. predecessor_record.json gives exact provenance.'

    for sid,title,port,unit,meaning in b['studies']:
        d=ROOT/sid
        d.mkdir(exist_ok=False)
        for module,name in [('impulse.py','impulse.py'),(b['model']+'.py',b['model']+'.py'),('run_later.py','run.py')]:
            shutil.copy(ROOT/'shared'/module,d/name)
        if extra:
            (d/'predecessor_record.json').write_text(json.dumps(source,indent=2)+'\n')
        summary=dict(id=sid,title=title,model=b['model'],port=port,unit=unit,meaning=meaning,cases=b['cases'],cuts=b['cuts'],level=b['level'],supplied=b['supplied'])
        (d/'input.json').write_text(json.dumps(summary,indent=2)+'\n')
        lab=''
        if sid=='T362':
            lab='''\n## Independent laboratory comparison (retrospective)\n\nM. Affolter et al., Phys. Rev. A 107, 032425 (2023), Sec. III A, Fig. 2, report r inferred from a drive-voltage/duration calibration and a separate Ramsey fit. Both numbers were known at design time. Score fit minus calibration and report individual errors; only as a sensitivity calculation combine errors assuming zero covariance. The actual covariance is unknown, so no independent discovery significance is assigned. The paper's fit includes uncertainty in mean thermal occupation and pertains to 86±10 beryllium ions in a Penning trap. The parameters of this apparatus replace the simulator's κ and dimensionless time standard in this retrospective check. The reading tests consistency of coupling estimates within that implementation; it cannot validate universal ℏ or a clock-free oscillator. [Source](https://doi.org/10.1103/PhysRevA.107.032425)\n'''
            (d/'laboratory_source.json').write_text(json.dumps({'source':'Affolter et al., Phys. Rev. A 107, 032425 (2023), Sec. III A and Fig. 2','doi':'10.1103/PhysRevA.107.032425','pdf':'https://tf.nist.gov/general/pdf/3221.pdf','drive_calibration':'stroboscopic applied voltage and duration','voltage_duration_r':1.3,'sigma_drive':.2,'fitted_r':1.25,'sigma_fit':.2,'mean_thermal_n':.38,'sigma_thermal_n':.2,'ion_count':86,'sigma_count':10,'covariance':'unreported'},indent=2)+'\n')
        (d/'protocol.md').write_text(f"""# {sid} · {title}

## Hypothesis selected from the preceding results

{prior} The present observable is {port} in {unit}. {meaning} The primary forecast and competitor are fixed separately for every complete preparation. {b['rival']}

## Dynamics, calibrated records and hidden inputs

{b['mechanism']}

Before scoring, fix the B119 isolated charge-drive measurement ΔP=0.80 p₀ with q=v=1, and closed-loop Ramsey reference (x,y)=(0.757637148269,0.652675992788). Use κ=0.80 and ℏ_eff=κ²/atan2(y,x) on the calibrated branch |φ|<π. The forecast uses only these public calibrations, prescribed drive settings, order, material properties and meter settings. It never reads latent amplitudes or primary measurements. A spin |+x> provides a stationary reference arm; driven-arm mechanical readings are selected in independent, identically prepared runs. The evaluator supplies state-vector dynamics, hidden κ=0.8 and ℏ=0.9 and internal number projections. The two calculations share the posited physical Hamiltonian. {b['supplied']}

Units are L₀, p₀=M₀L₀ω₀, E₀=p₀²/M₀. Action is p₀L₀; radians equal action divided by ℏ and cycles equal radians divided by 2π. The initial center and material state are fixed. The data are simulated ensemble expectations, with no statistical claim about single trial outcomes.

## Locked forecasts, cases, raw record and failure criteria

All word coordinates, states, calibration/null/held-out roles and bank sizes are frozen in input.json. Retain failed numerical and held-out scores. A primary maximum absolute funded, returned conditional-mean error >0.01 {unit} or a primary cutoff change greater than 1e-8 fails the corresponding test. A rival discrepancy above 0.03 {unit} on any funded held-out case discriminates the mechanisms. Compare evaluator dimensions {b['cuts'][0]} and {b['cuts'][1]} per mode. Pulse survival 0.985, one paid write per pulse, one terminal token, detector efficiency 0.94. On mechanically tagged reads the selected arm fraction is 1/2; a specified memory herald uses its measured projection weight. Counts are per issued launch: missed, exhausted after return, selection or detector loss, and funded detected. Report the target latent reading even on missing runs, with no fabricated conditional value for an empty selection. Use the funded signed observable times registration probability for the issued signal.

{b['level']}{lab}""")
        (d/'README.md').write_text(f"# {sid}\n\nRun `bash replay.sh` with environment.txt. Source, protocol and forecast are frozen before the scoring commit. input.json defines every case.\n")
        (d/'environment.txt').write_text(f"Python {platform.python_version()}\nNumPy {numpy.__version__}\nSciPy {scipy.__version__}\nOPENBLAS_NUM_THREADS=1\n")
        (d/'replay.sh').write_text('#!/bin/sh\nset -eu\nexport PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1\npython3 run.py forecast\npython3 run.py score\n')
        (d/'replay.sh').chmod(0o755)
        (d/'replay-targets.txt').write_text('forecast.csv\npaths.csv\nscores.csv\nsummary.json\nresult.md\nfigure.svg\n'+('laboratory.csv\n' if lab else ''))
        run(['python3','run.py','forecast'],d)
        run(['git','init','-q','-b','main'],d)
        for key,val in [('user.email','research@no-time-physics.invalid'),('user.name','Time in physics simulation')]:
            run(['git','config',key,val],d)
        run(['git','add','.'],d)
        run(['git','commit','-qm',f'Freeze {sid} hypotheses, competing forecasts and sources'],d)
def score(batch):
    b=spec(batch)
    out=[]
    for sid,*_ in b['studies']:
        d=ROOT/sid
        run(['python3','run.py','score'],d)
        run(['git','add','.'],d)
        run(['git','commit','-qm',f'Record {sid} held-out readings and numerical refinement'],d)
        out.append(json.loads((d/'summary.json').read_text()))
    finding=out[0]['finding']+' '+out[-1]['finding']
    inter=b['level']+' '+b['studies'][0][-1]
    if batch==134:
        inter+=' In the retrospective Affolter et al. trapped-ion comparison, r_fit=1.25±0.20 and r_drive=1.30±0.20. The −0.05 residual has unknown calibration covariance.'
    (ROOT/f'B{batch}.json').write_text(json.dumps(dict(title=b['title'],studies=out,finding=finding,interpretation=inter,
                                     supplied=b['supplied'],next=b['next']),indent=2)+'\n')
if __name__=='__main__':
    if sys.argv[2]=='prepare':
        prepare(int(sys.argv[1]),sys.argv[3])
    else:
        assert sys.argv[2]=='score'
        score(int(sys.argv[1]))
