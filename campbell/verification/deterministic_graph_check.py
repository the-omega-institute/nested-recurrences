#!/usr/bin/env python3
"""Independent integer / Q(sqrt(5)) controls for Campbell deterministic graph.

No dependency on the repository's replay. The general proof is separate.
Canonical window values are bit masks 0,1,2,4,5 (low-to-high within triples).
Enumerate pairs with at most 3 windows, including zero negative controls;
pool prefixes across all total lengths <=6, also check fixed length separately.
"""
from collections import defaultdict
import json

F = [0, 1, 1]
for j in range(3, 25):
    F.append(F[j-1] + F[j-2])
N = F[21] - 1
DIGIT = {0:(0,0), 1:(1,0), 2:(0,1), 4:(1,1), 5:(2,1)}

def word(n):
    e = [0]*25
    r = n
    for k in range(24, 1, -1):
        if F[k] <= r:
            e[k] = 1
            r -= F[k]
    assert r == 0 and all(not (e[k] and e[k+1]) for k in range(2,24))
    h = max(( (k-2+2)//3 for k in range(3,25) if e[k]), default=0)
    return tuple(e[3*j] + 2*e[3*j+1] + 4*e[3*j+2] for j in range(h,0,-1)), e[2]

def pad(w,h):
    return (0,)*(h-len(w))+w

def hor(w):
    x=y=0
    for d in w:
        a,b = DIGIT[d]
        x,y=x+2*y+a,2*x+3*y+b
    return x,y

def plus(w):
    x,y=w
    return 10*x+15*y,4*x+7*y  # 10 times q_plus

def sign(a,b):
    if a==0: return (b>0)-(b<0)
    if b==0 or (a>0)==(b>0): return (a>0)-(a<0)
    t=a*a-5*b*b
    assert t!=0
    return (1 if a>0 else -1) if t>0 else (1 if b>0 else -1)

def rules(n,s):
    if n%2==0 and 2*s<=n<=4*s: yield 0,n-s
    if n%2==0 and 4*s<=n<6*s: yield 1,3*s
    if n%2==1 and 3*s<=n<=5*s: yield 2,2*s
    if n%2==1 and 5*s<=n<9*s: yield 3,n-3*s

scale=[]
s=1
while s<=N:
    scale.append(s)
    s*=3

rec=[0,1]
transitions=0
for n in range(2,N+1):
    x,d,t=n-1,rec[n-1],0
    seen={}
    while t<d:
        if x in seen:
            period=t-seen[x]
            skip=(d-t)//period
            if skip:
                t+=skip*period
                continue
        seen[x]=t
        t+=1
        x=n-rec[x]
        transitions+=1
    rec.append(x)

P=defaultdict(dict)
PF=defaultdict(dict)
instances=padding=bandchecks=0
for n in range(1,N+1):
    w,e=word(n)
    x,y=hor(w)
    assert 2*x+3*y+e==n
    if n==1: continue
    hit=0
    for s in scale:
        for j,b in rules(n,s):
            hit+=1
            instances+=1
            assert b==rec[n]
            wb,_=word(b)
            ws,_=word(s)
            h=len(w)
            assert len(ws)<=h<=len(ws)+2
            padding+=1
            for t in range(h+1):
                pn,pb,ps=w[:t],pad(wb,h)[:t],pad(ws,h)[:t]
                key=j,pn,pb
                P[key].setdefault(ps,(n,b,s,h))
                PF[(h,key)].setdefault(ps,(n,b,s,h))
                A=[1,0,0,1][j]
                B=-1
                C=[-1,3,2,-3][j]
                D=abs(A)+abs(B)+abs(C)
                nx,ny=hor(pn)
                bx,by=hor(pb)
                sx,sy=hor(ps)
                a,c=plus((A*nx+B*bx+C*sx,A*ny+B*by+C*sy))
                bound=10*(6*D+1)
                assert sign(bound-a,-c)>0 and sign(bound+a,c)>0
                bandchecks+=1
    assert hit
small=F[12]-1
exhaustive=0
for n in range(small+1):
    for b in range(small+1):
        actual=n>0 and b==rec[n]
        accepted=(n==1 and b==1) or any(v==b for s in scale for j,v in rules(n,s))
        assert accepted==actual
        exhaustive+=1

from functools import cmp_to_key
gapchecks=0
for h in range(7):
    p=[]
    for n in range(F[3*h+3]):
        w,e=word(n)
        if e==0: p.append(plus(hor(pad(w,h))))
    p.sort(key=cmp_to_key(lambda a,b: sign(a[0]-b[0],a[1]-b[1])))
    for u,v in zip(p,p[1:]):
        a,b=v[0]-u[0],v[1]-u[1]
        assert a*a-5*b*b!=0 and sign(80*a-3,80*b)>0
        gapchecks+=1
assert max(map(len,P.values()))==3
assert max(map(len,PF.values()))==1
assert P[(0,(4,),(2,))]=={(2,):(6,3,3,1),(1,):(22,13,9,2),(0,):(90,63,27,3)}
print(json.dumps(dict(N=N,transitions=transitions,branchInstances=instances,padding=padding,
           bandchecks=bandchecks,prefixes=len(P),maxLiveScalePrefixes=3,
           fixedLengthMaxLiveScalePrefixes=1,exhaustive=exhaustive,gapChecks=gapchecks),
           indent=2, sort_keys=True))
