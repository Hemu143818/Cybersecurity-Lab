# Ethical Hacking Learning Roadmap

A practical order for learning cybersecurity and building portfolio projects.
Practise only in labs, CTFs, or systems you own / have permission to test.

## 1. Foundations
- How the internet works: DNS, HTTP/HTTPS, TCP vs UDP, ports
- Linux command line and file permissions
- Python scripting for automation

## 2. Networking security
- Port scanning and service enumeration (`tools/port_scanner.py`)
- Reading packet captures with Wireshark
- Firewalls, VPNs and network segmentation

## 3. Web security
- OWASP Top 10: injection, XSS, broken access control, SSRF
- Security headers, cookies, TLS basics
- Practise on intentionally vulnerable lab apps (e.g. DVWA, Juice Shop)

## 4. Cryptography basics
- Hashing vs encryption (`tools/hash_identifier.py`)
- Password storage: bcrypt/Argon2, salting, MFA
- File integrity and digital signatures (`tools/file_integrity.py`)

## 5. Defensive skills
- Log analysis and detection (`tools/log_analyzer.py`)
- Hardening SSH, updates, least-privilege accounts
- Backups and incident-response basics

## 6. CTF practice
- Start with beginner rooms on legal practice platforms
- Write up every challenge using `ctf-notes-template.md`
- Publish write-ups in this repo to show your progress

## Certifications to explore later
- CompTIA Security+
- Google Cybersecurity Certificate
- AWS Certified Cloud Practitioner → Security specialty path
