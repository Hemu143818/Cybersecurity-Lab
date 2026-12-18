"""Unit tests for the cybersecurity-lab tools."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "tools"))

import file_integrity
import hash_identifier
import log_analyzer
import password_strength
import port_scanner


class TestPortScanner(unittest.TestCase):
    def test_parse_ports(self):
        self.assertEqual(port_scanner.parse_ports("22,80,8000-8002"),
                         [22, 80, 8000, 8001, 8002])

    def test_parse_ports_rejects_out_of_range(self):
        with self.assertRaises(Exception):
            port_scanner.parse_ports("70000")


class TestPasswordStrength(unittest.TestCase):
    def test_common_password_is_weak(self):
        label, _ = password_strength.assess("password")
        self.assertEqual(label, "weak")

    def test_long_passphrase_is_strong(self):
        label, _ = password_strength.assess("Correct-Horse9-Battery-Staple!")
        self.assertIn(label, {"strong", "excellent"})


class TestHashIdentifier(unittest.TestCase):
    def test_md5(self):
        self.assertIn("MD5", hash_identifier.identify(
            "5d41402abc4b2a76b9719d911017c592"))

    def test_sha256(self):
        self.assertIn("SHA-256", hash_identifier.identify("a" * 64))

    def test_unknown(self):
        self.assertEqual(hash_identifier.identify("not-a-hash"), [])


class TestLogAnalyzer(unittest.TestCase):
    def test_counts_failures(self):
        text = (
            "Failed password for root from 1.2.3.4 port 22 ssh2\n"
            "Failed password for root from 1.2.3.4 port 22 ssh2\n"
            "Accepted password for hemanth from 5.6.7.8 port 22 ssh2\n"
        )
        failed, accepted = log_analyzer.analyse(text)
        self.assertEqual(failed["1.2.3.4"], 2)
        self.assertEqual(accepted["5.6.7.8"], 1)


class TestFileIntegrity(unittest.TestCase):
    def test_manifest_roundtrip(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "a.txt").write_text("hello")
            manifest = file_integrity.build_manifest(root)
            self.assertEqual(file_integrity.verify(root, manifest), [])
            (root / "a.txt").write_text("tampered")
            self.assertTrue(file_integrity.verify(root, manifest))


if __name__ == "__main__":
    unittest.main()


import cipher_tool
import dns_lookup
import http_headers
import url_safety


class TestCipherTool(unittest.TestCase):
    def test_base64_roundtrip(self):
        encoded = cipher_tool.run("base64-encode", "hello")
        self.assertEqual(cipher_tool.run("base64-decode", encoded), "hello")

    def test_caesar_decode(self):
        self.assertEqual(
            cipher_tool.run("caesar", "khoor", shift=3, decode=True), "hello")

    def test_rot13(self):
        self.assertEqual(cipher_tool.run("rot13", "uryyb"), "hello")


class TestUrlSafety(unittest.TestCase):
    def test_phishing_indicators(self):
        warnings = url_safety.check("http://192.168.1.1/login-verify")
        self.assertGreaterEqual(len(warnings), 2)

    def test_clean_url(self):
        self.assertEqual(url_safety.check("https://example.com"), [])


class TestHttpHeaders(unittest.TestCase):
    def test_grade(self):
        present, missing = http_headers.grade(
            {"Strict-Transport-Security": "max-age=31536000"})
        self.assertIn("Strict-Transport-Security", present)
        self.assertIn("Content-Security-Policy", missing)


class TestDnsLookup(unittest.TestCase):
    def test_localhost(self):
        lines = dns_lookup.lookup("localhost")
        self.assertTrue(any("127.0.0.1" in line or "::1" in line
                            for line in lines))


import subdomain_finder


class TestSubdomainFinder(unittest.TestCase):
    def test_resolve_localhost(self):
        self.assertIsNotNone(subdomain_finder.resolve("localhost"))

    def test_common_wordlist(self):
        self.assertIn("www", subdomain_finder.COMMON_SUBDOMAINS)
        self.assertIn("api", subdomain_finder.COMMON_SUBDOMAINS)
