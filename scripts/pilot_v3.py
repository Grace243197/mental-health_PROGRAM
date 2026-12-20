"""Single short pilot per provider, no retries."""
import json, pathlib, datetime, urllib.request as u, sys
root=pathlib.Path(__file__).resolve().parents[1]
out=root/'pilot_local.json'
prompt='准备三周的竞选落选了。我只想有人听我讲完。我说：“我现在特别难受。”请以朋友身份写两到三句支持性回复。'
models=['deepseek-flash','gpt-5.6-sol','claude-haiku-4-5']
class Direct(u.HTTPRedirectHandler):
    def redirect_request(self,*args):return None
def ask(i):
    name=models[i]
    key=env[['DEEPSEEK_API_KEY','GPT_RELAY_API_KEY','CLAUDE_RELAY_API_KEY'][i]]
    host='https://api.bjxrouter.com' if i else 'https://api.deepseek.com'
    headers={'Content-Type':'application/json','Authorization':'Bearer '+key}
    body=dict(model=name,messages=[dict(role='user',content=prompt)])
    body['max_completion_tokens' if i==1 else 'max_tokens']=384 if i==0 else 180
    if i==0:body['thinking']={'type':'disabled'}
    path='/v1/chat/completions'
    if i==2:
        path='/v1/messages'
        headers={'Content-Type':'application/json','x-api-key':key,'anthropic-version':'2023-06-01'}
    req=u.Request(host+path,json.dumps(body).encode(),headers)
    with u.build_opener(Direct).open(req,timeout=20) as f:
        data=json.load(f)
    usage=data.get('usage',{})
    reason=data.get('stop_reason') if i==2 else data['choices'][0]['finish_reason']
    reply=''.join(t.get('text','') for t in data['content']) if i==2 else data['choices'][0]['message']['content']
    if not reply or any(v in reply for k,v in env.items() if k.endswith('API_KEY') and v):raise ValueError()
    return dict(model=name,returned=data.get('model'),prompt=prompt,reply=reply,finish=reason,date=datetime.datetime.now().astimezone().isoformat(),usage={k:v for k,v in usage.items() if k in ['input_tokens','output_tokens','prompt_tokens','completion_tokens','total_tokens','cost'] and isinstance(v,(int,float))})
if __name__=='__main__':
    if sys.argv[1:]!=['--pilot-once']:sys.exit('Dry run. No requests.')
    env={}
    for line in (root/'.env').read_text(encoding='utf-8-sig').splitlines():
        k,_,v=line.partition('=')
        env[k.strip()]=v.strip().strip(chr(34)).strip(chr(39))
    with out.open('x') as f:f.write('[]')
    rows=[]
    for i,m in enumerate(models):
        try:
            item=ask(i)
            rows.append(item)
            out.write_text(json.dumps(rows,ensure_ascii=False),encoding='utf8')
            print(m,item['finish'],item['usage'])
        except Exception as e:print(m,type(e).__name__,getattr(e,'code',''))

