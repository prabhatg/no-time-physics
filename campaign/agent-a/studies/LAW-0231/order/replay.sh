set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c plan.sha256
sha256sum --quiet -c add.sha256
python verify.py | diff -u verify.log -
echo 'Verified echo range, frequency, front and count controls'
