# Step 1: Check that OpenSSL is available
import shutil, subprocess
if not shutil.which('openssl'):
    raise SystemExit('ERROR: install openssl with: apt install openssl')
print(subprocess.run(['openssl', 'version'], text=True, capture_output=True).stdout.strip())
print('Step 1 OK: OpenSSL is available')
