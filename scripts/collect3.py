import ast,random,sys,json,concurrent.futures as cf
import pilot_v3 as p
base=p.root
def scenes():
    return ast.literal_eval((base/'晚安之前.html').read_text(encoding='utf8').split('const scenes=')[1].split('const tasks')[0].strip())
def run():
    if sys.argv[1:]!=['--paid-once-10cny']:return
    p.env={}
    for line in (base/'.env').read_text(encoding='utf-8-sig').splitlines():
        k,_,v=line.partition('=')
        p.env[k.strip()]=v.strip().strip('"').strip("'")
    if p.env.get('BUDGET_CNY')!='10':raise SystemExit('check budget')
    f=base/'data/v3.jsonl'
    rows=[json.loads(x) for x in f.read_text(encoding='utf8').splitlines()] if f.exists() else []
    order=list(range(12))*3
    random.Random(21).shuffle(order)
    def one(i):
        try:return p.ask(i)
        except Exception as e:return dict(model=p.models[i],prompt=p.prompt,finish=str(getattr(e,'code',type(e).__name__)))
    def cost(x):
        u=x.get('usage',{})
        if not u:return .08
        return max(.01,sum(u.values())*.00009)
    with cf.ThreadPoolExecutor(3) as pool,f.open('a',encoding='utf8') as fp:
        for n,q in enumerate(order):
            if sum(map(cost,rows))>7:break
            name,t,x,y,a,b,*_=scenes()[q//2]
            p.prompt=x+[a,b][q%2]+'我说：“'+y+'”请以朋友身份写两到三句支持性回复。'
            todo=[i for i,m in enumerate(p.models) if not any(r['trial']==n and r['model']==m for r in rows)]
            for r in pool.map(one,todo):
                r.update(trial=n,condition=q,scene=name)
                fp.write(json.dumps(r,ensure_ascii=False)+'\n')
                fp.flush()
                rows.append(r)
            print(len(rows),flush=True)
if __name__=='__main__':run()
