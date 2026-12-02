import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Khaled_Kanawati/threats'


def test_successful_read(call):
    assert call('GET', '/Khaled_Kanawati/threats').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Khaled_Kanawati/threats').status_code == 401


def test_role_denied(call):
    assert call('DELETE', BASE+'/1', role='auditor').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Khaled_Kanawati/threats/99999').status_code == 404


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


def test_cache_invalidation_after_create_update_delete(call):
    assert call('GET', BASE).headers['X-Cache'] == 'MISS'
    assert call('GET', BASE).headers['X-Cache'] == 'HIT'
    data = {'type':'Domain','value':'example.test','severity':'Low','source':'SOC','description':'Review'}
    item = call('POST', BASE, data).json
    r = call('GET', BASE)
    assert r.headers['X-Cache'] == 'MISS' and len(r.json) == 1
    call('PUT', BASE+'/'+str(item['id']), {'severity':'High'})
    assert call('GET', BASE).json[0]['severity'] == 'High'
    call('DELETE', BASE+'/'+str(item['id']))
    assert call('GET', BASE).json == []


def test_cached_content_still_requires_permission(call):
    call('GET', BASE)
    assert call('GET', BASE, role='employee').status_code == 403


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before


def test_cache_expires_and_other_app_writes_invalidate(env, call, monkeypatch):
    from app import create_app
    app, client, tokens=env
    clock=[0.0]
    monkeypatch.setattr('engineering.time.monotonic',lambda:clock[0])
    assert call('GET',BASE).headers['X-Cache'] == 'MISS'
    assert call('GET',BASE).headers['X-Cache'] == 'HIT'
    clock[0]=16
    assert call('GET',BASE).headers['X-Cache'] == 'MISS'
    other=create_app({'DATABASE':app.config['DATABASE'],'SECRET_KEY':'isolated-test-secret'})
    r=other.test_client().post(BASE,headers=tokens['admin'],json={'type':'Domain','value':'other.test','description':'Review','severity':'Low','source':'SOC'})
    assert r.status_code == 201
    result=call('GET',BASE)
    assert result.headers['X-Cache'] == 'MISS' and result.json[0]['value']=='other.test'
