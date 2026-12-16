set -euo pipefail
cd "$(dirname "$0")"
sha256sum --quiet -c plan.sha256
sha256sum --quiet -c alternative.sha256
for code in costs tide; do
    python "$code.py" | diff - "$code.log"
done
echo 'Checked resonant costs, orbit instability and exploratory arm tides'
