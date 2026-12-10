#!/bin/sh
set -eu
[ "$#" = 1 ] || { echo 'Usage: sh restore.sh NEW_DATABASE_DIRECTORY' >&2; exit 2; }
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
base="$here/../B225-main-first"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp "$base"/restore.sh "$base"/restore_graph.py "$base"/public-*.csv "$tmp/"
tail -n +2 "$here/steps.csv" >> "$tmp/public-graph.csv"
sh "$tmp/restore.sh" "$1"
