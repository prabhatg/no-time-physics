#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
export PYTHONPATH="$here/inputs" PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
sha256sum --quiet -c MANIFEST.sha256
python --version
python -c 'import sympy,z3;print("SymPy",sympy.__version__,"Z3",z3.get_version_string())'
lean --version
g++ -dumpfullversion
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.cpp *.hpp *.inc *.py *.lean "$tmp"
cp -r charts "$tmp"
cd "$tmp"
match() {
  local name=$1
  shift
  "$@" >"$name.log"
  diff -u "$here/$name.log" "$name.log"
  echo "$name matched"
}
build() {
  g++ -std=c++17 -O3 -fsanitize=signed-integer-overflow -fno-sanitize-recover=all "$1.cpp" -o "$1"
}
mode=${1:-full}
[[ "$mode" = full || "$mode" = certificate ]]
(
  bash charts/run.sh "$mode"
  (cd charts && python puiseux.py >computed)
  diff -u charts/puiseux.log charts/computed
  echo "chart derivatives matched"
) &
chart=$!
(
  match solver python solver.py
  match discriminant python discriminant.py
  match physical python physical.py
  match Exclusion lean Exclusion.lean
  match Ramification lean Ramification.lean
  match Valuation lean Valuation.lean
  match euler python euler.py "$PYTHONPATH"
) &
formal=$!
match data python data148.py
if [[ $mode == full ]]; then
  python export.py >export.log
  python alt.py >last.log
  build tensors
  match tensors ./tensors &
  tensor=$!
  build alt
  match raw ./alt raw &
  first=$!
  match original ./alt original &
  second=$!
  build cusp
  match cusp ./cusp &
  singular=$!
  wait "$first"
  match transport-setup python transport.py
  match transport ./alt transport &
  third=$!
  wait "$tensor"
  match rival-setup python rival.py
  wait "$second"
  wait "$singular"
  wait "$third"
  match rival ./alt rival
else
  echo "Using archived trace data and chart tensors"
  cp "$here"/{tensors,original,raw,transport,rival,cusp}.log .
  match transport-setup python transport.py
  match rival-setup python rival.py
fi
wait "$formal"
wait "$chart"
match eliminate python eliminate.py
match checks python checks.py
echo "LAW-0148 $mode passed"
