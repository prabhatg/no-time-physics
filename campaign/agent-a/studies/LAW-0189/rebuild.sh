set -euo pipefail
cd "$(dirname "$0")"
root=$PWD
archive=$root/../LAW-0189-records.zip
if [[ ! -f $archive ]];then archive=$root/../../archives/LAW-0189-records.zip;fi
work=$(mktemp -d "$root/../rebuild.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
cp -r base generate.sh generate.cpp read.cpp read.sh "$work"
cd "$work"
bash generate.sh "$work/state" >fields
if [[ ${1:-} != --portable ]]; then
 diff -u "$root/streams.sha256" fields
 echo 'Verified 12 gauge streams and 12 motion traces'
fi
bash read.sh "$work/state" "$work/data" >products
if [[ ${1:-} == --portable ]];then
 unzip -q "$archive" -d "$work/ref"
 (cd "$work/ref";sha256sum --quiet -c "$root/measurements.sha256")
 python "$root/bridge/compare.py" records "$work/ref" "$work/data"
else
 diff -u "$root/measurements.sha256" products
 echo 'Verified projections, photons, rephasing and motion files'
fi
