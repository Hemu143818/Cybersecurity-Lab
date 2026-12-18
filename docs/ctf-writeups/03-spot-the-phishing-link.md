# CTF Write-up: Spot the Phishing Link

- **Platform:** Practice challenge (this repo)
- **Category:** awareness / forensics
- **Difficulty:** Beginner

## Summary
Decide which of these links is safe to click — without clicking any of them.

```text
1. https://example.com/account
2. http://192.168.1.1/login-verify
3. https://secure-bank-login-verify.example.net/update
```

## Steps
Run each URL through the offline checker in this repo:

```bash
python tools/url_safety.py "https://example.com/account"
python tools/url_safety.py "http://192.168.1.1/login-verify"
python tools/url_safety.py "https://secure-bank-login-verify.example.net/update"
```

## Findings
- Link 1: no obvious indicators.
- Link 2: not HTTPS, raw IP host, pressure words (`login`, `verify`).
- Link 3: many hyphens plus trust/pressure words imitating a bank.

## Lessons learned
- Check the real domain, not the words before it.
- Banks do not ask you to "verify" via random links — use the official app.
- When in doubt, do not click; open the official site yourself.
