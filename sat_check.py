#!/usr/bin/env python3
"""Regenerate CNFs for the 10 maximal impossible vectors and (if python-sat
is installed) check UNSAT with CaDiCaL and Glucose. Encoding: x_i = sign;
for each difference d and residue class, prefix sums Q_k with order variables
A(k,t)=[Q_k>=t], window selector forcing all Q_k into an interval of length
h(d); transitions Q_{k+1}=Q_k +/- 1 according to x. A finite word of length
N satisfying the bounds exists iff this CNF is satisfiable (Q_0=0 wlog).
UNSAT at length N => no infinite sequence (restriction)."""
import json, os, sys
st=json.load(open('seeds.json'))
imp={tuple(map(int,k.split(','))):v for k,v in st['imp'].items()}

def cnf(h,N):
    clauses=[];n=[0]
    def var(): n[0]+=1; return n[0]
    x=[var() for _ in range(N)]; clauses.append([x[0]])
    for d,C in enumerate(h,1):
        for r in range(d):
            seq=list(range(r,N,d)); L=len(seq); K=L+1
            T=list(range(-C,C+2))
            a=[[var() for _ in T] for __ in range(K)]
            A=lambda k,t:a[k][t+C]
            for k in range(K):
                clauses.append([A(k,-C)]); clauses.append([-A(k,C+1)])
                for t in T[1:]: clauses.append([-A(k,t),A(k,t-1)])
            for t in T: clauses.append([A(0,t)] if t<=0 else [-A(0,t)])
            w=[var() for _ in range(C+1)]; clauses.append(w[:])
            for i in range(C+1):
                for j in range(i+1,C+1): clauses.append([-w[i],-w[j]])
            for si,lo in enumerate(range(-C,1)):
                for k in range(K):
                    clauses.append([-w[si],A(k,lo)]); clauses.append([-w[si],-A(k,lo+C+1)])
            for k in range(L):
                xi=x[seq[k]]
                for t in T:
                    if t-1>=-C:
                        clauses.append([-xi,-A(k+1,t),A(k,t-1)])
                        clauses.append([-xi,A(k+1,t),-A(k,t-1)])
                    if t+1<=C+1:
                        clauses.append([xi,-A(k+1,t),A(k,t+1)])
                        clauses.append([xi,A(k+1,t),-A(k,t+1)])
                    else:
                        clauses.append([xi,-A(k+1,t)])
    return n[0],clauses

os.makedirs('cnf',exist_ok=True)
results={}
for h,N in sorted(imp.items()):
    nv,cl=cnf(h,N)
    name='cnf/imp_'+'_'.join(map(str,h))+f'_N{N}.cnf'
    with open(name,'w') as f:
        f.write(f'p cnf {nv} {len(cl)}\n')
        for c in cl: f.write(' '.join(map(str,c))+' 0\n')
    results[str(h)]={'N':N,'vars':nv,'clauses':len(cl),'file':name}
    print(h,'N',N,'vars',nv,'clauses',len(cl),name)
try:
    from pysat.solvers import Cadical195, Glucose4
except ImportError:
    print('python-sat not installed: CNFs written, UNSAT not rechecked here')
    sys.exit(0)
ok=True
for h,N in sorted(imp.items()):
    nv,cl=cnf(h,N)
    for Solver in (Cadical195,Glucose4):
        sat=Solver(bootstrap_with=cl).solve()
        print(h,'N',N,Solver.__name__,'SAT' if sat else 'UNSAT')
        ok &= not sat
print('ALL UNSAT' if ok else 'FAILURE')
sys.exit(0 if ok else 1)
