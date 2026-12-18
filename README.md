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
- [ ] HTTP security-header checker
- [ ] Subdomain enumeration for domains you own
- [ ] CTF write-ups

## License

MIT — see [LICENSE](LICENSE).
