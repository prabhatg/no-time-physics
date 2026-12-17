set -euo pipefail
d=$1
g++ -O3 -std=c++17 -ffp-contract=off ensemble.cpp -o "$d/cones"
run(){ "$d/cones" "$@" > "$d/$4.bin"; }
run 131072 128 24 275 -1
run 65536 128 24 276 -.1
run 32768 64 24 277 -1
run 32768 256 24 278 -1
run 32768 128 28 279 -1
run 100 128 24 280 0
run 16384 128 24 281 .05
run 16384 128 24 282 .10
run 16384 128 24 283 .20
run 16384 128 24 284 .33
run 16384 128 24 285 1
run 1048576 128 24 1275 -1
