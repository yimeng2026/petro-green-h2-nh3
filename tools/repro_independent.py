# -*- coding: utf-8 -*-
"""独立复算:确定性 Halton 低差异序列(异于原伪随机MC),同方程。"""
import json,os
def _halton(i,base):
    f=1.0;r=0.0
    while i>0:
        f/=base;r+=f*(i%base);i//=base
    return r
def _pts(n,dims,bases=(2,3,5,7,11,13)):
    return [[_halton(i,bases[d]) for d in range(dims)] for i in range(1,n+1)]
def _pct(xs,q):
    xs=sorted(xs);return xs[min(len(xs)-1,int(q*len(xs)))]
def load():
    p=os.path.join(os.path.dirname(__file__),"..","data","params.example.json")
    return json.load(open(p,encoding="utf-8"))
def _f(d,vals):
    return vals[1]*vals[0]/1000.0 + d['fixed_usd_per_t']
def main():
    d=load(); R=d["_ranges"]; N=20000
    xs=[_f(d,[d[k]["min"]+(d[k]["max"]-d[k]["min"])*pt[i] for i,k in enumerate(R)]) for pt in _pts(N,len(R))]
    out={"method":"halton","p10":round(_pct(xs,.10),3),"p50":round(_pct(xs,.50),3),"p90":round(_pct(xs,.90),3),"N":N}
    print(json.dumps(out,ensure_ascii=False,indent=2)); return out
if __name__=="__main__":
    main()
