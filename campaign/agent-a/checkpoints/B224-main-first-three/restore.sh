#!/bin/sh
set -eu
if [ "$#" -ne 1 ] || [ -e "$1" ]; then
  echo 'Usage: sh restore.sh <new-workspace-directory>' >&2
  exit 2
fi
case "$1" in /*) dest=$1 ;; *) dest=$PWD/$1 ;; esac
source_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
bd version
mkdir "$dest"
cd "$dest"
git init -q
git config beads.role maintainer
bd --no-daemon init --prefix pub --backend sqlite --skip-hooks --skip-merge-driver --quiet
python3 "$source_dir/restore_graph.py" "$source_dir/public-graph.csv"
