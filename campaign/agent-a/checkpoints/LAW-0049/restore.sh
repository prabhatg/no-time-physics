#!/bin/sh
set -eu
test "$#" = 1 && test ! -e "$1" || { echo 'Pass a new directory';exit 2; }
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
(cd "$src"; sha256sum -c snapshot.sha256)
bd version | grep '0.49.6'
mkdir "$1"
cd "$1"
git init -q
git config beads.role maintainer
bd --no-daemon init --prefix pub --backend sqlite --skip-hooks --skip-merge-driver --quiet
bd --no-daemon import --strict --no-git-history -i "$src/public.jsonl"
bd --no-daemon export -o restored.jsonl
python3 "$src/graph.py" "$src/public.jsonl" restored.jsonl
bd --no-daemon dep cycles
bd --no-daemon ready
