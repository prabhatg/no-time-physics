set -euo pipefail
cd "$(dirname "$0")"
root=$PWD
work=$(mktemp -d "$root/../rebuild.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
cp -r base generate.sh generate.cpp read.cpp read.sh "$work"
cd "$work"
bash generate.sh "$work/state" >fields
diff -u "$root/streams.sha256" fields
echo 'Verified 12 gauge streams and 12 motion traces'
bash read.sh "$work/state" "$work/data" >products
diff -u "$root/measurements.sha256" products
echo 'Verified projections, photons, rephasing and motion files'
