# Step 5: Verify the original message with the PUBLIC key (expect: Verified OK)
import pathlib, subprocess
d = pathlib.Path('lab09_work')
r = subprocess.run(['openssl','dgst','-sha256','-verify',str(d/'public.pem'),
                    '-signature',str(d/'signature.bin'),str(d/'message.txt')],
                   text=True, capture_output=True)
print('MESSAGE:', (d/'message.txt').read_text().strip())
print('VALID SIGNATURE:', r.stdout.strip() or r.stderr.strip())
assert r.returncode == 0
print('Step 5 OK')
