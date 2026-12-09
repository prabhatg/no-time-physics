"""B119 study definitions. Call 'prepare' after predecessor verification; score separately."""
from pathlib import Path
import sys,subprocess,shutil,json,os,platform
import numpy,scipy
ROOT=Path(__file__).resolve().parent
studies=[
("T323","Signed Ramsey reading after reversing the kick loop","spin_y","Ramsey y","Ramsey y is odd under orientation reversal even when both instruments finish at zero displacement and recoil.","The competitor keeps absolute phase-space area, calibrated on the positive loop. It predicts the same sign for its reverse.","Single mechanical drive calibration transfers to a quantum loop in the supplied oscillator; phase gain is calibrated separately."),
("T324","Changing trap impedance at fixed action-to-phase calibration","spin_x","Ramsey x","Two oscillator constructions have the same readout conventions and different impedance. A transfer of the action calibration is conditional on the same quantum representation of translations.","The competing material law uses ℏ_eff times m/m₀. It agrees at m=m₀, including the calibration loop.","Held-out material transfer of a fitted action-to-phase scale, under a common supplied quantum representation."),
("G385","Measuring the displaced trap centre with a position port","x","L₀","The driven wave packet's independently read mean position tests the spatial response at fixed impulse calibration. This is a displacement against a supplied length standard.","The rival gives the reference displacement per signed X-pulse for all materials, irrespective of trap impedance.","Held-out mechanical displacement from a force/impulse calibration, with independent position readout."),
("G386","Regenerated drive work on a closed recoil loop","work","E₀","The pulse-by-pulse oscillator energy readback gives the signed source work relative to the ground state. For a closing loop the source can recover its work even with a surviving Ramsey phase.","The rival assigns a positive independent kick cost to each pulse. It agrees on a single kick.","Held-out drive work from the impulse calibration and a separately specified harmonic trap."),
("G387","Ramsey readout after an unread which-arm measurement","tag","conditional bright fraction","A which-arm tag changes the Ramsey contrast even when the oscillator energy, path and return probabilities are held fixed. The port reports the detected bright fraction and includes outcome-dependent detection.","The rival treats the tag as a passive classical label and retains the undisturbed spin coherence while applying the same binary detection efficiencies.","Held-out quantum measurement disturbance and detection from the drive and registered meter coupling.")
]
loop=[(1.,0),(0,1.),(-1.,0),(0,-1.)]
anti=list(reversed([(-a,-b) for a,b in loop]))
openword=[(.6,0),(0,-1.15),(.35,.55)]
def case(name,word,m=1.,w=1.,q=1.,tag=0,role='held-out',bank=None):
    return dict(name=name,word=word,mass=m,omega=w,charge=q,tag=tag,role=role,bank=len(word)+1 if bank is None else bank)
cases0=[case('reference-loop',loop,role='calibration'),case('reference-kick',[(0,1.)],role='calibration'),case('idle',[(0,0)],role='null'),
        case('reverse',anti),case('heavy-loop',loop,2.3,.68,1.28),case('light-reverse',anti,.72,1.37,-.88),
        case('heavy-open',openword,2.3,.68,1.28,.91),case('light-open',[(.3,0),(0,.9),(-1.4,.2)],.72,1.37,-.88,.68),
        case('tagged-reverse',anti,1.7,.89,1.18,1.45),case('tagged-positive',loop,1.7,.89,1.18,1.45),
        case('unfunded',anti,1.8,.82,1.15,.9,bank=4)]
def run(cmd,cwd):
    return subprocess.run(cmd,check=True,cwd=cwd,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','OPENBLAS_NUM_THREADS':'1'},capture_output=True)
def prepare():
    for sid,title,port,unit,meaning,rival,level in studies:
        d=ROOT/sid
        d.mkdir(exist_ok=False)
        for f,out in [('impulse.py','impulse.py'),('run119.py','run.py')]:
            shutil.copy(ROOT/'shared'/f,d/out)
        spec=dict(id=sid,title=title,port=port,unit=unit,meaning=meaning,alternative=rival,level=level,cases=cases0)
        (d/'input.json').write_text(json.dumps(spec,indent=2)+'\n')
        (d/'protocol.md').write_text(f"""# {sid} · {title}

## Registered comparison

B118’s signed spin slopes resolve the otherwise identical counters on the selected paths. This motivates reversing the orientation of the same physical drive loop here. In one held-out direction the trap has intermediate recoil but zero endpoint net work. Retain the intermediate work and score the terminal Ramsey quadrature independently.

Does a single impulse calibration and a closed-loop phase calibration predict {unit} for the held-out words and materials in input.json? {meaning} {rival} Primary success requires maximum absolute forecast error ≤0.01 {unit} on every held-out history with funded returned readout. Reject the competitor if at least one held-out error exceeds 0.03 {unit}. No changes to forecasts after scoring. A zero pulse and two calibration settings serve as controls. Re-evaluate at 38 and 52 Fock levels; differences larger than 1e-8 require numerical failure reporting. No random seed: ensemble means and all detector branch weights are exact apart from numerical approximation.

## Apparatus, units and observable

Prepare a trapped harmonic oscillator in its ground state and its control spin in +x. Only spin arm 1 drives the material. Coordinates X,P, mass m and angular frequency ω use L₀, p₀=M₀ω₀L₀, M₀ and ω₀. E₀=p₀²/M₀. Each ordered drive pair (u,v) requests dP=κ q v and dX=κ q u/(mω) in the trap's rotating frame. These are ideal quadrature-selective charge/drive couplings, with an external phase reference, known charge and trap impedance and a supplied ordering of events. Simultaneous u,v are one displacement. No flight time is inferred from pulse ordinal. The arm-1 wave packet is compared with an independently read oscillator position or number-energy port, or with a Ramsey port on repeated identically prepared systems. No joint measurement of incompatible observables on a single shot is assumed.

Reference records are ΔP=0.80 p₀ on an isolated q=1 positive P kick and (Ramsey x,y)=(0.757637148269,0.652675992788) on the oriented four-kick reference loop in input.json. The candidate uses κ=ΔP/(qv) and effective ℏ=κ²/atan2(y,x) in p₀L₀ per radian, assuming |φ_ref|<π, known positive polarity, and mω=1. An area in p₀L₀ divided by ℏ is radians. Divide the resulting phase by 2π for cycles. The source assumes a harmonic oscillator and spatial quadrature transducer. No elapsed time, metric, gravitational constant or light speed is extracted. A reference cross-calibration is not an absolute determination of Planck's constant.

## Registered reader and independent evaluator

The reader receives signed drive-port records, order, which-arm tag setting, calibrated reference records, mass, charge, trap frequency, efficiency and bank sizes. It cannot access latent amplitudes, evaluator's ℏ, Fock basis, lost detector outcomes, or the actual mechanical and Ramsey measurements before issuing its prediction. Analytically update each centre and accumulate (X dP − P dX)/(2ℏ) per pulse, carry the ground-state return overlap and the specified detector response. Multiplying the loop phase by −1 on reversal is tested at both signs. Predict endpoint work as (P²/m + mω² X²)/2 relative to the original packet. Pump and oscillator have opposite signed energy changes. The ideal regenerative pump and rotating-frame quadratures prescribe the coupling, energy balance and clock/length scales. No free electromagnetic propagation or circuit loss is modeled.

The evaluator instead propagates number-state amplitudes by the exponential of i(dP X_op − dX P_op)/ℏ with hidden κ=0.8, ℏ=0.9, and measures operator expectations, overlap with an unshifted reference arm and detector POVM. The separation checks quantitative transfer inside this specified Hamiltonian; both methods share its constitutive assumptions. For the unread tag, arm 0 marks |0> and arm 1 marks cos(t)|0>+sin(t)|1>, a prescribed degenerate meter. Tracing it reduces spin coherence. The tag channel reads +y among detections of efficiencies 0.91 bright and 0.83 dark. Other port readouts use independently calibrated, outcome-neutral efficiency 0.94. Mechanical port runs select arm 1 at probability 1/2. The input tag is coupled only in the tag experiment.

Each pulse survives transport with probability 0.985, each recorded pulse costs one token and a terminal read costs one. Count missed returns first, exhausted memories on returned runs next, and remaining detector losses or arm selections last. Report each terminal class per launch, the signed return-conditional reading and success per issued launch; unfunded latent benchmarks are logged with no observed reading. Here a quadrature denotes an expectation on replicate preparations, not an individual ±1 outcome or a precision guarantee from finite sampling. The evaluation includes the full named input file with calibration, null, signed reversal, held-out material, open and exhausted cases.

{level}
""")
        (d/'README.md').write_text(f"# {sid}\n\nRun `bash replay.sh` in this directory with the versions in environment.txt. The protocol and forecast precede the scoring commit. Raw path records and scores regenerate from input.json.\n")
        (d/'environment.txt').write_text(f"Python {platform.python_version()}\nNumPy {numpy.__version__}\nSciPy {scipy.__version__}\nOPENBLAS_NUM_THREADS=1\n")
        (d/'replay.sh').write_text('#!/bin/sh\nset -eu\nexport PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1\npython3 run.py forecast\npython3 run.py score\n')
        (d/'replay.sh').chmod(0o755)
        (d/'replay-targets.txt').write_text('forecast.csv\npaths.csv\nscores.csv\nsummary.json\nresult.md\nfigure.svg\n')
        run(['python3','run.py','forecast'],d)
        run(['git','init','-q','-b','main'],d)
        for key,val in [('user.email','research@no-time-physics.invalid'),('user.name','Time in physics simulation')]:
            run(['git','config',key,val],d)
        run(['git','add','.'],d)
        run(['git','commit','-qm',f'Freeze {sid} design, signed forecasts, apparatus and independent evaluator'],d)
def score():
    ss=[]
    for sid,*_ in studies:
        d=ROOT/sid
        run(['python3','run.py','score'],d)
        run(['git','add','.'],d)
        run(['git','commit','-qm',f'Record {sid} independent Fock and issued-reader outcomes'],d)
        ss.append(json.loads((d/'summary.json').read_text()))
    data=dict(title='Mechanical impulse and loop phase on a charged oscillator',studies=ss,
              finding=' '.join([ss[0]['finding'],ss[3]['finding']]),
              interpretation='A signed drive impulse and one reference loop fix predictions for additional material impedances, open ends, regenerated work and an unread meter in this harmonic model. A closed cycle can return all net mechanical work yet leave an orientation-dependent Ramsey reading.',
              supplied='Harmonic trap, unitary displacement law, rotating phase reference, force and position standards, ordering and pulse survival, readout efficiencies and bank, initial state, action calibration. The hidden benchmark supplies ℏ=0.9 in reference action per radian.',
              next='Test the clock and mechanical transfer when a driven packet leaks into an unresolved material mode and the bath can store which-arm information.')
    (ROOT/'B119.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':
    {'prepare':prepare,'score':score}[sys.argv[1]]()
