import json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
groups=['users','assets','incidents','threats','logs','reports','vulnerabilities','notifications','playbooks']
owners=['Khaled_Kanawati','Hasan_Zuelghina','Mohamad_Zuelghina']
folders=[]
def item(name,method,url,status,body=None,token='admin_token'):
    req={'method':method,'url':url,'header':[]}
    if token:req['auth']={'type':'bearer','bearer':[{'key':'token','value':'{{'+token+'}}','type':'string'}]}
    if body is not None:
        req['header']=[{'key':'Content-Type','value':'application/json'}]
        req['body']={'mode':'raw','raw':json.dumps(body,indent=2),'options':{'raw':{'language':'json'}}}
    return {'name':name,'request':req,'event':[{'listen':'test','script':{'type':'text/javascript','exec':[f'pm.test("HTTP {status}", () => pm.response.to.have.status({status}));']}}]}
auth=[]
for name in ['admin','analyst','employee','auditor']:
    r=item('Login '+name,'POST','{{users_url}}/Khaled_Kanawati/users/login',200,{'username':name,'password':'DemoPass123!'},None)
    r['event'][0]['script']['exec'].append('if (pm.response.code === 200) pm.environment.set("'+name+'_token", pm.response.json().token);')
    auth.append(r)
folders.append({'name':'00 Login first','item':auth})
for i,g in enumerate(groups):
    base='{{'+g+'_url}}/'+owners[i%3]+'/'+g
    read=base+('/summary' if g=='reports' else '/search' if g=='notifications' else '')
    invalid=item('400 - invalid input','GET',base+'/incidents?severity=Unknown',400) if g=='reports' else item('400 - missing fields','POST',base,400,{})
    forbidden=item('403 - forbidden','GET',base+'/summary',403,token='analyst_token') if g=='reports' else item('403 - forbidden','PUT',base+'/1/assign',403,{'analyst_id':2},token='employee_token') if g=='incidents' else item('403 - forbidden','DELETE',base+'/1',403,token='auditor_token')
    cases=[item('Healthy readiness','GET','{{'+g+'_url}}/health/ready',200),item('Successful read','GET',read,200),invalid,item('401 - no token','GET',read,401,token=None),forbidden,item('404 - missing resource','GET',base+('/missing' if g in ('users','reports') else '/999999'),404),item('500 - controlled exception','GET',base+'/_demo/failure/500',500),item('503 - controlled outage','GET',base+'/_demo/failure/503',503)]
    folders.append({'name':g.title()+' - '+owners[i%3].replace('_',' '),'item':cases})
extra=[]
extra.append(item('Threat cache MISS or HIT','GET','{{threats_url}}/Khaled_Kanawati/threats',200))
extra.append(item('Threat cache repeated HIT','GET','{{threats_url}}/Khaled_Kanawati/threats',200))
extra.append(item('Saved vulnerabilities for current analyst','GET','{{vulnerabilities_url}}/Khaled_Kanawati/vulnerabilities/saved',200,token='analyst_token'))
extra.append(item('Incident original version','GET','{{incidents_url}}/Mohamad_Zuelghina/incidents',200))
extra.append(item('Incident version 2','GET','{{incidents_url}}/v2/Mohamad_Zuelghina/incidents',200))
folders.append({'name':'10 Enhancement starting points','item':extra})
collection={'info':{'name':'Sprint II Engineering Checks','schema':'https://schema.getpostman.com/json/collection/v2.1.0/collection.json','description':'Seed demo users first. Local controlled 500/503 cases require FAULT_DEMOS=1; production leaves it off. Full enhancement demonstrations: docs/SPRINT2_EVIDENCE.md.'},'item':folders}
(root/'postman/Sprint_II.postman_collection.json').write_text(json.dumps(collection,indent=2))
values=[{'key':g+'_url','value':f'http://127.0.0.1:{5101+i}','enabled':True} for i,g in enumerate(groups)]
values += [{'key':r+'_token','value':'','enabled':True,'type':'secret'} for r in ['admin','analyst','employee','auditor']]
(root/'postman/Sprint_II.postman_environment.json').write_text(json.dumps({'name':'Sprint II Local Containers','values':values,'_postman_variable_scope':'environment'},indent=2))
print('Wrote Sprint II collection and environment')
