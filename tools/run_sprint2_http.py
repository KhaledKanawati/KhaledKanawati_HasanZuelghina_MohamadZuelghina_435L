"""Execute the importable collection against running services, saving redacted outputs."""
import json
import re
import time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
root=Path(__file__).resolve().parents[1]
collection=json.loads((root/'postman/Sprint_II.postman_collection.json').read_text())
env=json.loads((root/'postman/Sprint_II.postman_environment.json').read_text())
values={x['key']:x['value'] for x in env['values']};records=[]
def expand(text):
    return re.sub(r'{{(.*?)}}',lambda m:values[m[1]],text)
def call(name,method,url,expected,data=None,token='admin_token'):
    url=expand(url);headers={}
    if token:headers['Authorization']='Bearer '+values[token]
    if data is not None:headers['Content-Type']='application/json'
    req=Request(url,data=json.dumps(data).encode() if data is not None else None,headers=headers,method=method)
    start=time.perf_counter()
    try:
        response=urlopen(req,timeout=15)
    except HTTPError as err:
        response=err
    body=json.load(response);code=response.code
    if '/users/login' in url and code==200:values[name.split()[-1]+'_token']=body['token']
    safe_body={**body,'token':'[redacted]'} if isinstance(body,dict) and 'token' in body else body
    records.append({'name':name,'method':method,'url':url,'expected':expected,'status':code,'request':('[credentials omitted]' if '/login' in url else data),'response':safe_body,'seconds':time.perf_counter()-start,'headers':{k:v for k,v in response.headers.items() if k in ('X-Cache','Retry-After')}})
    assert code==expected,(name,code,body)
    return body
for folder in collection['item']:
    for item in folder['item']:
        req=item['request'];status=int(re.search(r'HTTP (\d+)',item['event'][0]['script']['exec'][0])[1])
        token=req.get('auth',{}).get('bearer',[{}])[0].get('value','')
        token=token[2:-2] if token else None
        data=json.loads(req['body']['raw']) if 'body' in req else None
        call(item['name'],req['method'],req['url'],status,data,token)
path=root/'artifacts/http_checks.json';path.write_text(json.dumps({'passed':len(records),'failed':0,'records':records},indent=2))
print(f'{len(records)} HTTP checks passed; outputs: {path}')
