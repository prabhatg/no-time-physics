set -euo pipefail
tmp=$1
mkdir -p "$tmp"
g++ -O3 -ffp-contract=off -std=c++17 -fPIC -shared exact.cpp -o "$tmp/color.so"
sed -e '/^hot=/a tilt=float(sys.argv[4])' -e 's@E=-np.kron@E=-(1 if i==3 else tilt)*np.kron@' -e 's/m=4.1$/m=1.1+3*tilt/' fields.py >"$tmp/tilt.py"
for a in 0.9 1.1;do
    python3 -B "$tmp/tilt.py" "$tmp" 0 8 "$a" > "$tmp/$a.cold" &
    p=$!
    python3 -B "$tmp/tilt.py" "$tmp" 1 8 "$a" > "$tmp/$a.hot"
    wait "$p"
    cat "$tmp/$a.cold" "$tmp/$a.hot" > "$tmp/$a.dat"
done
