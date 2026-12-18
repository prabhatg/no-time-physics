from run import *
rng=np.random.default_rng(3116602)
for M in [1536,2048]:
    for i in range(4):trial(sprinkle(rng,rng.poisson(M)),M,i)
