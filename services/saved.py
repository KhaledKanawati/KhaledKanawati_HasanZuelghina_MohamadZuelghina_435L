from flask import g
from common import ADMIN, ANALYST, auth, ref
from db import many, run


def register(app):
    base = '/Khaled_Kanawati/vulnerabilities/saved'

    @app.get(base)
    @auth(ADMIN, ANALYST)
    def saved_vulnerabilities():
        return many('SELECT v.* FROM vulnerabilities v JOIN saved_vulnerabilities s ON v.id=s.vulnerability_id WHERE s.user_id=? ORDER BY v.id', (g.user['id'],))

    @app.post(base + '/<int:id>')
    @auth(ADMIN, ANALYST)
    def save_vulnerability(id):
        ref('vulnerabilities', id)
        run('INSERT OR IGNORE INTO saved_vulnerabilities(user_id,vulnerability_id) VALUES(?,?)', (g.user['id'], id))
        return {'user_id': g.user['id'], 'vulnerability_id': id}, 201

    @app.delete(base + '/<int:id>')
    @auth(ADMIN, ANALYST)
    def unsave_vulnerability(id):
        ref('vulnerabilities', id)
        run('DELETE FROM saved_vulnerabilities WHERE user_id=? AND vulnerability_id=?', (g.user['id'], id))
        return {'message': 'Saved item removed'}
