set -eu
d=$1
g++ -O3 -std=c++17 -ffp-contract=off -fno-math-errno -fcx-limited-range -shared -fPIC color.cpp -o "$d/step.so"
python -B monte.py "$d/step.so" 4 512 >"$d/large" &
p=$!
python -B monte.py "$d/step.so" 2 128 >"$d/two"
python -B monte.py "$d/step.so" 4 128 >"$d/four"
wait "$p"
cat "$d"/{two,four,large}
