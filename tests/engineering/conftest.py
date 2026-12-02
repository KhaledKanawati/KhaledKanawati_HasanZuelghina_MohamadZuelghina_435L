import pytest
from app import create_app
from common import token_for
from db import run, one
from werkzeug.security import generate_password_hash

HASH = generate_password_hash('Pass12345')

@pytest.fixture
def env(tmp_path):
    app = create_app({'TESTING': True, 'DATABASE': str(tmp_path/'test.db'),
                      'SECRET_KEY': 'isolated-test-secret', 'LOGIN_LIMIT': 0, 'FAULT_DEMOS': True})
    with app.app_context():
        tokens = {}
        for name, role in [('admin','Admin'),('analyst','Analyst'),('employee','Employee'),('auditor','Auditor')]:
            id = run('INSERT INTO users(full_name,username,email,password_hash,department,role) VALUES(?,?,?,?,?,?)',
                     (name,name,name+'@example.test',HASH,'IT',role))
            tokens[name] = {'Authorization': 'Bearer '+token_for(one('SELECT * FROM users WHERE id=?',(id,)))}
        run("INSERT INTO assets(name,type,ip_address,owner_id,department,criticality) VALUES('server','Server','192.0.2.1',1,'IT','High')")
        run("INSERT INTO incidents(title,description,category,severity,reporter_id,analyst_id) VALUES('Email alert','Review','Email','High',3,2)")
        run("INSERT INTO vulnerabilities(title,description,cve,cvss,severity,asset_id,source) VALUES('Patch','Patch needed','CVE-2026-1234',8,'High',1,'SOC')")
    return app, app.test_client(), tokens

@pytest.fixture
def call(env):
    app, client, tokens = env
    def send(method, path, data=None, role='admin'):
        return client.open(path, method=method, json=data, headers=tokens[role])
    return send
