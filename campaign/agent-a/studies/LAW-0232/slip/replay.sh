set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c freeze.sha256
python slip.py|diff -u slip.log -
echo 'Verified scalar shapes, slip and growth counterexample'
