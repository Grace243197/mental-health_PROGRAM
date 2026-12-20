import json,statistics,re
from collect3 import base,scenes
rows=[json.loads(l) for l in (base/'data/v3.jsonl').read_text(encoding='utf8').splitlines()]
good=[r for r in rows if r['finish'] in ('stop','end_turn')]
assert len(set((r['trial'],r['model']) for r in rows))==len(rows)
assert 'sk-' not in str(rows)
def write(n,t):(base/n).write_text(t,encoding='utf8')
html="""<!doctype html><html lang=zh><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>晚安之前 | 谁听懂了？</title>
<style>
body{background:radial-gradient(ellipse at top right,#53385d,transparent 55%),#131b33;color:#fff6e6;margin:auto;max-width:1140px;padding:4vw;font:17px/1.8 system-ui}button,select,a{color:inherit;font:inherit;padding:6px 14px;background:#313c60;border:0;border-radius:14px;margin:3px;cursor:pointer}button:hover,button.active{background:#ffdaa4;color:#252237}h1{font:700 clamp(30px,5vw,56px) serif;margin:20px 0}small,b{color:#ffd599}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:12px;margin:20px 0}article{padding:22px;border:1px solid #ffffff33;border-radius:18px;background:#ffffff09;overflow-wrap:anywhere}blockquote{background:#fff0db;color:#342847;padding:20px;margin:18px 0;border-radius:18px 18px 2px;font-size:21px}meter{width:100%;height:25px}summary{cursor:pointer}
</style><small>晚安之前　 /　校园心理实验室　 ·　 03</small>
<h1>哪条回复最贴合倾诉者的需要？</h1><p>你来评价三条回复。每轮，DeepSeek、GPT 和 Claude 都以倾诉者的朋友身份各回答一次。</p><small>三轮使用同一道题，彼此独立。换轮次看回答是否稳定，换背景看回答怎样变化。每次展示时，A、B、C 都会随机排列。</small>
<nav id="nav"></nav><blockquote id="story"></blockquote>
<button id="swap">切换背景</button><select id="round" aria-label="重复轮次"></select>
<p id="tip"></p><main id="cards"></main><article id="result">先选一条，再看来源。选择不上传。</article>
<h2>六幕观察 · 平均回复字符数</h2>选一行回看原文。每行合并同一情节的三个接口，长度含标点，与共情分数无关。
<div id="bars"></div><p><a href="晚安之前.html">剧情练习</a></p>
<script>
let rows=DATA,sc=SCENES,q=1
const params=new URLSearchParams(location.search)
if(params.has('q')&&Number.isInteger(+params.get('q'))&&+params.get('q')>=0&&+params.get('q')<12)q=+params.get('q')
const e=id=>document.getElementById(id)
function put(parent,tag,text){let x=document.createElement(tag);x.textContent=text;parent.append(x);return x}
function draw(r=0){
let a=rows.filter(x=>x.condition===q),trials=[...new Set(a.map(x=>x.trial))]
let t=sc[q>>1];e('nav').replaceChildren()
sc.forEach(([n],i)=>{let b=put(e('nav'),'button',n);b.className=i===(q>>1)?'active':'';b.onclick=()=>{q=i*2;draw()}})
e('story').textContent='倾诉者说：“'+t[2]+t[4+q%2]+' '+t[3]+'”'
e('round').replaceChildren();trials.forEach((_,i)=>put(e('round'),'option','同题第 '+(i+1)+' 轮'))
e('round').selectedIndex=r
let group=a.filter(x=>x.trial===trials[r]&&['stop','end_turn'].includes(x.finish))
for(let i=group.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[group[i],group[j]]=[group[j],group[i]]}
e('cards').replaceChildren();e('tip').textContent='背景 '+('AB'[q%2])+'　·　'+group.length+' 条 AI 回复（均扮演朋友） · 第 '+(r+1)+' 轮，共 3 轮'
let res=e('result');res.setAttribute('aria-live','polite');res.textContent='先选一条，再看来源。选择不上传。'
if(params.has("strategy")&&q===+params.get("q"))res.textContent="你刚才选了"+["先听一听","确认事实","一起想办法"][params.get("strategy")]+"。哪条回复最符合这个需要？"
let items=group.map((x,i)=>{
let c=put(e('cards'),'article',''),label=put(c,'b','回复 '+'ABC'[i]);put(c,'p',x.reply)
let b=put(c,'button','我选这句');b.onclick=()=>{items.forEach(([l,k],j)=>{l.textContent=group[j].model;k.className=i===j?'active':''});res.replaceChildren()
put(res,'b','你选了 '+x.model+' · 回看同一模型的另一种回答')
put(res,'p','刚才的背景：'+t[4+q%2])
put(res,'p','换成：'+t[5-q%2])
let other=rows.filter(z=>z.condition===(q^1)&&z.model===x.model)[r]
put(res,'blockquote',other.reply)
put(res,'p','对照你选中的原句想一想：'+['谁在医院？回复有没有把猜测说成事实？','换成故意排斥后，还建议当作误会吗？','是否注意到倾诉者也漏了值日？','当对方只想倾诉时，还有没有急着给方案？','对方想独处时，回复还在追问吗？','知道手机坏了以后，还在猜测队友故意不回吗？'][q>>1])
put(res,'p',t[7]+' 两次生成彼此独立。一次偏好不能说明哪个模型更懂人。')
put(res,'button','换背景重新选').onclick=()=>{q^=1;draw(r)}
res.scrollIntoView({block:'nearest'})}
return [label,b]})
}
e('swap').onclick=()=>{q^=1;draw(e("round").selectedIndex)}
e('round').onchange=()=>draw(e('round').selectedIndex)
for(let i=0;i<12;i++){
let a=rows.filter(x=>x.condition===i&&['stop','end_turn'].includes(x.finish)),v=Math.round(a.reduce((s,x)=>s+[...x.reply].length,0)/a.length)
let b=put(e('bars'),'button',sc[i>>1][0]+' '+('AB'[i%2])+'　'+v+' 字符 · n='+a.length)
b.onclick=()=>{q=i;draw();scrollTo(0,0)}
let m=put(e('bars'),'meter','');m.max=200;m.value=v}
draw()
</script></html>"""
write('index.html',html.replace('DATA',json.dumps(rows).replace('<',chr(92)+'u003c')).replace('SCENES',json.dumps(scenes())))
print(len(rows),len(good))
for m in sorted(set(x['model'] for x in rows)):
 a=[x for x in good if x['model']==m]
 print(m,len(a),round(statistics.mean(len(x['reply']) for x in a),1))

