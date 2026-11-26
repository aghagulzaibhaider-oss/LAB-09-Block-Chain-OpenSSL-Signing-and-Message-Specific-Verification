# Lab 09 – OpenSSL Signing and Message-Specific Verification

Course: Introduction to Blockchain
Environment: Google Colab (Ubuntu Linux, Python 3, OpenSSL 3.0.13)
Type: Educational / simulated (fictitious certificate messages only)

## Purpose
A hash only detects changed bytes; it does not show who approved them. A digital
signature is created with a private key and verified with the matching public key.
This lab generates temporary RSA keys, signs a fictitious certificate message with
OpenSSL, verifies it, then changes the message and shows that verification fails.
The same idea underlies signed blockchain transactions (real chains such as Bitcoin
and Ethereum use ECDSA rather than RSA).

## Files
| File | Description |
|---|---|
| step1_check_openssl.py | Checks that OpenSSL is available |
| step2_create_message.py | Creates the message to sign (supports --message) |
| step3_generate_keys.py | Generates 2048-bit RSA private key and public key |
| step4_sign_message.py | Signs the SHA-256 digest of the message with the private key |
| step5_verify_original.py | Verifies the original message (expects Verified OK) |
| step6_tamper_and_verify.py | Modifies the message and verifies again (expects failure) |
| step7_cleanup.py | Deletes the temporary keys and files |
| step8_full_script_all_in_one.py | Complete script performing all steps in one run |

## How to run (Google Colab)
1. Upload the step files to Colab (folder icon -> upload).
2. Run each step in order, one per cell.

### Round 1 – default message
```
!python3 step1_check_openssl.py
!python3 step2_create_message.py
!python3 step3_generate_keys.py
!python3 step4_sign_message.py
!python3 step5_verify_original.py
!python3 step6_tamper_and_verify.py
!python3 step7_cleanup.py
```

### Round 2 – required extension (custom message)
```
!python3 step2_create_message.py --message "College-A issued MOCK-2026-005"
!python3 step3_generate_keys.py
!python3 step4_sign_message.py
!python3 step5_verify_original.py
!python3 step6_tamper_and_verify.py
!python3 step7_cleanup.py
```

### All-in-one alternative
```
!python3 step8_full_script_all_in_one.py
!python3 step8_full_script_all_in_one.py --message "College-A issued MOCK-2026-005"
```

## Logic
1. Check OpenSSL exists.
2. Save the message in lab09_work/message.txt.
3. openssl genpkey creates the private key; openssl pkey -pubout extracts the public key.
4. openssl dgst -sha256 -sign hashes the message and signs the hash with the private key.
5. openssl dgst -sha256 -verify checks the signature with the public key -> Verified OK.
6. The message is changed (" (MODIFIED)" appended); verification now fails because the
   signature matches only the original bytes.
7. Temporary files and keys are deleted.

## Results
| Run | Message signed | Original message | After change |
|---|---|---|---|
| Round 1 | University issued certificate C-777 | Verified OK | Verification failure |
| Round 2 | College-A issued MOCK-2026-005 | Verified OK | Verification failure |

Signature size in both runs: 256 bytes (2048-bit RSA).

## Extension
The --message option (argparse) lets each run sign its own fictitious text. A new
signature verifies its own message but fails once that message is changed.

## Safety notes
- All keys are temporary and deleted in step 7.
- Never copy, screenshot or share a real private key.
- RSA is used here for teaching; real blockchains use other algorithms and
  proper key management.
