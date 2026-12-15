# Winding refresh after first pass

Initial N=4,16 T=256 signs agree with suppression but temporal winding means differ between starts. Retain those scores. Add an exact conditional resampling of all slice offsets every 32 sweeps and repeat from independent seeds. Include N=32 at T=512 to check the lowest accessible k. Use t=2 versus 4 as the common short-window summary and check later windows. No assumption of a plateau.
