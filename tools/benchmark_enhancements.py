import json
import statistics
import sys
import tempfile
import time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from app import create_app
from common import token_for
from db import get_db, one

out=Path('artifacts');out.mkdir(exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    app=create_app({'DATABASE':str(Path(tmp)/'bench.db'),'SECRET_KEY':'benchmark-key'})
    with app.app_context():
        conn=get_db()._conn
        conn.execute("INSERT INTO users(full_name,username,email,password_hash,department,role) VALUES('Admin','admin','a@b.test','unused','IT','Admin')")
        conn.executemany('INSERT INTO threats(type,value,description,severity,source) VALUES(?,?,?,?,?)',
                         [('Domain',f'host{i}.test','Review','High','SOC') for i in range(3000)])
        conn.executemany('INSERT INTO logs(user_id,action,description,severity,service) VALUES(?,?,?,?,?)',
                         [(1 if i%100==0 else None,'read','Sample','Information','users') for i in range(50000)])
        conn.commit()
        headers={'Authorization':'Bearer '+token_for(one('SELECT * FROM users WHERE id=1'))}
        conn.execute('DROP INDEX idx_logs_user_id')
        query='SELECT * FROM logs WHERE user_id=? ORDER BY id DESC'
        def query_time():
            start=time.perf_counter()
            for _ in range(50):
                conn.execute(query,(1,)).fetchall()
            return (time.perf_counter()-start)/50
        before=statistics.median(query_time() for _ in range(5))
        plan_before=[dict(r) for r in conn.execute('EXPLAIN QUERY PLAN '+query,(1,))]
        conn.execute('CREATE INDEX idx_logs_user_id ON logs(user_id,id DESC)')
        after=statistics.median(query_time() for _ in range(5))
        plan_after=[dict(r) for r in conn.execute('EXPLAIN QUERY PLAN '+query,(1,))]
    client=app.test_client();measurements={}
    for mode in ('miss','hit'):
        samples=[]
        for _ in range(30):
            if mode=='miss':app.extensions['threat_cache'].clear()
            else:client.get('/Khaled_Kanawati/threats',headers=headers)
            start=time.perf_counter();r=client.get('/Khaled_Kanawati/threats',headers=headers);samples.append(time.perf_counter()-start)
            assert r.status_code==200 and r.headers['X-Cache']==mode.upper()
        measurements[mode]=statistics.median(samples)
    results={'logs_index':{'rows':50000,'matching_rows':500,'before_seconds':before,'after_seconds':after,'plan_before':plan_before,'plan_after':plan_after},
             'threat_cache':{'rows':3000,'samples':30,'median_seconds':measurements}}
    (out/'enhancement_benchmarks.json').write_text(json.dumps(results,indent=2))
    print(json.dumps(results,indent=2))
