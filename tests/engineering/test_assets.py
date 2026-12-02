import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Hasan_Zuelghina/assets'


def test_successful_read(call):
    assert call('GET', '/Hasan_Zuelghina/assets').status_code == 200


def test_invalid_input(call):
    assert call('POST', BASE, {}).status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Hasan_Zuelghina/assets').status_code == 401


def test_role_denied(call):
    assert call('DELETE', BASE+'/1', role='auditor').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Hasan_Zuelghina/assets/99999').status_code == 404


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


def test_production_rejects_missing_and_short_secret(monkeypatch, tmp_path):
    from app import create_app
    monkeypatch.setenv('APP_ENV','production')
    monkeypatch.delenv('SECRET_KEY', raising=False)
    with pytest.raises(ValueError, match='SECRET_KEY'):
        create_app({'DATABASE':str(tmp_path/'config.db')})
    monkeypatch.setenv('SECRET_KEY','short')
    with pytest.raises(ValueError):
        create_app({'DATABASE':str(tmp_path/'config.db')})


def test_key_rotation_rejects_old_token(env, tmp_path):
    from app import create_app
    app, client, tokens = env
    rotated = create_app({'TESTING':True,'DATABASE':app.config['DATABASE'],'SECRET_KEY':'replacement-key'})
    assert rotated.test_client().get(BASE, headers=tokens['admin']).status_code == 401


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before
