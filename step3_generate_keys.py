# Step 3: Generate a 2048-bit RSA private key and extract the public key
import pathlib, subprocess
d = pathlib.Path('lab09_work')
def run(cmd):
    r = subprocess.run(cmd, text=True, capture_output=True)
    if r.returncode: raise RuntimeError(r.stderr)
run(['openssl','genpkey','-algorithm','RSA','-pkeyopt','rsa_keygen_bits:2048','-out',str(d/'private.pem')])
run(['openssl','pkey','-in',str(d/'private.pem'),'-pubout','-out',str(d/'public.pem')])
print('Created lab09_work/private.pem (KEEP SECRET) and lab09_work/public.pem')
print('Step 3 OK')
