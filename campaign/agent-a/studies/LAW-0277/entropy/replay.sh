set -euo pipefail
cd "$(dirname "$0")"
for n in predict score full certify;do python "$n.py"|diff -u "$n.log" -;done
echo 'Entropy distribution, interval probabilities and distance tests passed'
