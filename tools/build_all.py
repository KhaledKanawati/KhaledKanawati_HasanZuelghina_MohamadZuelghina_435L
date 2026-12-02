from pathlib import Path
import argparse
import subprocess
import sys

root=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--make',action='store_true');args=parser.parse_args()
out=root/'artifacts/builds';out.mkdir(parents=True,exist_ok=True)
for group in ['users','assets','incidents','threats','logs','reports','vulnerabilities','notifications','playbooks']:
    cmd=['make','build','test','package'] if args.make else [str(Path(sys.executable).with_name('pyb.exe' if sys.platform=='win32' else 'pyb')),'--no-venvs','build','test','package']
    result=subprocess.run(cmd,cwd=root/'services'/group,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (out/(group+('_make' if args.make else '_pybuilder')+'.txt')).write_text(result.stdout)
    print(group,result.returncode,flush=True)
    if result.returncode:
        raise SystemExit(result.stdout)
