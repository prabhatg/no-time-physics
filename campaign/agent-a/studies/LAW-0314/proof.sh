set -eu
export LEAN_PATH="$MATHLIB_ROOT/.lake/build/lib/lean:$(echo "$MATHLIB_ROOT"/.lake/packages/*/.lake/build/lib/lean|tr ' ' ':')"
if [[ ! -e "$MATHLIB_ROOT/.lake/build/lib/lean/Mathlib/Data/Fintype/Perm.olean" ]]; then
  (cd "$MATHLIB_ROOT"; lean -j2 -o .lake/build/lib/lean/Mathlib/Data/Fintype/Perm.olean Mathlib/Data/Fintype/Perm.lean)
fi
lean -j2 "${1:-Anomaly}.lean"
