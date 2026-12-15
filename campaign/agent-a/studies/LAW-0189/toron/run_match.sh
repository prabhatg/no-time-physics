set -euo pipefail
tmp=$1
sed 's/^int main(int argc/int unused_measurement_main(int argc/' ../read.cpp > "$tmp/reader_for_test.cpp"
g++ -std=c++17 -O3 -Wno-return-type -I .. -I "$tmp" match.cpp -o "$tmp/match"
"$tmp/match" > "$tmp/flat.dat"
python3 match.py "$tmp/flat.dat"
