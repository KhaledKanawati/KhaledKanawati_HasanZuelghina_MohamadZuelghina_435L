import pytest
from werkzeug.exceptions import HTTPException
from common import positive_int
BASE = '/Mohamad_Zuelghina/reports'


def test_successful_read(call):
    assert call('GET', '/Mohamad_Zuelghina/reports/summary').status_code == 200


def test_invalid_input(call):
    assert call('GET', BASE+'/incidents?severity=Unknown').status_code == 400


def test_missing_credentials(env):
    assert env[1].get('/Mohamad_Zuelghina/reports/summary').status_code == 401


def test_role_denied(call):
    assert call('GET', BASE+'/summary', role='analyst').status_code == 403


def test_missing_resource(call):
    assert call('GET', '/Mohamad_Zuelghina/reports/missing').status_code == 404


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


def test_breaker_opens_probes_and_recovers():
    from engineering import Breaker, Unavailable
    clock = [0.0]
    breaker = Breaker(2,5,lambda:clock[0])
    def broken():
        raise OSError('private network details')
    for _ in range(2):
        with pytest.raises(Unavailable):
            breaker.call(broken)
    assert breaker.state == 'open'
    with pytest.raises(Unavailable):
        breaker.call(lambda:42)
    clock[0] = 6
    assert breaker.state == 'half-open'
    assert breaker.call(lambda:42) == 42
    assert breaker.state == 'closed'


def test_report_dependency_down_returns_503(env, call):
    env[0].config['SERVICE_URLS'] = {'incidents':'http://127.0.0.1:1'}
    assert call('GET',BASE+'/incidents').status_code == 503


def test_optimization_preserves_read_response(env, call):
    app = env[0]
    path = BASE+'/summary' if BASE.endswith('/reports') else BASE+'/search' if BASE.endswith('/notifications') else BASE
    app.config['OPTIMIZE'] = False
    before = call('GET', path).json
    app.config['OPTIMIZE'] = True
    assert call('GET', path).json == before


def test_half_open_failure_reopens_and_blocks_parallel_probe():
    from engineering import Breaker, Unavailable
    clock=[0.0];breaker=Breaker(1,5,lambda:clock[0])
    def broken():
        raise OSError('offline')
    with pytest.raises(Unavailable):breaker.call(broken)
    clock[0]=6
    with pytest.raises(Unavailable):breaker.call(broken)
    assert breaker.state == 'open'
    clock[0]=12
    def probe():
        with pytest.raises(Unavailable):breaker.call(lambda: 'parallel')
        return 'recovered'
    assert breaker.call(probe) == 'recovered'
    assert breaker.state == 'closed'
