import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Hasan_Zuelghina/logs'


def test_successful_read(call):
    assert call('GET', '/Hasan_Zuelghina/logs').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Hasan_Zuelghina/logs').status_code == 401


def test_role_denied(call):
    assert call('DELETE', BASE+'/1', role='auditor').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Hasan_Zuelghina/logs/99999').status_code == 404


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


def test_user_query_uses_index(env):
    from db import get_db
    with env[0].app_context():
        plan = get_db().many('EXPLAIN QUERY PLAN SELECT * FROM logs WHERE user_id=? ORDER BY id DESC',(1,))
        assert any('idx_logs_user_id' in row['detail'] for row in plan)


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before
