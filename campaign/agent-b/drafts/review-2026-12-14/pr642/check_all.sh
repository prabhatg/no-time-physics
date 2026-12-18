# check.py sections 1-2 (first part of check.out), check_part2.py (threshold crossings), band.py band r / band.py rho
python check.py; python check_part2.py; for r in 2 4 8 16; do python band.py band $r; done; python band.py rho
