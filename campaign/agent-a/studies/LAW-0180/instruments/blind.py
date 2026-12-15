import sys,json,math
for a,b in json.load(sys.stdin):
    if sys.argv[1]=='phase':
        print((math.atan2(b,a)%(2*math.pi))/2)
    else:
        print(16*b/(a+b))
