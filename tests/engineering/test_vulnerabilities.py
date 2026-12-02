import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Khaled_Kanawati/vulnerabilities'


def test_successful_read(call):
    assert call('GET', '/Khaled_Kanawati/vulnerabilities').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Khaled_Kanawati/vulnerabilities').status_code == 401


def test_role_denied(call):
    assert call('DELETE', BASE+'/1', role='auditor').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Khaled_Kanawati/vulnerabilities/99999').status_code == 404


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


def test_saved_items_are_private_and_idempotent(call):
    path = BASE+'/saved'
    for _ in range(2):
        assert call('POST', path+'/1', role='analyst').status_code == 201
    assert len(call('GET', path, role='analyst').json) == 1
    assert call('GET', path).json == []
    assert call('POST', path+'/99999', role='analyst').status_code == 404
    assert call('GET', path, role='employee').status_code == 403
    assert call('DELETE', path+'/1', role='analyst').status_code == 200
    assert call('GET', path, role='analyst').json == []


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before
