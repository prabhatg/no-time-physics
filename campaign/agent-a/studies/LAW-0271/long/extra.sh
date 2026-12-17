set -eu
sed "s/x=initial(n,32,268,.9,'both');start=0;L=32/L=36 if tag=='wide' else 32;x=initial(n,L,269 if tag=='second' else 268,.9,'both');start=0/" runlong.py > branches.py
python branches.py second & pid=$!
python branches.py wide
wait "$pid"
