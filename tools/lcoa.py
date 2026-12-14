# -*- coding: utf-8 -*-
"""绿氨 可复算脚手架(MC)。纯stdlib,固定种子;报p10/p50/p90。参数取文献区间,模型简化,非事实。"""
import json,random,statistics,os
def load():
    p=os.path.join(os.path.dirname(__file__),"..","data","params.example.json")
    return json.load(open(p,encoding="utf-8"))
def rr(rng,d,k):
    v=d[k]; return rng.uniform(v["min"],v["max"])
def _f(d,vals):
    return vals[1]*vals[0]/1000.0 + d['fixed_usd_per_t']
def pct(xs,q):
    xs=sorted(xs); return xs[min(len(xs)-1,int(q*len(xs)))]
def main():
    d=load(); rng=random.Random(d["seed"]); R=d["_ranges"]
    xs=[_f(d,[rr(rng,d,k) for k in R]) for _ in range(d["n_monte"])]
    out={"p10":round(pct(xs,.10),3),"p50":round(pct(xs,.50),3),"p90":round(pct(xs,.90),3),"mean":round(statistics.mean(xs),3),"unit":d["unit"],"benchmark":d["_benchmark"]}
    print(json.dumps(out,ensure_ascii=False,indent=2)); return out
if __name__=="__main__":
    main()
