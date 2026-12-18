# CTF Write-up: Caesar's Secret Message

- **Platform:** Practice challenge (this repo)
- **Category:** crypto
- **Difficulty:** Beginner

## Summary
A message was shifted by 3 letters (Caesar cipher). Shifting back reveals
the plaintext.

## Challenge
```text
wkh iodj lv fdhvdu_flskhu
```

## Recon
Word pattern `wkh` looks like `the` shifted by 3 (t->w, h->k, e->h).
That gives the shift amount directly.

## Steps
```bash
python tools/cipher_tool.py caesar "wkh iodj lv fdhvdu_flskhu" --shift 3 --decode
# the flag is caesar_cipher
```

## Flag
`flag{caesar_cipher}`

## Lessons learned
- Caesar cipher has only 25 possible shifts — trivial to brute force.
- Short common words (`the`, `flag`) reveal the shift quickly.
