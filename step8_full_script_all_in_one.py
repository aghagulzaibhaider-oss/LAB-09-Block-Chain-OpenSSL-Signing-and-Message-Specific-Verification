#!/usr/bin/env python3
"""Lab 09: generate temporary RSA keys, sign a fake certificate message with
OpenSSL, verify it, then tamper with the message and show verification fails."""
import argparse, pathlib, shutil, subprocess, tempfile

# --- Extension: accept a custom (fictitious) message from the command line ---
parser = argparse.ArgumentParser()
parser.add_argument('--message', default='University issued certificate C-777',
                    help='fictitious text to sign')
args, _ = parser.parse_known_args()   # parse_known_args so it also works inside Colab/Jupyter

# Step 1: check that OpenSSL exists
if not shutil.which('openssl'):
    raise SystemExit('ERROR: install openssl with: sudo apt install openssl')

def call(cmd, quiet=False):
    """Run a command; raise an error on failure unless quiet=True."""
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode and not quiet:
        raise RuntimeError(' '.join(cmd) + ': ' + p.stderr)
    return p

# Everything lives in a temporary folder that is deleted on exit
with tempfile.TemporaryDirectory(prefix='blockchain_week09_') as folder:
    d = pathlib.Path(folder)
    key, pub = d / 'private.pem', d / 'public.pem'
    message, sig = d / 'message.txt', d / 'signature.bin'

    message.write_text(args.message + '\n', encoding='utf-8')

    # Step 2: generate 2048-bit RSA private key, then extract public key
    call(['openssl', 'genpkey', '-algorithm', 'RSA',
          '-pkeyopt', 'rsa_keygen_bits:2048', '-out', str(key)])
    call(['openssl', 'pkey', '-in', str(key), '-pubout', '-out', str(pub)])

    # Step 3: sign SHA-256 digest of the message with the PRIVATE key
    call(['openssl', 'dgst', '-sha256', '-sign', str(key),
          '-out', str(sig), str(message)])

    # Step 4: verify the original with the PUBLIC key
    valid = call(['openssl', 'dgst', '-sha256', '-verify', str(pub),
                  '-signature', str(sig), str(message)])
    print('ORIGINAL MESSAGE:', message.read_text().strip())
    print('VALID SIGNATURE:', valid.stdout.strip())

    # Step 5: tamper with the message and verify again (must fail)
    message.write_text(args.message + ' (MODIFIED)\n', encoding='utf-8')
    bad = call(['openssl', 'dgst', '-sha256', '-verify', str(pub),
                '-signature', str(sig), str(message)], quiet=True)
    print('CHANGED MESSAGE VERIFICATION:', bad.stdout.strip() or bad.stderr.strip())

    assert valid.returncode == 0 and bad.returncode != 0

print('PASS: a real cryptographic signature verified; editing the message broke it.')
print('Keys were temporary. For real keys, use appropriate key management; NEVER share a private key.')
