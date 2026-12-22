#!/usr/bin/env python3
"""Offline release checks for the static, script-free portfolio.

No dependencies, network requests, or code execution from generated pages.
Not a complete secret scanner, vulnerability test, or proof of ASVS compliance.
"""
import argparse
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
import re
from urllib.parse import unquote, urlsplit

REQUIRED_CSP = {
    "default-src": "'none'",
    "script-src": "'none'",
    "style-src": "'self'",
    "img-src": "'self'",
    "font-src": "'self'",
    "connect-src": "'none'",
    "object-src": "'none'",
    "base-uri": "'none'",
    "form-action": "'none'",
    "frame-src": "'none'",
}
SECRET_PATTERNS = (
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |DSA |ENCRYPTED )?PRIVATE KEY-----"),
    re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
)
PRIVATE_SUFFIXES = {".rtf", ".patch", ".orig", ".rej", ".bak", ".key", ".pem", ".p12", ".pfx", ".keystore", ".doc", ".docx", ".zip", ".pcap", ".pcapng", ".log", ".sqlite", ".db"}
PRIVATE_NAMES = {"readme.md", "review-notes.md", "start-here.md", "github token", "credentials.json", "secrets.json", "secrets.yml", "secrets.yaml", "id_rsa", "id_ed25519", "gemfile", "gemfile.lock", "agents.md", "agents.html", "security-standard.md", "security-standard.html"}
PRIVATE_DIRS = {".git", ".ssh", ".bundle", "private", "secrets", "backups", "scripts", "vendor", ".github"}
TEXT_SUFFIXES = {".html", ".htm", ".css", ".js", ".json", ".txt", ".xml", ".md", ".yml", ".yaml", ".svg"}
BLOCKED_TAGS = {"script", "iframe", "frame", "frameset", "object", "embed", "applet", "form", "input", "textarea", "select", "base", "style", "svg", "math"}
LOCAL_RESOURCE_FIELDS = {"src", "poster", "background"}
RESUME_URL = "/assets/documents/marci-ma-resume.pdf"
EXPECTED_PAGES = {"index.html", "labs/index.html", "ctf/index.html", "about/index.html"}
EXPECTED_PAGES.update(f"labs/{slug}.html" for slug in (
    "packet-sniffing-and-spoofing", "linux-firewall-implementation",
    "dns-cache-poisoning", "tcp-protocol-attacks", "cross-site-request-forgery",
    "format-string-exploitation", "md5-collision-attacks", "pki-and-mitm-attacks",
))



def exact_exists(root, relative):
    """Require correct case even on a case-insensitive macOS filesystem."""
    path = root
    for part in relative.parts:
        if part in ("", "."):
            continue
        if part == "..":
            return False
        try:
            if part not in {x.name for x in path.iterdir()}:
                return False
            path /= part
        except OSError:
            return False
        if path.is_symlink():
            return False
    return path.is_file()


def local_target(root, page, path):
    if not path:
        return True
    raw = unquote(path)
    if raw.startswith("//") or "\\" in raw or any(ord(c) < 32 or ord(c) == 127 for c in raw):
        return False
    parts = [] if raw.startswith("/") else list(page.relative_to(root).parent.parts)
    for part in PurePosixPath(raw.lstrip("/")).parts:
        if part in ("", "."):
            continue
        if part == "..":
            if not parts:
                return False
            parts.pop()
        else:
            parts.append(part)
    rel = PurePosixPath(*parts)
    return exact_exists(root, rel) or exact_exists(root, rel / "index.html")


def url_problem(root, page, url, local_only=False):
    value = url.strip()
    if not value:
        return "empty URL"
    if any(ord(c) < 32 or ord(c) == 127 for c in value) or "\\" in value:
        return "URL has a control character or backslash"
    if value.startswith("//"):
        return "protocol-relative URL"
    try:
        parsed = urlsplit(value)
        if parsed.scheme:
            if (not local_only and parsed.scheme.lower() == "https"
                    and parsed.hostname and not parsed.username and not parsed.password):
                return None
            return "non-HTTPS or unexpected external resource URL"
        if parsed.netloc:
            return "unexpected network location"
    except ValueError:
        return "invalid URL"
    if not local_target(root, page, parsed.path):
        return "local URL missing or has wrong case"
    return None


class PageChecker(HTMLParser):
    def __init__(self, root, path):
        super().__init__(convert_charrefs=True)
        self.root = root
        self.path = path
        self.issues = []
        self.in_head = False
        self.resume_downloads = 0
        self.csp_count = 0
        self.resource_seen = False

    def issue(self, reason):
        self.issues.append((self.getpos()[0], reason))

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)

    def handle_starttag(self, tag, attrs):
        names = [key.lower() for key, value in attrs]
        a = {key.lower(): value or "" for key, value in attrs}
        if len(names) != len(set(names)):
            self.issue("duplicate attribute")
        if tag == "head":
            self.in_head = True
        if tag == "meta":
            equiv = a.get("http-equiv", "").strip().lower()
            if equiv == "refresh":
                self.issue("meta refresh is not allowed")
            elif equiv == "content-security-policy":
                self.csp_count += 1
                if not self.in_head or self.resource_seen:
                    self.issue("CSP must be in head before resources")
                directives = {}
                for item in a.get("content", "").split(";"):
                    fields = item.strip().split()
                    if not fields:
                        continue
                    key, values = fields[0], " ".join(fields[1:])
                    if key in directives:
                        self.issue("duplicate CSP directive")
                    directives[key] = values
                if directives != REQUIRED_CSP:
                    self.issue("CSP differs from the reviewed static-site policy")
        if tag in BLOCKED_TAGS:
            self.issue(f"blocked active element: {tag}")
        for key in names:
            if key.startswith("on") or key in {"style", "srcdoc", "srcset", "formaction", "ping"}:
                self.issue(f"blocked attribute: {key}")
        if tag == "a" and a.get("target", "").lower() == "_blank":
            if not {"noopener", "noreferrer"}.intersection(a.get("rel", "").lower().split()):
                self.issue("new-tab link lacks noopener/noreferrer")
        if tag == "a" and a.get("href") == RESUME_URL and "download" in a:
            self.resume_downloads += 1
        if "href" in a:
            local_only = tag != "a"
            if local_only:
                self.resource_seen = True
            problem = url_problem(self.root, self.path, a["href"], local_only)
            if problem:
                self.issue(f"{tag} href: {problem}")
        for key in LOCAL_RESOURCE_FIELDS.intersection(a):
            self.resource_seen = True
            problem = url_problem(self.root, self.path, a[key], True)
            if problem:
                self.issue(f"{tag} {key}: {problem}")

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False

    def finish(self):
        if self.csp_count != 1:
            self.issue("expected exactly one CSP meta tag")
        if self.path.relative_to(self.root).as_posix() in EXPECTED_PAGES and self.resume_downloads != 1:
            self.issue("expected exactly one resume PDF download")
        return self.issues


def scan(root):
    findings = []
    pages = 0
    if exact_exists(root, PurePosixPath("resume/index.html")):
        findings.append(("resume/index.html", 0, "retired resume page present"))
    for expected in sorted(EXPECTED_PAGES):
        if not exact_exists(root, PurePosixPath(expected)):
            findings.append((expected, 0, "expected page missing"))
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root)
        if path.is_symlink():
            findings.append((str(rel), 0, "symlink in public output"))
            continue
        if not path.is_file():
            continue
        name = path.name.lower()
        lower_parts = {part.lower() for part in rel.parts[:-1]}
        if (lower_parts & PRIVATE_DIRS or name in PRIVATE_NAMES
                or name.startswith((".env", "github token", "github_token", "id_rsa", "id_ed25519"))
                or path.suffix.lower() in PRIVATE_SUFFIXES):
            findings.append((str(rel), 0, "private or disallowed file in public output"))
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError):
            findings.append((str(rel), 0, "unable to inspect text file"))
            continue
        if any(pattern.search(text) for pattern in SECRET_PATTERNS):
            findings.append((str(rel), 0, "potential credential or key marker (value omitted)"))
        if path.suffix.lower() in {".html", ".htm"}:
            pages += 1
            parser = PageChecker(root, path)
            try:
                parser.feed(text)
                parser.close()
            except (ValueError, AssertionError):
                findings.append((str(rel), 0, "HTML parse failed"))
                continue
            findings.extend((str(rel), line, reason) for line, reason in parser.finish())
        elif path.suffix.lower() == ".js":
            findings.append((str(rel), 0, "JavaScript file is outside script-free policy"))
        elif path.suffix.lower() == ".css":
            # Conservative textual check; the CSP/browser review remains necessary.
            if re.search(r"@import\b", text, re.I):
                findings.append((str(rel), 0, "CSS import requires review; use a local stylesheet"))
            for match in re.finditer(r"url\(\s*(['\"]?)([^'\"\)]+)\1\s*\)", text, re.I):
                if url_problem(root, path, match.group(2), True):
                    findings.append((str(rel), 0, "unexpected CSS resource URL"))
    return pages, findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", nargs="?", default="_site", type=Path)
    args = parser.parse_args()
    root = args.site.resolve()
    if not root.is_dir():
        print("FAIL: built site directory does not exist; build with Jekyll first.")
        return 1
    pages, findings = scan(root)
    if not pages:
        findings.append((".", 0, "no HTML pages found"))
    for name, line, reason in findings:
        # No matched credential, attribute value or content is printed.
        safe = name.encode("unicode_escape").decode("ascii")
        print(f"FAIL {safe}:{line}: {reason}")
    print(f"Checked {pages} HTML page(s); {len(findings)} finding(s).")
    print("FAIL: review findings." if findings else "PASS: static-site baseline checks (not a complete security audit).")
    return int(bool(findings))


if __name__ == "__main__":
    raise SystemExit(main())
