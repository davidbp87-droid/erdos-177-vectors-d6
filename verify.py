#!/usr/bin/env python3
"""Stdlib verifier: periodic witnesses + classification count + negative controls."""
import itertools, json, sys
st = json.load(open('seeds.json'))
att = {tuple(map(int,k.split(','))): v for k,v in st['att'].items()}
imp = {tuple(map(int,k.split(','))): v for k,v in st['imp'].items()}

def max_discrepancies(word, D=6):
    x = [1 if c=='+' else -1 for c in word]; P=len(x); out=[]
    for d in range(1,D+1):
        m=0
        for a in range(P):
            s=0
            # 3 periods: cycle sum must be 0 for boundedness; check it too
            for L in range(1,3*P+1):
                s += x[(a+(L-1)*d)%P]; m=max(m,abs(s))
        out.append(m)
    return out

ok=True
for h,word in sorted(att.items()):
    mx=max_discrepancies(word)
    good=all(mx[i]<=h[i] for i in range(6))
    print('attainable',h,'period',len(word),word,'max',mx,'OK' if good else 'FAIL')
    ok &= good
# negative controls: flipping one sign / tightening a bound must be detected somewhere
word=list(att[(4,2,2,2,2,2)]); word[0]='-'
mx=max_discrepancies(''.join(word))
print('negative control flip:',mx,'detected' if any(mx[i]>(4,2,2,2,2,2)[i] for i in range(6)) else 'NOT detected')
ok &= any(mx[i]>(4,2,2,2,2,2)[i] for i in range(6))
mx=max_discrepancies(att[(2,2,4,2,4,2)])
print('negative control tighten h3 4->3:',mx,'detected' if mx[2]>3 else 'NOT detected')
ok &= mx[2]>3

def le(a,b): return all(x<=y for x,y in zip(a,b))
V=list(itertools.product([2,3,4],repeat=6))
natt=sum(1 for v in V if any(le(a,v) for a in att))
nimp=sum(1 for v in V if any(le(v,b) for b in imp))
both=sum(1 for v in V if any(le(a,v) for a in att) and any(le(v,b) for b in imp))
neither=sum(1 for v in V if not any(le(a,v) for a in att) and not any(le(v,b) for b in imp))
print(f'classification: attainable={natt} impossible={nimp} both={both} neither={neither} total={len(V)}')
ok &= (natt,nimp,both,neither)==(303,426,0,0)
print('ALL CHECKS PASS' if ok else 'FAILURES')
sys.exit(0 if ok else 1)
