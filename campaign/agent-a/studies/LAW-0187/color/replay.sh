set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 LC_ALL=C
unset PYTHONOPTIMIZE
sha256sum --quiet -c freeze.sha256 extended.sha256 reach.sha256
lean Color.lean | diff -u Color.log -
python3 -B checks.py | diff -u checks.log -
here=$PWD
if [[ ${1:-} == --full ]]; then
    dir=$(mktemp -d)
    trap 'rm -rf -- "$dir"' EXIT
    ( cd "$dir"
      python3 -B "$here/sea.py"
      python3 -B "$here/continue4.py"
      python3 -B "$here/reach.py" )
elif [[ -n ${COLOR187:-} ]]; then
    dir=$COLOR187
elif [[ -e d2_0.dat ]]; then
    dir=$here
elif [[ -e /tmp/color187/d2_0.dat ]]; then
    dir=/tmp/color187
else
    echo 'Verified SU(3) algebra only. Set COLOR187 to the absolute records directory or rerun with --full to check samples.'
    exit 0
fi
( cd "$dir"
  sha256sum --quiet -c "$here/records.sha256"
  python3 -B "$here/read.py" | diff -u "$here/read.log" -
  python3 -B "$here/read_reach.py" | diff -u "$here/reach.log" -
  python3 -B "$here/flavors.py" | diff -u "$here/flavors.log" - )
echo 'Verified LAW-0187 SU(3) control'
