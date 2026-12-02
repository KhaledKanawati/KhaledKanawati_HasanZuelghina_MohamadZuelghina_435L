"""Run enhancement demonstrations against the local Compose stack."""
import json
import subprocess
import sys
import time
import uuid
from pathlib import Path
from run_sprint2_http import call, records, root, values

def docker(*args):
    result=subprocess.run(['docker','compose',*args],cwd=root,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if result.returncode:raise RuntimeError(result.stdout)
    return result.stdout

tag=uuid.uuid4().hex[:8]
asset=call('Create demo asset','POST','{{assets_url}}/Hasan_Zuelghina/assets',201,
           {'name':'sprint2-'+tag,'type':'Server','ip_address':'192.0.2.10','owner_id':1,'department':'IT','criticality':'High'})
base='{{threats_url}}/Khaled_Kanawati/threats'
threat=call('Create uncached threat','POST',base,201,{'type':'Domain','value':tag+'.test','description':'Cache example','severity':'Low','source':'Local demo'})
call('Cache miss','GET',base,200);call('Cache hit','GET',base,200)
assert records[-1]['headers'].get('X-Cache')=='HIT'
call('Update invalidates cache','PUT',base+'/'+str(threat['id']),200,{'severity':'High'})
rows=call('Fresh read after update','GET',base,200)
assert records[-1]['headers'].get('X-Cache')=='MISS'
assert next(x for x in rows if x['id']==threat['id'])['severity']=='High'
call('Delete invalidates cache','DELETE',base+'/'+str(threat['id']),200)
rows=call('Read after deletion','GET',base,200);assert not any(x['id']==threat['id'] for x in rows)
vuln=call('Create saved vulnerability','POST','{{vulnerabilities_url}}/Khaled_Kanawati/vulnerabilities',201,
          {'title':'Review patch','description':'Demo only','cve':'CVE-2026-1234','cvss':8.0,'severity':'High','asset_id':asset['id'],'source':'Local demo'})
saved='{{vulnerabilities_url}}/Khaled_Kanawati/vulnerabilities/saved'
call('Analyst saves item','POST',saved+'/'+str(vuln['id']),201,token='analyst_token')
rows=call('Analyst sees own saved item','GET',saved,200,token='analyst_token');assert any(x['id']==vuln['id'] for x in rows)
rows=call('Admin saved items are separate','GET',saved,200);assert not any(x['id']==vuln['id'] for x in rows)
call('Employee may not save','POST',saved+'/'+str(vuln['id']),403,token='employee_token')
call('Analyst removes saved item','DELETE',saved+'/'+str(vuln['id']),200,token='analyst_token')
incident=call('Create incident for recommendation','POST','{{incidents_url}}/Mohamad_Zuelghina/incidents',201,
              {'title':'Suspicious mail','description':'Demo','category':'Email-'+tag,'severity':'High'},token='employee_token')
call('Assign analyst','PUT','{{incidents_url}}/Mohamad_Zuelghina/incidents/'+str(incident['id'])+'/assign',200,{'analyst_id':2})
for severity in ('Low','High'):
    call('Create '+severity+' playbook','POST','{{playbooks_url}}/Mohamad_Zuelghina/playbooks',201,
         {'name':severity+' mail review','description':'Inspect messages','category':'Email-'+tag,'severity':severity})
recommend='{{playbooks_url}}/Mohamad_Zuelghina/playbooks/recommendations/'+str(incident['id'])
rows=call('Ranked recommendations','GET',recommend,200,token='analyst_token');assert rows['recommendations'][0]['score']==3
call('Recommendations deny employee','GET',recommend,403,token='employee_token')
old=call('Original incidents','GET','{{incidents_url}}/Mohamad_Zuelghina/incidents',200)
new=call('Version 2 envelope','GET','{{incidents_url}}/v2/Mohamad_Zuelghina/incidents',200);assert new['items']==old
reports='{{reports_url}}/Mohamad_Zuelghina/reports'
call('Healthy dependency call','GET',reports+'/incidents',200)
states=call('Closed circuit','GET',reports+'/dependencies',200);assert states['incidents']['state']=='closed'
try:
    docker('stop','incidents')
    call('Readiness detects dependency outage','GET','{{reports_url}}/health/ready',503)
    call('Liveness remains healthy','GET','{{reports_url}}/health/live',200)
    for _ in range(3):call('Dependency failure','GET',reports+'/incidents',503)
    states=call('Open circuit','GET',reports+'/dependencies',200);assert states['incidents']['state']=='open'
    call('Open circuit fails fast','GET',reports+'/incidents',503)
finally:
    docker('start','incidents')
time.sleep(5.2)
states=call('Half-open probe allowed','GET',reports+'/dependencies',200);assert states['incidents']['state']=='half-open'
call('Dependency recovery','GET',reports+'/incidents',200)
states=call('Circuit closed after recovery','GET',reports+'/dependencies',200);assert states['incidents']['state']=='closed'
docker('restart','assets')
time.sleep(2)
call('Asset persists after restart','GET','{{assets_url}}/Hasan_Zuelghina/assets/'+str(asset['id']),200)
# Key rotation proves that replacement is enforced by running containers.
subprocess.run([sys.executable,str(root/'tools/configure.py'),'--rotate'],check=True)
docker('up','-d','--wait')
call('Old token rejected after rotation','GET','{{assets_url}}/Hasan_Zuelghina/assets',401)
call('Login admin','POST','{{users_url}}/Khaled_Kanawati/users/login',200,{'username':'admin','password':'DemoPass123!'},token=None)
call('New token works after rotation','GET','{{assets_url}}/Hasan_Zuelghina/assets',200)
# Exhaust the configured login window, then demonstrate rejection and recovery.
from urllib.request import Request,urlopen
from urllib.error import HTTPError
url=values['users_url']+'/Khaled_Kanawati/users/login'
rate=[]
for _ in range(25):
    req=Request(url,data=b'{"username":"missing-demo-user","password":"wrong"}',headers={'Content-Type':'application/json'})
    try:r=urlopen(req)
    except HTTPError as e:r=e
    rate.append({'status':r.code,'body':json.load(r),'retry_after':r.headers.get('Retry-After')})
    if r.code==429:break
assert rate[-1]['status']==429
(root/'artifacts/rate_limit.json').write_text(json.dumps(rate,indent=2))
(root/'artifacts/enhancement_http.json').write_text(json.dumps({'passed':len(records),'records':records},indent=2))
print('Enhancement demonstrations passed; circuit, cache, ownership, versions, persistence, key rotation and throttling checked.')
