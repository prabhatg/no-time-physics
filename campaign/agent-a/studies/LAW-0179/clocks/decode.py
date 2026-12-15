import sys,json,math
for a,b,c,d in json.load(sys.stdin):
    print(math.atan2((c-d)/(c+d),(a-b)/(a+b)))
