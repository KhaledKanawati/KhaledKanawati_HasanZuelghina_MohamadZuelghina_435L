import os
import secrets
import sqlite3
from flask import Flask, jsonify, request, abort
from werkzeug.exceptions import HTTPException
from db import close_db, init_db
from common import OWNERS


def create_app(test_config=None, service=None):
    app = Flask(__name__)
    app.config.update(
        DATABASE=os.environ.get('DATABASE', os.path.join(os.path.dirname(__file__), 'data', 'security.db')),
        SECRET_KEY=os.environ.get('SECRET_KEY') or secrets.token_urlsafe(32),
    )
    from engineering import settings
    app.config.update(settings())
    if test_config:
        app.config.update(test_config)
    os.makedirs(os.path.dirname(app.config['DATABASE']) or '.', exist_ok=True)
    app.teardown_appcontext(close_db)
    with app.app_context():
        init_db()

    from services import users, assets, incidents, threats, logs, reports
    from services import vulnerabilities, notifications, playbooks
    for module in (users, assets, incidents, threats, logs, reports,
                   vulnerabilities, notifications, playbooks):
        module.register(app)

    from engineering import install
    install(app, service)

    from services import saved, recommendations
    saved.register(app)
    recommendations.register(app)
    def versioned_incidents():
        result = app.view_functions['incidents']()
        if not isinstance(result, list):
            return result
        return {'version': 2, 'items': result}

    versioned_incidents.allowed_roles = app.view_functions['incidents'].allowed_roles

    # V2 changes the response envelope while preserving the original route.
    app.add_url_rule('/v2/Mohamad_Zuelghina/incidents', endpoint='incidents_v2',
                     view_func=versioned_incidents, methods=['GET'])

    @app.after_request
    def response_metadata(response):
        from flask import g
        if hasattr(g, 'cache_result'):
            response.headers['X-Cache'] = g.cache_result
        return response

    if service:
        @app.before_request
        def limit_service():
            if request.path in ('/health', '/health/live', '/health/ready'):
                return
            parts = request.path.strip('/').split('/')
            if parts[0] == 'v2':
                parts = parts[1:]
            group = parts[1] if len(parts) > 1 else ''
            if group == 'actions':
                group = 'playbooks'
            if group != service or parts[0] != OWNERS.get(group):
                abort(404)

    @app.errorhandler(HTTPException)
    def http_error(err):
        return jsonify(status='error', message=err.description), err.code

    @app.errorhandler(sqlite3.IntegrityError)
    def db_error(err):
        return jsonify(status='error', message='Record conflicts with an existing record or a required relationship'), 409

    @app.errorhandler(sqlite3.OperationalError)
    def db_unavailable(err):
        app.logger.error('Database operation failed in %s', service or 'combined')
        return jsonify(status='error', message='Database is temporarily unavailable'), 503

    @app.get('/health')
    def health():
        return {'status': 'ok'}

    return app


if __name__ == '__main__':
    create_app().run(debug=False, port=5000)
