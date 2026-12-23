import tempfile,threading,subprocess
from pathlib import Path
import coach
root=coach.root
extra=""";(async()=>{
try{
cfg.click();$('enable').click();$('service').selectedIndex=1;$('service').onchange()
$('apply').click();if(!settings.open)throw Error('missing key')
$('secret').value='mock';$('service').selectedIndex=0;$('service').onchange()
if($('secret').value)throw Error('switch')
$('local').checked=true;sync();$('apply').click()
click5('回首页');click5('课堂速玩');click5('选这条');click5('跳过理由');click5('部分合适');click5(skills[3][3]);click5('换我')
let t=app.querySelector('textarea')
t.value='我在听';click5('预览在线');t.value='我们一起想办法';t.dispatchEvent(new Event('input'))
if(app.innerText.includes('确认发送一次'))throw Error('stale')
for(let i=0;i<2;i++){
click5('预览在线');click5('确认发送一次')
while(request)await new Promise(r=>setTimeout(r,20))
if(!i&&(!app.innerText.includes('草稿还在')||t.value!=='我们一起想办法'))throw Error('fallback')
}
if(!app.innerText.includes('模拟结果'))throw Error('reply')
click5('本幕回顾');if(!app.innerText.includes('模拟结果'))throw Error('history')
cfg.click();$('enable').click();$('apply').click();if(active)throw Error('off')
document.title='PASS-COACH'
}catch(e){document.title=String(e)}})()"""
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as d:
 coach.root=Path(d)
 coach.default='fake'
 hits=[]
 def simulate(x):
  hits.append(x)
  if len(hits)==1:raise RuntimeError()
  return '模拟结果'
 coach.generate=simulate
 s=coach.server()
 threading.Thread(target=s.serve_forever,daemon=True).start()
 for online in [False,True]:
  p=coach.root/'index.html'
  p.write_text((root/'index.html').read_text(encoding='utf8').replace('</script>',(root/'scripts/check5.js').read_text(encoding='utf8')+(extra if online else '')+'</script>'),encoding='utf8')
  a=subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--disable-gpu','--window-size='+('1280,900' if online else '390,844'),'--virtual-time-budget=5000','--user-data-dir='+d+'/profile','--dump-dom','http://'+s.addr+'/' if online else p.as_uri()],capture_output=True,timeout=18)
  title=a.stdout.decode('utf8').split('<title>')[1].split('</title>')[0]
  print(title,len(hits))
  assert title==('PASS-COACH' if online else 'PASS-V5')
 assert len(hits)==2
 s.shutdown()
