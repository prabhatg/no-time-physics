#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
path=${1:-}
if [[ -z "$path" ]]; then
  path="$tmp/DataUploadBWPaper.zip"
  curl -fLsS --retry 3 'https://zenodo.org/records/8279583/files/DataUploadBWPaper.zip?download=1' -o "$path"
fi
echo "b839d265a70bfc73769a75df17f38015  $path" | md5sum -c -
for f in *.mat; do
 unzip -p "$path" "AnalyzedData/Figure?/$f" > "$tmp/$f"
 cmp "$tmp/$f" "$f"
 echo "upstream matched $f"
done
unzip -p "$path" 'RawData/dataRawParam_GS_Delta_1.mat' > "$tmp/raw.mat"
cp shots.py target.json "$tmp"
(cd "$tmp" && python shots.py raw.mat > rebuilt.log)
cmp global.txt "$tmp/global.txt"
cmp shots.log "$tmp/rebuilt.log"
echo "matched global shots"
