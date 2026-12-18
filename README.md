# Cybersecurity Lab

A hands-on **ethical hacking and defensive security** learning repository by
[Hemanth](https://github.com/Hemu143818).

This project contains small, readable Python tools for understanding how
security checks work, practising in a lab, and building a portfolio for
internships. Every tool uses only the Python standard library.

> **Ethical use only.** Run these tools only on systems and networks you own
> or have explicit written permission to test. See [SECURITY.md](SECURITY.md).

## Tools

| Tool | What it teaches | Example |
| --- | --- | --- |
| `tools/port_scanner.py` | TCP connect scanning and service exposure | `python tools/port_scanner.py 127.0.0.1` |
| `tools/password_strength.py` | Password entropy and policy checks | `python tools/password_strength.py` |
| `tools/hash_identifier.py` | Recognising common hash formats by length/charset | `python tools/hash_identifier.py <hash>` |
| `tools/log_analyzer.py` | Spotting repeated failed logins in auth logs | `python tools/log_analyzer.py sample.log` |
| `tools/file_integrity.py` | SHA-256 manifests to detect file tampering | `python tools/file_integrity.py create ./data` |
| `tools/http_headers.py` | HTTP security headers (HSTS, CSP, clickjacking) | `python tools/http_headers.py https://example.com` |
| `tools/ssl_checker.py` | TLS certificate expiry and issuer | `python tools/ssl_checker.py example.com` |
| `tools/dns_lookup.py` | DNS and reverse-DNS lookups | `python tools/dns_lookup.py example.com` |
| `tools/url_safety.py` | Offline phishing-indicator checks for URLs | `python tools/url_safety.py "<url>"` |
| `tools/cipher_tool.py` | Base64 / hex / ROT13 / Caesar for CTF practice | `python tools/cipher_tool.py rot13 "uryyb"` |
| `tools/subdomain_finder.py` | Common-subdomain discovery for domains you own | `python tools/subdomain_finder.py example.com` |

**Full step-by-step usage guide for every tool:**
[docs/USAGE.md](docs/USAGE.md) (English + Roman Telugu explanations).

## Quick start

```bash
git clone https://github.com/Hemu143818/Cybersecurity-Lab.git
cd Cybersecurity-Lab
python tools/port_scanner.py 127.0.0.1 --ports 22,80,443
python -m unittest discover -s tests -v
```

No third-party packages are required (Python 3.10+).

## Repository layout

```text
cybersecurity-lab/
├── tools/       # Standalone security learning tools
├── tests/       # Unit tests for the tools
├── docs/        # Learning roadmap and CTF note templates
├── SECURITY.md  # Ethical-use and reporting policy
└── README.md
```

## Hacking step-by-step guide

Start here: **[docs/hacking/](docs/hacking/README.md)** — 10 steps from
networking basics to camera/IoT security, Wi-Fi, web, cloud and CTFs.
Each step folder has 2 files: `01-tools.md` (tools list) and
`02-create-and-use.md` (how to create the tool and use it in your lab).

## Learning path

See [docs/learning-roadmap.md](docs/learning-roadmap.md) for a step-by-step
plan covering networking, Linux, web security, cryptography basics and CTF
practice. Use [docs/ctf-notes-template.md](docs/ctf-notes-template.md) to
document each challenge you solve.

## Roadmap

- [x] TCP port scanner for lab hosts
- [x] Password strength checker
- [x] Hash format identifier
- [x] Failed-login log analyzer
- [x] File integrity checker (SHA-256 manifests)
- [x] HTTP security-header checker
- [x] SSL certificate checker, DNS lookup, URL safety checker, cipher tool
- [x] Step-by-step usage guide for every tool (docs/USAGE.md)
- [x] Subdomain enumeration for domains you own
- [x] CTF write-ups (see docs/ctf-writeups/)

## License

MIT — see [LICENSE](LICENSE).
