# Step 4: Sign the message (SHA-256 digest signed with the PRIVATE key)
import pathlib, subprocess
d = pathlib.Path('lab09_work')
r = subprocess.run(['openssl','dgst','-sha256','-sign',str(d/'private.pem'),
                    '-out',str(d/'signature.bin'),str(d/'message.txt')],
                   text=True, capture_output=True)
if r.returncode: raise RuntimeError(r.stderr)
print('Signature created, size:', (d/'signature.bin').stat().st_size, 'bytes')
print('Step 4 OK')
