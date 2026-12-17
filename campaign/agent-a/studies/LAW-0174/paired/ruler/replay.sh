#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
sha256sum -c protocol.sha256 extension.sha256 common.sha256
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp prior.dat audit.py "$tmp/"
(cd "$tmp" && python audit.py >score.log)
diff -u score.log "$tmp/score.log"
diff -u raw.dat "$tmp/raw.dat"
grep -v "^paired" score.log|diff -u independent.log -
grep -v network independent.log|diff -u initial.log -
echo 'VERIFIED same 64 records, seven kernel fractions, counts, anchor losses and common-region geometry'
