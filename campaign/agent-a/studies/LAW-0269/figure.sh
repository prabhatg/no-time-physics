set -eu
cd "$(dirname "$0")"
d=$(mktemp -d)
trap 'rm -rf "$d"' EXIT
mkdir "$d/heavy"
cp opacity.log resolved.log draw.py "$d/"
cp heavy/rate.log "$d/heavy/"
(cd "$d"; python draw.py)
cmp rates.svg "$d/rates.svg"
echo 'Rate figure regenerated'
