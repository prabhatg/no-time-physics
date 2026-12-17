"""Only X+,Y+, common shot count, and gap supplied."""
import math,sys,json
for x,y,n,g in json.load(sys.stdin):
    print((math.atan2(2*y-n,2*x-n)%(2*math.pi))/g)
