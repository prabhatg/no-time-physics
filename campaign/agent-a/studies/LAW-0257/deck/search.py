from itertools import product
def rot(s,k):return s[k:]+s[:k]
def candidate():
 for n in range(4,16):
  seen={}
  for p in product('01',repeat=n):
   s=''.join(p)+''.join('1' if w=='0' else '0' for w in p)
   if any(rot(t,k)<s for k in range(2*n) for t in (s,s[::-1])):continue
   def deck(s):
    return tuple(sum(x==y=='1' for x,y in zip(s,rot(s,k))) for k in range(n+1))
   key=deck(s)
   if key in seen:
    for r in seen[key]:
     if (s+s[:3]).count('1111')!=(r+r[:3]).count('1111') or sum(rot(s,k).startswith('1111') for k in range(2*n))!=sum(rot(r,k).startswith('1111') for k in range(2*n)):
      return s,r,key
   seen.setdefault(key,[]).append(s)
if __name__=='__main__':print(*candidate())
