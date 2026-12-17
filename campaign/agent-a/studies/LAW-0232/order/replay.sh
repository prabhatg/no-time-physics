set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python order.py | diff -u order.log -
echo 'Verified chain counts, density rival, clock and ruler controls'
