"""Operational controls shared by the existing service processes."""
import json
import math
import os
import sqlite3
import threading
import time
from collections import OrderedDict, deque
from urllib.error import URLError
from urllib.request import urlopen
from flask import current_app, g, request
from itsdangerous import URLSafeTimedSerializer
from common import ADMIN, OWNERS, auth, fail
from db import get_db


class Unavailable(Exception):
    pass


class Breaker:
    def __init__(self, threshold=3, cooldown=5, clock=time.monotonic):
        self.threshold, self.cooldown, self.clock = threshold, cooldown, clock
        self.failures = 0
        self.opened = None
        self.probing = False
        self.lock = threading.Lock()

    @property
    def state(self):
        if self.opened is None:
            return 'closed'
        return 'half-open' if self.clock() - self.opened >= self.cooldown else 'open'

    def call(self, fn):
        with self.lock:
            if self.state == 'open' or self.probing:
                raise Unavailable('Dependency circuit is open; retry later')
            if self.state == 'half-open':
                self.probing = True
        try:
            result = fn()
        except (OSError, TimeoutError, URLError, Unavailable):
            with self.lock:
                self.failures += 1
                if self.failures >= self.threshold:
                    self.opened = self.clock()
                self.probing = False
            raise Unavailable('Required service is unavailable') from None
        except Exception:
            with self.lock:
                self.probing = False
            raise
        with self.lock:
            self.failures, self.opened, self.probing = 0, None, False
        return result


def settings():
    mode = os.environ.get('APP_ENV', 'development')
    key = os.environ.get('SECRET_KEY')
    if mode == 'production' and (not key or len(key) < 32):
        raise ValueError('Production SECRET_KEY must contain at least 32 characters')
    return dict(APP_ENV=mode, OPTIMIZE=True,
                SERVICE_URLS=json.loads(os.environ.get('SERVICE_URLS', '{}')),
                FAULT_DEMOS=os.environ.get('FAULT_DEMOS') == '1',
                LOGIN_LIMIT=int(os.environ.get('LOGIN_LIMIT', '20')),
                LOGIN_WINDOW=float(os.environ.get('LOGIN_WINDOW', '60')),
                CACHE_TTL=float(os.environ.get('CACHE_TTL', '15')),
                DEPENDENCY_TIMEOUT=float(os.environ.get('DEPENDENCY_TIMEOUT', '2')),
                BREAKER_THRESHOLD=int(os.environ.get('BREAKER_THRESHOLD', '3')),
                BREAKER_COOLDOWN=float(os.environ.get('BREAKER_COOLDOWN', '5')))


def install(app, service):
    app.extensions['signer'] = URLSafeTimedSerializer(app.config['SECRET_KEY'])
    app.extensions['breakers'] = {}
    app.extensions['login_windows'] = OrderedDict()
    app.extensions['control_lock'] = threading.Lock()
    app.extensions['threat_cache'] = OrderedDict()
    app.extensions['threat_cache_stats'] = {'hit': 0, 'miss': 0}

    @app.before_request
    def throttle_login():
        if request.path != '/Khaled_Kanawati/users/login':
            return
        limit = app.config['LOGIN_LIMIT']
        if limit <= 0:
            return
        now = time.monotonic()
        with app.extensions['control_lock']:
            windows = app.extensions['login_windows']
            key = request.remote_addr or 'local'
            times = windows.setdefault(key, deque())
            while times and times[0] <= now - app.config['LOGIN_WINDOW']:
                times.popleft()
            windows.move_to_end(key)
            if len(windows) > 10000:
                windows.popitem(last=False)
            if len(times) >= limit:
                retry = max(1, math.ceil(times[0] + app.config['LOGIN_WINDOW'] - now))
                return {'status': 'error', 'message': 'Login rate limit exceeded'}, 429, {'Retry-After': str(retry)}
            times.append(now)

    @app.get('/health/live')
    def live():
        return {'status': 'ok', 'service': service or 'combined'}

    @app.get('/health/ready')
    def ready():
        checks = {}
        try:
            get_db().one('SELECT 1 AS ok')
            checks['database'] = 'ok'
        except sqlite3.Error:
            checks['database'] = 'unavailable'
        dependencies = ('users', 'assets', 'incidents', 'threats', 'logs', 'vulnerabilities') if service == 'reports' else ()
        for group in dependencies:
            base = app.config['SERVICE_URLS'].get(group)
            if not base:
                continue
            try:
                with urlopen(base + '/health/live', timeout=app.config['DEPENDENCY_TIMEOUT']) as reply:
                    checks[group] = 'ok' if reply.status == 200 else 'unavailable'
            except (OSError, URLError, TimeoutError):
                checks[group] = 'unavailable'
        healthy = all(v == 'ok' for v in checks.values())
        return {'status': 'ok' if healthy else 'unavailable', 'service': service or 'combined', 'checks': checks}, 200 if healthy else 503

    @app.errorhandler(Unavailable)
    def unavailable(err):
        return {'status': 'error', 'message': str(err)}, 503

    @app.errorhandler(Exception)
    def unexpected(err):
        from werkzeug.exceptions import HTTPException
        if isinstance(err, HTTPException):
            return {'status': 'error', 'message': err.description}, err.code
        app.logger.error('Unhandled %s in %s', type(err).__name__, service or 'combined')
        return {'status': 'error', 'message': 'An unexpected server error occurred'}, 500

    if app.config['FAULT_DEMOS']:
        groups = [service] if service else [k for k in OWNERS if k != 'actions']
        for group in groups:
            def fault(code):
                if code == 503:
                    raise Unavailable('Demonstration dependency is temporarily unavailable')
                if code == 500:
                    raise RuntimeError('Controlled failure; never expose this detail')
                fail(400, 'Use 500 or 503 for the controlled demonstration')
            app.add_url_rule('/' + OWNERS[group] + '/' + group + '/_demo/failure/<int:code>',
                             endpoint='fault_' + group, view_func=auth(ADMIN)(fault))


def cached_threats(key, loader):
    app = current_app
    revision = get_db().one("SELECT version FROM cache_versions WHERE name='threats'")['version']
    now = time.monotonic()
    with app.extensions['control_lock']:
        cache = app.extensions['threat_cache']
        item = cache.get(key)
        if item and item[0] == revision and item[1] > now:
            app.extensions['threat_cache_stats']['hit'] += 1
            g.cache_result = 'HIT'
            return item[2]
    result = loader()
    with app.extensions['control_lock']:
        cache[key] = (revision, now + app.config['CACHE_TTL'], result)
        cache.move_to_end(key)
        while len(cache) > 128:
            cache.popitem(last=False)
        app.extensions['threat_cache_stats']['miss'] += 1
    g.cache_result = 'MISS'
    return result
