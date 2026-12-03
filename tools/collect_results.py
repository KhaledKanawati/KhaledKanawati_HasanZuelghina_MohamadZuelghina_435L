import json
import platform
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path
root=Path(__file__).resolve().parents[1];out=root/'docs/sprint2_results';out.mkdir(parents=True,exist_ok=True)
files=['pytest.txt','tests.xml','coverage.json','http_checks.json','enhancement_http.json','enhancement_benchmarks.json','rate_limit.json','docker-status.json','docker-logs.txt','docker-up.txt','docker-stop-restart.txt']
for name in files:
    path=root/'artifacts'/name
    if path.exists():(out/name).write_bytes(path.read_bytes())
for folder in ['builds','profiles']:
    dest=out/folder;dest.mkdir(exist_ok=True)
    for src in (root/'artifacts'/folder).glob('*'):
        if src.suffix in ('.txt','.json'):(dest/src.name).write_bytes(src.read_bytes())
print('Copied actual text/JSON results to docs/sprint2_results; no screenshots created.')
