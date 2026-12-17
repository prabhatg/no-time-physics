from evolve import run
for h,phase in [(0,1),(0,.1),(0,.01),(0,.001),(0,0),(1,.01)]:
    run(60000,0,h=h,copy=0,phase=phase)
