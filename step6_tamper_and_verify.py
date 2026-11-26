# Step 6: Modify the message, then verify again (expect: Verification failure)
import pathlib, subprocess
d = pathlib.Path('lab09_work')
msg = d / 'message.txt'
original = msg.read_text().strip()
if not original.endswith('(MODIFIED)'):
    msg.write_text(original + ' (MODIFIED)\n', encoding='utf-8')
r = subprocess.run(['openssl','dgst','-sha256','-verify',str(d/'public.pem'),
                    '-signature',str(d/'signature.bin'),str(msg)],
                   text=True, capture_output=True)
print('CHANGED MESSAGE:', msg.read_text().strip())
print('CHANGED MESSAGE VERIFICATION:', r.stdout.strip() or r.stderr.strip())
assert r.returncode != 0
print('PASS: a real cryptographic signature verified; editing the message broke it.')
print('Step 6 OK')
