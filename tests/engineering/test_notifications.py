import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Hasan_Zuelghina/notifications'


def test_successful_read(call):
    assert call('GET', '/Hasan_Zuelghina/notifications/search').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Hasan_Zuelghina/notifications/search').status_code == 401


def test_role_denied(call):
    assert call('DELETE', BASE+'/1', role='auditor').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Hasan_Zuelghina/notifications/99999').status_code == 404


@pytest.mark.parametrize('code', [500,503])
def test_controlled_operational_failure(call, code):
    r = call('GET', BASE+'/_demo/failure/'+str(code))
    assert r.status_code == code
    assert r.json['status'] == 'error'
    assert 'Controlled failure' not in r.json['message']


@pytest.mark.parametrize('value', [True,0,-1,'1.1',2**63])
def test_identifier_boundaries(env, value):
    with env[0].test_request_context():
        with pytest.raises(HTTPException) as err:
            positive_int(value, 'id')
        assert err.value.code == 400


def test_readiness_when_database_fails(env, monkeypatch):
    import sqlite3
    from db import Database
    monkeypatch.setattr(Database,'one',lambda *a,**k: (_ for _ in ()).throw(sqlite3.OperationalError('private path')))
    r = env[1].get('/health/ready')
    assert r.status_code == 503 and r.json['checks']['database'] == 'unavailable'
    assert 'private path' not in r.get_data(as_text=True)
    assert env[1].get('/health/live').status_code == 200


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before


def test_fault_routes_disabled_by_default(env):
    from app import create_app
    app=create_app({'TESTING':True,'DATABASE':env[0].config['DATABASE'], 'SECRET_KEY':'isolated-test-secret','FAULT_DEMOS':False})
    assert app.test_client().get(BASE+'/_demo/failure/500',headers=env[2]['admin']).status_code == 404
