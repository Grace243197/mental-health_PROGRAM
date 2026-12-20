import json,statistics,re
from collect3 import base,scenes
rows=[json.loads(l) for l in (base/'data/v3.jsonl').read_text(encoding='utf8').splitlines()]
good=[r for r in rows if r['finish'] in ('stop','end_turn')]
assert len(set((r['trial'],r['model']) for r in rows))==len(rows)
assert 'sk-' not in str(rows)
def write(n,t):(base/n).write_text(t,encoding='utf8')
assert len(good)==len(rows)==108
assert all(sum(x['model']==m and x['condition']==q for x in rows)==3 for q in range(12) for m in ['deepseek-flash','gpt-5.6-sol','claude-haiku-4-5'])
html=(base/'scripts/v4.template').read_text(encoding='utf8')
write('index.html',html.replace('__ROWS__',json.dumps(rows).replace('<',chr(92)+'u003c')).replace('__SCENES__',json.dumps(scenes())))
