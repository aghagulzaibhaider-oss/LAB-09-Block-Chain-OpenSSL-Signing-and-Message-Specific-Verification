# Lab 09 – OpenSSL Signing: Purpose, Logic, Viva

## Purpose (short)
Show that a hash only detects changes, while a digital signature (private key signs, public key verifies) also ties a message to a key holder. Changing even one byte makes verification fail. This is the principle behind signed blockchain transactions.

## Logic, step by step
1. Check OpenSSL exists.
2. Generate a temporary 2048-bit RSA private key; derive the public key.
3. Write a fictitious message (default or via `--message`).
4. Sign: OpenSSL hashes the message with SHA-256 and encrypts-style signs the digest with the private key.
5. Verify with the public key -> `Verified OK`.
6. Append " (MODIFIED)" to the message and verify again -> `Verification failure`.
7. `assert` confirms valid passes and tampered fails; the temp folder (and keys) is deleted on exit.

## Extension
`--message` argparse option: each run signs its own chosen text.

## Viva
- Q1: Public key cannot sign; only the private key signs.
- Q2: A valid signature does not prove legal authority, only key possession.
- Q3: Keys must be bound to verified identities (certificates), otherwise an attacker's key verifies the attacker's signatures.

## Submission
Command transcript (screenshot of Colab output), code, result table, three viva answers.
