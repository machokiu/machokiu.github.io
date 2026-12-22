import tempfile
import unittest
from pathlib import Path

from security_check import EXPECTED_PAGES, REQUIRED_CSP, scan, url_problem

CSP = "; ".join(f"{k} {v}" for k, v in REQUIRED_CSP.items())
DOWNLOAD = '<a href="/assets/documents/marci-ma-resume.pdf" download>Resume</a>'
DOC = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="' + CSP + '"><title>Page</title></head><body>{}</body></html>'


class SecurityCheckTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for rel in EXPECTED_PAGES:
            page = self.root / rel
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(DOC.format(DOWNLOAD), encoding="utf-8")
        pdf = self.root / "assets/documents/marci-ma-resume.pdf"
        pdf.parent.mkdir(parents=True)
        pdf.write_bytes(b"fixture only")

    def tearDown(self):
        self.temp.cleanup()

    def write(self, fragment):
        (self.root / "index.html").write_text(DOC.format(DOWNLOAD + fragment), encoding="utf-8")

    def test_clean_site(self):
        self.write('<a href="https://www.linkedin.com/in/marcima">LinkedIn</a>'
                   '<pre><code>&lt;script&gt;example&lt;/script&gt;</code></pre>')
        pages, findings = scan(self.root)
        self.assertEqual(pages, 12)
        self.assertEqual(findings, [])

    def test_resume_download_required(self):
        for links in ("", DOWNLOAD.replace(" download", ""), DOWNLOAD * 2):
            (self.root / "about/index.html").write_text(DOC.format(links))
            self.assertTrue(any("resume PDF download" in reason for _, _, reason in scan(self.root)[1]))

    def test_retired_resume_route(self):
        self.write('<a href="/resume/">Resume</a>')
        self.assertTrue(any("local URL missing" in reason for _, _, reason in scan(self.root)[1]))
        (self.root / "resume").mkdir()
        (self.root / "resume/index.html").write_text(DOC.format(""))
        self.assertIn(("resume/index.html", 0, "retired resume page present"), scan(self.root)[1])

    def test_missing_report(self):
        (self.root / "labs/dns-cache-poisoning.html").unlink()
        self.assertIn(("labs/dns-cache-poisoning.html", 0, "expected page missing"),
                      scan(self.root)[1])

    def test_private_files(self):
        for name in ("notes.RTF", "README.md", "changes.patch"):
            (self.root / name).touch()
            self.assertIn((name, 0, "private or disallowed file in public output"),
                          scan(self.root)[1])

    def test_wrong_directory_case(self):
        self.write('<a href="/assets/Documents/marci-ma-resume.pdf">bad case</a>')
        self.assertTrue(any("wrong case" in reason for _, _, reason in scan(self.root)[1]))

    def test_reject_active_html(self):
        self.write('<script>alert(1)</script><div onclick="x()" style="color:red">x</div>'
                   '<iframe src="/"></iframe><form action="/"></form>')
        _, findings = scan(self.root)
        reasons = " ".join(x[2] for x in findings)
        for reason in ("script", "onclick", "style", "iframe", "form"):
            self.assertIn(reason, reasons)

    def test_reject_unsafe_url(self):
        self.write('<a href="javascript:example">bad</a><img src="https://example.com/a.png">'
                   '<a href="//example.com/">external</a><a href="http://example.com/">plain</a>')
        _, findings = scan(self.root)
        self.assertGreaterEqual(len(findings), 4)

    def test_missing_or_wrong_case_pdf(self):
        self.write('<a href="/assets/documents/Missing.pdf">bad</a><a href="/assets/documents/MARCI-MA-RESUME.pdf">case</a>')
        _, findings = scan(self.root)
        self.assertEqual(sum("wrong case" in x[2] for x in findings), 2)

    def test_missing_csp(self):
        (self.root / "index.html").write_text("<html><head></head><body>no CSP</body></html>")
        _, findings = scan(self.root)
        self.assertTrue(any("CSP" in x[2] for x in findings))

    def test_forbid_private_outputs_and_javascript(self):
        (self.root / ".env").write_text("DEMO_ONLY=fixture")
        (self.root / "app.js").write_text("/* fixture */")
        _, findings = scan(self.root)
        self.assertTrue(any("private" in x[2] for x in findings))
        self.assertTrue(any("JavaScript" in x[2] for x in findings))

    def test_invalid_csp(self):
        path = self.root / "index.html"
        path.write_text(DOC.replace("script-src 'none'", "script-src 'unsafe-inline'").format("bad"))
        _, findings = scan(self.root)
        self.assertTrue(any("differs" in x[2] for x in findings))

    def test_path_traversal(self):
        self.assertIsNotNone(url_problem(self.root, self.root / "index.html", "../outside"))

    def test_new_tab_link(self):
        self.write('<a target="_blank" href="https://example.com">external</a>')
        _, findings = scan(self.root)
        self.assertTrue(any("noopener" in x[2] for x in findings))


if __name__ == "__main__":
    unittest.main()
