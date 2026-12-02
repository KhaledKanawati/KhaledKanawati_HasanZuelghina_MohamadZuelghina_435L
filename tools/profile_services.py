"""Repeat the same seeded API workload with baseline and optimized helpers."""
import argparse
import cProfile
import io
import json
import platform
import pstats
import statistics
import sys
import tempfile
import time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from line_profiler import LineProfiler
from memory_profiler import memory_usage
from app import create_app
from common import OWNERS, audit, token_for
from db import Database, get_db, one, run
from werkzeug.security import generate_password_hash

GROUPS = [g for g in OWNERS if g != 'actions']


def seed(app, count):
    with app.app_context():
        conn = get_db()._conn
        for name, role in [('admin','Admin'),('employee','Employee')]:
            conn.execute('INSERT INTO users(full_name,username,email,password_hash,department,role) VALUES(?,?,?,?,?,?)',
                         (name,name,name+'@profile.test',generate_password_hash('Profile123!'),'IT',role))
        for i in range(count):
            conn.execute('INSERT INTO users(full_name,username,email,password_hash,department,role) VALUES(?,?,?,?,?,?)', ('User '+str(i),'user'+str(i),'user'+str(i)+'@profile.test','not-used','IT','Employee'))
            conn.execute('INSERT INTO assets(name,type,ip_address,owner_id,department,criticality) VALUES(?,?,?,?,?,?)', ('host'+str(i),'Server','192.0.2.1',1,'IT','High'))
            conn.execute('INSERT INTO incidents(title,description,category,severity,reporter_id) VALUES(?,?,?,?,?)',('Incident','Details','Email','High',2))
            conn.execute('INSERT INTO threats(type,value,description,severity,source) VALUES(?,?,?,?,?)',('Domain','host'+str(i)+'.test','Indicator','High','SOC'))
            conn.execute('INSERT INTO vulnerabilities(title,description,cvss,severity,asset_id,source) VALUES(?,?,?,?,?,?)',('Patch','Details',8,'High',i+1,'SOC'))
            conn.execute('INSERT INTO notifications(user_id,title,message,type,severity) VALUES(?,?,?,?,?)',(1,'Review','Details','Security Alert','High'))
            conn.execute('INSERT INTO playbooks(name,description,category,severity,created_by) VALUES(?,?,?,?,?)',('Review','Details','Email','High',1))
            conn.execute('INSERT INTO logs(user_id,action,description,severity,service) VALUES(?,?,?,?,?)',(1,'read','Details','Information','assets'))
        conn.commit()
        return {name: {'Authorization':'Bearer '+token_for(one('SELECT * FROM users WHERE username=?',(name,)))} for name in ('admin','employee')}


def measure(group, count, repeats, out):
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        for optimized in (False, True):
            label = 'after' if optimized else 'before'
            app = create_app({'TESTING':True,'DATABASE':str(Path(tmp)/(label+'.db')),
                              'SECRET_KEY':'profiling-only','OPTIMIZE':optimized,'LOGIN_LIMIT':0,'CACHE_TTL':0})
            headers = seed(app, count)
            client = app.test_client()
            base = '/'+OWNERS[group]+'/'+group
            path = base+'/summary' if group=='reports' else base+'/search' if group=='notifications' else base
            def workload():
                for _ in range(repeats):
                    assert client.get(path,headers=headers['admin']).status_code == 200
                    # A denied mutation executes the audit path without altering service records.
                    denied = base+'/1/assign' if group=='incidents' else base+'/1'
                    method = 'PUT' if group=='incidents' else 'DELETE'
                    assert client.open(denied,method=method,headers=headers['employee']).status_code in (403,404,405)
            workload()
            timings = []
            for _ in range(5):
                start = time.perf_counter();workload();timings.append(time.perf_counter()-start)
            prof = cProfile.Profile();prof.runcall(workload);prof.dump_stats(str(out/(group+'_'+label+'.prof')))
            with (out/(group+'_'+label+'_cpu.txt')).open('w') as stream:
                pstats.Stats(prof, stream=stream).strip_dirs().sort_stats('cumulative').print_stats(25)
            endpoint = app.url_map.bind('').match(path, method='GET')[0]
            lp = LineProfiler(Database.many, audit, app.view_functions[endpoint])
            lp.runcall(workload)
            with (out/(group+'_'+label+'_lines.txt')).open('w') as stream:
                lp.print_stats(stream=stream)
            memory = memory_usage((workload,(),{}), interval=0.01, max_iterations=1)
            results[label] = {'median_seconds':statistics.median(timings),'runs_seconds':timings,
                              'peak_rss_mib':max(memory),'rss_growth_mib':max(memory)-min(memory)}
    results['rows_per_entity'] = count;results['repeats'] = repeats
    results['percent_time_change'] = 100*(results['after']['median_seconds']/results['before']['median_seconds']-1)
    return results


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--service',choices=GROUPS)
    parser.add_argument('--rows',type=int,default=500);parser.add_argument('--repeats',type=int,default=15)
    args=parser.parse_args();out=Path('artifacts/profiles');out.mkdir(parents=True,exist_ok=True)
    result={'environment':{'python':sys.version,'platform':platform.platform(),'rows':args.rows,'repeats':args.repeats},'services':{}}
    for group in [args.service] if args.service else GROUPS:
        result['services'][group]=measure(group,args.rows,args.repeats,out)
        (out/(group+'.json')).write_text(json.dumps(result['services'][group],indent=2))
        print(group, json.dumps(result['services'][group]), flush=True)
    (out/'summary.json').write_text(json.dumps(result,indent=2))


if __name__=='__main__':
    main()
