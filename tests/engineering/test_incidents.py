import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Mohamad_Zuelghina/incidents'


def test_successful_read(call):
    assert call('GET', '/Mohamad_Zuelghina/incidents').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Mohamad_Zuelghina/incidents').status_code == 401


def test_role_denied(call):
    assert call('PUT', BASE+'/1/assign', {'analyst_id':2}, role='employee').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Mohamad_Zuelghina/incidents/99999').status_code == 404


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


def test_versions_coexist_and_enforce_scope(env, call):
    old = call('GET',BASE,role='employee')
    new = call('GET','/v2'+BASE,role='employee')
    assert old.json == new.json['items'] and new.json['version'] == 2
    assert env[1].get('/v2'+BASE).status_code == 401


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before
