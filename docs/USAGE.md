# How to Use Every Tool / Prathi Tool Ela Use Cheyyali

Simple step-by-step guide for all tools in this repository.
Ee guide lo prathi tool ela run cheyyalo simple ga undi.

> **Safety first:** Only test systems/networks you own or have permission
> to test. Nee own system meeda, leda permission unna chota matrame use cheyyi.

---

## 0. Setup (first time only)

1. Install Python 3.10+ from https://www.python.org/downloads/
2. Clone this repository:

```bash
git clone https://github.com/Hemu143818/Cybersecurity-Lab.git
cd Cybersecurity-Lab
```

3. Check Python works:

```bash
python --version
```

No extra packages are needed — every tool uses only the Python standard
library. Windows lo `python` pani cheyyakapothe `py` ani try cheyyi.

**Tip:** Any tool ki `--help` add chesthe usage kanipisthundi:

```bash
python tools/port_scanner.py --help
```

---

## 1. Port Scanner — `tools/port_scanner.py`

**What / Enti:** Checks which TCP ports are open on a host you own.
Nee system lo e ports open unnayo choopisthundi.

```bash
# Scan common ports on your own machine
python tools/port_scanner.py 127.0.0.1

# Scan specific ports
python tools/port_scanner.py 127.0.0.1 --ports 22,80,443

# Scan a port range
python tools/port_scanner.py 127.0.0.1 --ports 8000-8010 --timeout 0.5
```

**Output artham:** `open` ani unna ports services run avuthunnayi.
Avsaram leni open ports close cheyyadam security ki manchidi.

---

## 2. Password Strength Checker — `tools/password_strength.py`

**What / Enti:** Tells if a password is weak or strong. Password ekkadiki
send avvadu, nee computer lone check avuthundi.

```bash
python tools/password_strength.py
```

Password type cheyyi (screen meeda kanipinchadu), Enter kotti.
`weak` vaste, kindha tips follow ayyi strong password pettuko. MFA kuda on cheyyi.

---

## 3. Hash Identifier — `tools/hash_identifier.py`

**What / Enti:** Hash choosi adi MD5 / SHA-256 / bcrypt lanti e type o chepthundi.
Idi hash ni crack cheyyadu, type matrame guess chesthundi.

```bash
python tools/hash_identifier.py 5d41402abc4b2a76b9719d911017c592
# Possible hash type(s): MD5, NTLM
```

---

## 4. Log Analyzer — `tools/log_analyzer.py`

**What / Enti:** Server auth log lo repeated failed logins (brute-force
attempts) pattukuntundi.

```bash
python tools/log_analyzer.py auth.log

# Flag IPs with 10+ failures instead of the default 5
python tools/log_analyzer.py auth.log --threshold 10
```

**Output artham:** `Suspicious IPs` list lo unna IPs nee server meeda
password guess cheyyadaniki try chesayi. Aa IPs ni block cheyyadam,
SSH key login use cheyyadam manchidi.

---

## 5. File Integrity Checker — `tools/file_integrity.py`

**What / Enti:** Files change ayyaya leda ani SHA-256 tho check chesthundi.
Evaraina file marchithe telisipothundi.

```bash
# Step 1: create a fingerprint list (manifest)
python tools/file_integrity.py create ./data --manifest manifest.json

# Step 2: later, verify nothing changed
python tools/file_integrity.py verify ./data --manifest manifest.json
```

**Output artham:** `CHANGED` / `MISSING` / `ADDED` ani vaste, aa file
manifest create chesina tarvata marcharu ani artham.

---

## 6. HTTP Security Headers Checker — `tools/http_headers.py`

**What / Enti:** Website security headers (HSTS, CSP, clickjacking
protection, etc.) unnaya leda ani check chesthundi.

```bash
python tools/http_headers.py https://example.com
```

**Output artham:** `[MISSING]` unna headers add chesthe website inka safe.
Score 6/6 vaste best.

---

## 7. SSL Certificate Checker — `tools/ssl_checker.py`

**What / Enti:** Website HTTPS certificate eppudu expire avuthundo chepthundi.

```bash
python tools/ssl_checker.py example.com
```

**Output artham:** `Days remaining` takkuva unte certificate renew cheyyali,
lekapothe website "not secure" ani choopisthundi.

---

## 8. DNS Lookup — `tools/dns_lookup.py`

**What / Enti:** Domain name ki IP address, IP ki domain name telusukuntundi.

```bash
python tools/dns_lookup.py example.com
python tools/dns_lookup.py 8.8.8.8
```

---

## 9. URL Safety Checker — `tools/url_safety.py`

**What / Enti:** Link phishing link la unda leda ani offline ga check
chesthundi. Link open cheyyadu, safe.

```bash
python tools/url_safety.py "http://192.168.1.1/login-verify"
```

**Output artham:** Warnings vaste aa link click cheyyaku. Bank/company
peru tho vachina link ayina, official app/website nunchi matrame open cheyyi.

---

## 10. Cipher Tool (CTF practice) — `tools/cipher_tool.py`

**What / Enti:** Base64, hex, ROT13, Caesar cipher encode/decode.
CTF challenges lo chala use avuthundi.

```bash
python tools/cipher_tool.py base64-encode "hello"
python tools/cipher_tool.py base64-decode "aGVsbG8="
python tools/cipher_tool.py hex-encode "hello"
python tools/cipher_tool.py hex-decode "68656c6c6f"
python tools/cipher_tool.py rot13 "uryyb"
python tools/cipher_tool.py caesar "khoor" --shift 3 --decode
```

---

## 11. Subdomain Finder — `tools/subdomain_finder.py`

**What / Enti:** Nee own domain ki `www`, `mail`, `api`, `dev` lanti common
subdomains unnaya leda ani check chesthundi. Marchipoyina old dev/test
sites hackers ki easy target, andhuke check cheyyali.

```bash
python tools/subdomain_finder.py example.com

# Nee own wordlist use cheyyali ante
python tools/subdomain_finder.py example.com --wordlist my-words.txt
```

**Output artham:** Kanipinchina prathi subdomain review cheyyi.
Avsaram leni old sites close cheyyi. Permission leni domains meeda run cheyyaku.

---

## CTF Write-ups — `docs/ctf-writeups/`

Solve chesina challenges notes ikkada unnayi: Base64, Caesar cipher,
phishing link spotting. Kotta challenge solve chesinappudu
`docs/ctf-notes-template.md` use chesi ikkada add cheyyi.

---

## Run the tests

Anni tools correct ga pani chesthunnaya ani check cheyyadaniki:

```bash
python -m unittest discover -s tests -v
```

`OK` ani vaste anni pass ayinattu.

## Common problems

| Problem | Fix |
| --- | --- |
| `python: command not found` | Python install cheyyi, leda `python3` / `py` try cheyyi |
| `No such file or directory` | Repo folder loki `cd Cybersecurity-Lab` chesava check cheyyi |
| Port scanner slow | `--timeout 0.5` add cheyyi |
| Website check fail | URL `https://` tho start avuthunda, internet unda check cheyyi |
