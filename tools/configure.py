"""Create or rotate a local signing key; never print it."""
from pathlib import Path
import argparse
import secrets

parser = argparse.ArgumentParser()
parser.add_argument('--rotate', action='store_true')
args = parser.parse_args()
path = Path(__file__).resolve().parents[1] / '.env'
if path.exists() and not args.rotate:
    raise SystemExit('.env already exists; use --rotate to replace the key')
old = path.read_text().splitlines() if path.exists() else ['APP_ENV=production', 'FAULT_DEMOS=0']
lines = [line for line in old if not line.startswith('SECRET_KEY=')]
path.write_text('\n'.join(lines + ['SECRET_KEY=' + secrets.token_urlsafe(48)]) + '\n')
try:
    path.chmod(0o600)
except OSError:
    pass
print('Signing key ' + ('rotated' if args.rotate else 'created') + '; restart services. Existing tokens are invalid after rotation.')
