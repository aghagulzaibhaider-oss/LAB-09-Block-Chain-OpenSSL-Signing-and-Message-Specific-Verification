# Lab 09 – Viva Questions and Answers

## Q1. Can the public key sign?
**No.** In the signature scheme demonstrated, signing is done with the private key and
verification is done with the public key. The public key can be shared openly because it
can only check signatures, not create them. If someone could sign with the public key,
anyone could forge signatures.

## Q2. Does a valid signature prove legal university authority?
**No.** A valid signature proves that the message was signed by someone who holds the
matching private key, and that the message has not changed since signing. It does not
prove that a real, accredited university controls that key. Anyone can generate a key
pair and sign a message that says "University issued certificate". Legal authority needs
extra trust, such as a verified identity or a certificate from a trusted authority.

## Q3. Why bind public keys to identity?
Because an untrusted, attacker-controlled public key will happily verify the attacker's
own signatures. If you do not know whose public key it is, "Verified OK" only tells you
that the key matches the signature, not that the signer is who they claim to be. Binding
the public key to a verified issuer identity (for example through trusted certificates)
lets you trust that the signature really comes from that issuer.

## Extra questions you may be asked

**Why did verification fail after the message was changed?**
The signature is made over the hash of the original bytes. Changing even one character
produces a different hash, so the signature no longer matches.

**What is the difference between a hash and a digital signature?**
A hash only detects that data changed. A signature also links the data to a private key
holder, so it supports authenticity as well as integrity.

**Why use temporary keys in this lab?**
They are for demonstration only. Real private keys must be stored securely and never
shared; here the keys are deleted in step 7.

**Do Bitcoin and Ethereum use RSA?**
No. They use elliptic-curve signatures (ECDSA, secp256k1). RSA is used here for teaching.

**What does the --message extension show?**
Each new run generates its own keys and signature, which verify only that run's message
and fail if it is changed.
