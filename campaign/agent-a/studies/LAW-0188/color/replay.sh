set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=.. LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 all.sha256 sparse.sha256 probe.sha256
lean Retarded.lean | diff -u Retarded.log -
python3 -B guard.py | diff -u guard.log -
python3 -B su.py | diff -u records.log -
for f in influence extra score sparse probe;do
    python3 -B "$f.py"|diff -u "$f.log" -
done
echo 'Verified conditional SU(2) color transport'
