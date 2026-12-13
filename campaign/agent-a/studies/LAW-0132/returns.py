"""Finite histories, prediction windows, long periods, resource and error accounts."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,Counter
from csv import writer
from observer import commit,count_from_ends
B='10101101';C='00101101';D='11101101'
def ring(L):
    h=list(map(int,B*L+C+B*L+D));s=[3]
    for x in h:s.append(s[-1]+5-8*x)
    assert s.pop()==3 and min(s)>=0 and max(s)<=15
    return h,s
def block(h,i,n):
    return tuple(h[j%len(h)] for j in range(i,i+n))
def main():
    word=list(map(int,"0101010101011011"))
    assert sum(word)==9 and all(0<=s+p*j-8*sum(word[:j])<=15 for j in range(17) for s,p in [(8,4),(0,5)])
    with open('histories.csv','w') as out:
        w=writer(out,lineterminator='\n')
        w.writerow(['L','phase','history','stock','next','future_count','point','upper_bit_point','area_sum','G_delay_sum'])
        for L in [8,16]:
            h,s=ring(L);groups=defaultdict(list)
            for i in range(len(h)):
                past=block(h,i-64,64);K=sum(block(h,i,64))
                f,l,u,y=commit(past)
                _,l2,u2,y2=commit(past,s[i]//8)
                assert l<=K<=u and l2<=K<=u2
                assert count_from_ends(5,s[i]//8,s[(i+64)%len(h)]//8)==K
                assert abs(K-y)<=1 and abs(K-y2)<=F(1,2)
                assert f==1
                groups[past].append((h[i],K,s[i],i))
                w.writerow([L,i,''.join(map(str,past)),s[i],h[i],K,y,y2,F(27,8)*(64+K),F(3,2)*(64+K)])
            target=tuple(map(int,B*8))
            opt=sum(max(Counter(v[0] for v in g).values()) for g in groups.values())
            print('cycle',len(h),'contexts',len(groups),'Bayes next accuracy',F(opt,len(h)),
                  'matched context',groups[target])
            assert {v[1] for v in groups[target]}=={39,41} if L==8 else {v[1] for v in groups[target]}=={39,40,41}
            if L==8:assert len(groups[target])==2 and sum(v[0] for v in groups[target])==1
            if L==16:assert {v[1] for v in groups[target] if v[2]==3}=={39,40}
    with open('reach.csv','w') as out:
        w=writer(out,lineterminator='\n');w.writerow(['p','N','s0','possible_counts','unique_p','endpoints'])
        # Boolean relation composition and exact ordinary dynamic recursion checked against each other.
        for p in range(1,8):
            T=[{s+p-8*h for h in [0,1] if 0<=s+p-8*h<=15} for s in range(16)]
            def step(A,B):return [set().union(*(B[j] for j in row)) for row in A]
            def power(n):
                A=[{s} for s in range(16)];B=T
                while n:
                    if n%2:A=step(A,B)
                    B=step(B,B);n//=2
                return A
            paths=[{(s,0)} for s in range(16)]
            for n in range(1,129):
                paths=[{(s+p-8*h,k+h) for s,k in row for h in [0,1] if 0<=s+p-8*h<=15} for row in paths]
                if n in [8,16,24,32,64,128]:
                    for s,row in enumerate(power(n)):
                        assert paths[s]=={(u,(s+p*n-u)//8) for u in row}
            for n in [8,16,24,32,64,128,10**6,10**12]:
                for s,row in enumerate(power(n)):
                    counts=sorted({(s+p*n-u)//8 for u in row})
                    for u in row:
                        k=(s+p*n-u)//8
                        assert s+n*p-8*k==u and abs(k-n*p//8)<=1
                        if n>=24:assert (16*k+n)//(2*n)==p
                        if n==64:
                            assert commit([1]*k+[0]*(n-k))[1:3]==(8*p-1,8*p+1)
                    ok=all([j for j in range(1,8) if abs(k-n*j//8)<=1]==[p] for k in counts)
                    w.writerow([p,n,s,' '.join(map(str,counts)),int(ok),' '.join(map(str,sorted(row)))])
    print('verified every allowed start through 10^12 selected lengths')
    with open('account.csv','w') as out:
        w=writer(out,lineterminator='\n');w.writerow(['K','total_area','mean_area','G_delay','packet_and_bypass','buffer_energy_delta','source_reaction','tap_energy','Q18_fixed_g1_d1','Q18_lower_any_gap','Q18_upper_any_gap','biased_area','phase_action'])
        for K in [39,40,41]:
            n=64;work=F(129*n+48*K,64);change=F(3,32)*(5*n-8*K)
            assert work+change==159
            A=F(27,8)*(n+K)
            w.writerow([K,A,A/n,F(3,2)*(n+K),work,change,F(3,8)*(2*K-n)-F(9,64)*n,(work-9)/8,n*F(1,3)+K,(n-K)*F(1,4)+K*F(35,36),n*F(1,3)+K,A+F(27,8)*(K-40),A/2])
    with open('loss.csv','w') as out:
        w=writer(out,lineterminator='\n');w.writerow(['case','event','probability','decimal'])
        for name,n in [('all_labels',128),('end_bits_with_perfect_stock_reader',64)]:
            a=F(95,100);b=F(99,100)**64;r=F(98,100);c=F(99,100)**(n-64)
            probs=[1-a,a*(1-b),a*b*(1-r),a*b*r*(1-c),a*b*r*c*(1-r),a*b*r*c*r]
            assert sum(probs)==1
            for ev,t in zip(['unavailable','no_write','revoked','unverified','report_lost','correct_interval'],probs):
                w.writerow([name,ev,t,float(t)])
            print(name,'verified',float(probs[-1]))
        # Same reliability for the two endpoint readings as for a label
        t=F(95,100)*F(99,100)**66*F(98,100)**2
        w.writerow(['endpoint_sensor_99pct','correct_interval',t,float(t)])
        print('imperfect endpoint check',float(t))
    # family with matched stationary mean and long homogeneous stretches
    with open('slow.csv','w') as out:
        w=writer(out,lineterminator='\n');w.writerow(['L','period','required_capacity','initial_64_highs','mean','rms_count_error64'])
        for L in [1,8,16,32,256,4096]:
            h=[0]*(3*L)+[1]*(5*L)
            series=h+h[:64] if len(h)>=64 else h*10
            ps=[0]
            for x in series:ps.append(ps[-1]+x)
            var=F(sum((ps[i+64]-ps[i]-40)**2 for i in range(len(h))),len(h))
            w.writerow([L,8*L,15*L,ps[64],F(sum(h),len(h)),float(var)**.5])
    assert 8*40==5*64
if __name__=='__main__':main()
