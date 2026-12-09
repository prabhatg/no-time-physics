"""Each gravity study is selected and scored after a verified preceding public commit."""
import json
import subprocess
import sys
import time
from pathlib import Path
root=Path(__file__).resolve().parent.parent
import sys
if len(sys.argv) != 2:
    raise SystemExit("Supply one verified continuation batch number as an argument.")
for batch in (122,127,132,137):
    if batch != int(sys.argv[1]):
        continue
    previous=batch-1
    verification=root/"publish"/f"verified-B{previous}.json"
    while True:
        if verification.exists():
            try:
                record=json.loads(verification.read_text())
                head=subprocess.check_output(["git","-C",str(root/"repo"),"rev-parse","HEAD"],text=True).strip()
                if head==record["commit"] and len(record["original_archives"])==5:break
            except (KeyError,ValueError):pass
        time.sleep(1)
    report=subprocess.check_output(["git","-C",str(root/"repo"),"show",f"{head}:docs/B{previous}.md"],text=True)
    # Carry the actual predecessor's measured finding into the frozen selection.
    previous_finding=next(s for s in report.splitlines()[1:] if s and not s.startswith(("#","|","[")))
    selection={
      122:"Because the funded prior comparison concerns local records, switch instruments: a conserved B119 mechanical energy now drives a closed source. Test which interior gravitational probes still separate energy partition when no exterior observer can see a mass change.",
      127:"The preceding sector tests probe what a reduced state retains. B122 found a degenerate exterior clock under full stress accounting; the next controlled extension is a compact source with proper calorimetric energies, junction stresses and fixed ADM. Determine whether the weak-field result transfers.",
      132:"The previous batch and compact-source control motivate a change of geometry. B127 holds its exterior mass fixed while pressure and binding redistribute; now remove the static support and test whether equal-energy event histories remain indistinguishable when pressure performs expansion work.",
      137:"The preceding comparison leaves open which component of the cross-sector prediction can be independently checked against measurements. B132 separated dynamical pressure, endpoint redshift, angular distance and attenuation. Use already published clocks, angular orbital motion and acoustic distance contrasts; restrict the conclusions to the empirical ingredients actually tested.",
    }[batch]
    full=f'B{previous} ({head[:12]}) reported: {previous_finding}\n\n{selection}'
    p=subprocess.run([sys.executable,"-B",str(root/"gravitywork"/"prepare.py"),str(batch),full,"--score"],cwd=root)
    if p.returncode:sys.exit(p.returncode)
    print(f"B{batch}: complete",flush=True)
