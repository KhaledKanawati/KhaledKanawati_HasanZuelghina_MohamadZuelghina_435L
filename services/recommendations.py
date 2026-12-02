from common import ADMIN, ANALYST, AUDITOR, auth, ref
from db import many


def register(app):
    @app.get('/Mohamad_Zuelghina/playbooks/recommendations/<int:incident_id>')
    @auth(ADMIN, ANALYST, AUDITOR)
    def recommend_playbooks(incident_id):
        item = ref('incidents', incident_id)
        from flask import g
        from common import deny
        if g.user['role'] == ANALYST and item['analyst_id'] != g.user['id']:
            return deny()
        rows = many('SELECT id,name,category,severity FROM playbooks WHERE category=? ORDER BY id', (item['category'],))
        for row in rows:
            row['score'] = 2 + int(row['severity'] == item['severity'])
            row['reason'] = 'Category matches' + ('; severity matches' if row['score'] == 3 else '')
        rows.sort(key=lambda r: (-r['score'], r['id']))
        return {'incident_id': incident_id, 'recommendations': rows, 'rule': 'category=2; matching severity=1; ties by id'}
