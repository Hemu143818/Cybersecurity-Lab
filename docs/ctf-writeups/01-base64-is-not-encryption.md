# CTF Write-up: Base64 Is Not Encryption

- **Platform:** Practice challenge (this repo)
- **Category:** crypto / encoding
- **Difficulty:** Beginner

## Summary
A "secret" message was only Base64-encoded. Encoding is not encryption —
anyone can decode it without a key.

## Challenge
```text
ZmxhZ3tiYXNlNjRfaXNfbm90X2VuY3J5cHRpb259
```

## Recon
The text uses only letters, digits and ends with a typical Base64 shape.
No key is given, which suggests simple encoding, not real encryption.

## Steps
1. Recognise the format as Base64.
2. Decode it with this repo's cipher tool:

```bash
python tools/cipher_tool.py base64-decode "ZmxhZ3tiYXNlNjRfaXNfbm90X2VuY3J5cHRpb259"
```

## Flag
`flag{base64_is_not_encryption}`

## Lessons learned
- Base64 / hex / ROT13 are **encodings**, not protection.
- Real secrets need proper encryption and key management.
- In CTFs, try decoding before assuming strong crypto.
