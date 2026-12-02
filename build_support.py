from pathlib import Path
import compileall
import shutil
import subprocess
import sys
import zipfile


def action(service, target):
    root = Path(__file__).resolve().parent
    out = root / 'services' / service / 'target'
    if target == 'install':
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', str(root/'requirements-dev.txt')], check=True)
    elif target == 'build':
        if not compileall.compile_file(str(root/'services'/(service+'.py')), quiet=1):
            raise RuntimeError('Compilation failed')
        out.mkdir(exist_ok=True)
        (out/'build.txt').write_text(service + ': Python syntax verified\n')
    elif target == 'test':
        subprocess.run([sys.executable, '-m', 'pytest', str(root/'tests'/'engineering'/('test_'+service+'.py')), '-q'], cwd=root, check=True)
    elif target == 'package':
        action(service, 'build')
        with zipfile.ZipFile(out/(service+'.zip'), 'w', zipfile.ZIP_DEFLATED) as archive:
            for name in ['app.py','common.py','db.py','engineering.py','runtime.py','requirements.txt']:
                archive.write(root/name, name)
            for path in (root/'services').glob('*.py'):
                archive.write(path, path.relative_to(root))
            archive.write(root/'services'/service/'Dockerfile', 'Dockerfile')
    elif target == 'clean':
        if out.exists():
            shutil.rmtree(out)
    else:
        raise ValueError('Unknown target: ' + target)
    print(service + ': ' + target + ' complete')


if __name__ == '__main__':
    action(*sys.argv[1:])
