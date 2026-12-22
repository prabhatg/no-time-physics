#!/usr/bin/env bash
# Optional direct grid reconstruction, Linux, gcc. No study data read.
set -euo pipefail
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
cd "$temp"
git init -q
git fetch -q --depth 1 https://github.com/davidgrobertson/SMDR.git 5c4dd92c918cadb7f91ad3795694f8398b5c287a
git checkout -q --detach FETCH_HEAD
git rev-parse HEAD
make >build.log 2>&1 || { tail -50 build.log; exit 1; }
echo 'BEGIN DIRECT'
for mt in 178 182 186; do
 for as in 0.1144 0.1180 0.1216; do
  for mb in 4.163 4.183 4.203; do
   sed -E -e "s/^SMDR_Mt_pole .*/SMDR_Mt_pole = $mt;/" \
    -e "s/^SMDR_alphaS_5_MZ .*/SMDR_alphaS_5_MZ = $as;/" \
    -e "s/^SMDR_mbmb .*/SMDR_mbmb = $mb;/" \
    -e 's/^SMDR_Mh_pole .*/SMDR_Mh_pole = 125.13;/' \
    -e 's/^SMDR_Delta_alpha_had_5_MZ_in .*/SMDR_Delta_alpha_had_5_MZ_in = 0.027660;/' \
    -e 's/^SMDR_GFermi .*/SMDR_GFermi = 0.000011663787;/' ReferenceModel.dat > input.dat
   ./calc_fit -i input.dat -o out.dat -Q 200 -e 1.0e-10 >fit.log 2>&1 || { tail -35 fit.log; exit 1; }
   echo "NODE $mt $as $mb"
   if [[ "$mt $as $mb" = '182 0.1180 4.183' ]]; then cat out.dat; else grep -E '^SMDR_(Q|gp|g|g3|yt|yb|lambda)_in' out.dat; fi
  done
 done
done
echo 'END DIRECT'
