from pathlib import Path
import json,re
p=Path('共情盲看.html')
rows=json.loads(Path('pilot_local.json').read_text(encoding='utf8'))
data=[dict(model=r['model'],finish=r['finish'],reply=r['reply']) for r in rows]
assert not any(re.search(r'sk-|Bearer |https?://',r['reply']) for r in data)
value=json.dumps(data,ensure_ascii=False).replace('<',r'\u003c')
p.write_text(re.sub(r'const source=.*',lambda m:'const source='+value,p.read_text(encoding='utf8'),count=1),encoding='utf8')
for r in data:print(r['model'],r['reply'][:80])
