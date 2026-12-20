#!/usr/bin/env python3
"""Generador independiente (Claude) para auditar r05: sin dlog ni CRT; recorre K dentro de la clase del padre."""
import math, sys
from fractions import Fraction as F
def V(a,b,c):
    A=abs(a); B=abs(2*b+c); V1=(B+A)//(2*c); v=0
    while (1<<v) <= A*(A+B+2*c*v): v+=1
    return max(V1,v-1)
def orden2(m):
    x=2%m; k=1
    while x!=1: x=(x*2)%m; k+=1
    return k
def hijas(fam):
    a,b,c,r,M,K0=fam; out=[]
    for v in range(V(a,b,c)+1):
        d=(1<<(v+1))+1; m=c*d
        Mn=math.lcm(M,orden2(m)); sols=[]
        for t in range(Mn//M):
            K=r+M*t
            if (2*a*pow(2,K,m)+2*b+c-2*c*v)%m==0: sols.append(K%Mn)
        assert len(sols)<=1
        if not sols: continue
        rn=sols[0]
        K=max(K0, 0); K+= (rn-K)%Mn
        while 2*a*(1<<K) < 5*m+2*c*v-2*b-c: K+=Mn
        out.append((a<<(v+1),(2*b+c-2*c*v)<<v,m,rn,Mn,K))
    return out
nivel=[(1,0,1,0,1,1)]; dens={}; fams={0:nivel}
NMAX=int(sys.argv[1]) if len(sys.argv)>1 else 4
for n in range(1,NMAX+1):
    nivel=[h for f_ in nivel for h in hijas(f_)]
    fams[n]=nivel
    dens[n]=sum(F(1,x[4]) for x in nivel)
    print("nivel %d: %d familias, densidad %s ~ %s, max M %d, max K0 %d" % (n,len(nivel),dens[n],
          str(dens[n].numerator*10**6//dens[n].denominator), max(x[4] for x in nivel), max(x[5] for x in nivel)), flush=True)
import pickle; pickle.dump(fams, open('fams.pkl','wb'))
