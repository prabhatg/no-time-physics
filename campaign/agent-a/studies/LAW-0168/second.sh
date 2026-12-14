# Add an output only for this check, preserving the frozen generator and comparison.
sed 's/np.savez_compressed/np.savez/;s/counts=counts)/counts=counts,history=y.T)/' membrane.py > checkfilm.py
mkdir -p "$LAW_RAW"
python checkfilm.py | diff -u membrane.log -
python validate.py
