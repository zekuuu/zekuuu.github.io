"""Run before every commit: python tools/check.py

This repository is public. It fails when a file that git would publish
- looks like it holds a key, a password or a private file
- shows a path, address or email from somebody's computer or life
- is a picture with hidden data, such as where it was taken
- loads code from another site, or writes unescaped HTML
or when a project here is not listed on the portfolio, or a guide says how to
run code that is not open source. A "view" project may explain its official
installer, but never its source code.

It finds common mistakes, not all of them. Read the diff too.
"""
import json
import re
import subprocess
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EMAILS = {"zkg.balboa@gmail.com"}  # the contact address the owner chose to publish

PRIVATE_FILE = re.compile(r"(^|/)(\.env(?!\.example$)[^/]*|id_(rsa|ed25519|ecdsa)[^/]*|[^/]+\.(pem|key|p12|pfx|jks|keystore|sqlite3?|db|sql|dump|bak|log|har))$", re.I)
TEXT = {
    "private key": r"-----BEGIN [A-Z ]*PRIVATE KEY",
    "access key": r"\b(gh[pousr]_\w{30,}|github_pat_\w{30,}|sk-[\w-]{20,}|sk_live_\w{16,}|sb_secret_\w{16,}|AKIA[0-9A-Z]{16}|AIza[\w-]{35}|xox[abprs]-[\w-]{10,})",
    "signed token": r"\beyJ[\w-]{15,}\.[\w-]{15,}",
    "Discord bot token": r"\b[MNO][\w-]{23,27}\.[\w-]{6}\.[\w-]{27,}",
    "Discord webhook": r"discord(app)?\.com/api/webhooks/\d+",
    "password in an address": r"\b[a-z][a-z+]+://[^\s:/@]+:[^\s@/]+@",
    "filled-in secret": r"(?im)^\s*[\w.-]*(secret|token|password|passwd|api_?key|service_role_key)[\w.-]*[ \t]*=[ \t]*[\"']?(?!your|<|\$|change|example|xxx)[^\s\"'#]{8,}",
    "path on somebody's computer": r"(?i)\b[a-z]:\\+Users\\+(?!<|you|name)\w+|/(home|Users)/(?!<|you|name|user\b)\w+",
    "private network address": r"\b(192\.168|10\.\d{1,3}|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b",
    "phone number": r"(?<!\d)(\+63\s?|0)9\d{2}[\s-]?\d{3}[\s-]?\d{4}(?!\d)",
}
CODE = {
    "code from another site": r"<(script|iframe|embed|object|img)\b[^>]*\b(src|data)=[\"'](https?:)?//|<link\b(?=[^>]*stylesheet)[^>]*href=[\"'](https?:)?//|@import\s+[\"'(]|url\([\"']?(https?:)?//",
    "unescaped HTML or code from text": r"\.(innerHTML|outerHTML)\s*=|insertAdjacentHTML|document\.write|\beval\(|new Function\(",
    "new tab without noopener": r"<a\b(?=[^>]*target=\"_blank\")(?![^>]*noopener)[^>]*>",
    "page that is not https": r"(href|src)=[\"']http://(?!localhost)",
}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.(?!png|webp|svg)[a-z]{2,}(?:\.[a-z]{2,})?", re.I)
HIDDEN = {".webp": (b"EXIF", b"XMP "), ".png": (b"eXIf", b"tEXt", b"iTXt"), ".jpg": (b"Exif\0", b"ns.adobe.com/xap"), ".jpeg": (b"Exif\0", b"ns.adobe.com/xap")}


def scan(name, data):
    """The problems in one file. Never returns the secret itself, only its kind and line."""
    found = [f"{name}: private kind of file"] if PRIVATE_FILE.search(name) else []
    end = Path(name).suffix.lower()
    if end in HIDDEN:
        return found + [f"{name}: hidden data ({mark.decode(errors='replace').strip()})" for mark in HIDDEN[end] if mark in data]
    if b"\0" in data or name == "tools/check.py":
        return found
    text = data.decode("utf-8", errors="replace")
    rules = {**TEXT, **CODE} if end in {".html", ".js", ".css"} or name.startswith(("_docs/", "_help/")) else TEXT
    for kind, pattern in rules.items():
        found += [f"{name}:{text.count(chr(10), 0, m.start()) + 1}: {kind}" for m in re.finditer(pattern, text)]
    found += [f"{name}: email address that is not approved" for m in EMAIL.finditer(text) if m[0].lower() not in EMAILS]
    return found


LICENSE = re.compile(r"\b(MIT License|MIT No Attribution|Apache License|GNU (Lesser |Affero )?General Public|BSD [23]-Clause|Redistribution and use in source|ISC License|Mozilla Public License|free and unencumbered|CC0)", re.I)
# Working with source code. Never allowed in a guide that is not open.
SOURCE = re.compile(r"(?im)^#+ .*\b(run|set (it )?up|setup|deploy|put it online|get the code|build (it|from))\b|\bfrom source\b|\bgit clone\b|\bclone (the|this|its) (code|repo|repository|project)\b|\b(npm|pnpm|yarn|npx|pip|composer|docker|artisan) \w+|\b(python|py) -m\b|\bcargo (run|build|test|install)\b|\bjavac\b|\.env\b|\blocalhost\b|\b127\.0\.0\.1\b")
# Allowed only for open source, or for a "view" project with an official installer.
INSTALL = re.compile(r"(?im)^#+ .*\b(install|installing)\b")
BLOCK = re.compile(r"(?m)^\s*(```|~~~)")
FENCE = re.compile(r"(?ms)^```(\w*)\n(.*?)^```[ \t]*$")
OWN_FOLDER = re.compile(r"(%\w+%|~)[\\/][^&|;<>`]*")
INSTALLER = re.compile(r'(?m)^  installer: "([\w.-]*VERSION[\w.-]*\.(?:exe|msi|msix|dmg|pkg|appimage|deb|rpm|apk))"$')
# _includes/release.html makes this name, and every release link, from the project's own "repo".
RELEASE_FILE = "{{ release_file }}"
TYPED_RELEASE = re.compile(r"/releases/(download|tag|latest)/")


def installer(code, entry):
    """The file name of a "view" project's official installer. It is always looked up in the releases of its own repository."""
    file, repo = INSTALLER.search(entry), re.search(r'(?m)^  repo: "([^"]+)"', entry)
    return file[1] if code == "view" and file and repo else None


def without_app_blocks(text):
    """The guide without the code blocks an installer guide may have: every line names the installer, or a folder of the reader."""
    def keep(block):
        lines = [line.strip() for line in block[2].splitlines() if line.strip()]
        fine = all(OWN_FOLDER.fullmatch(line) for line in lines) if block[1] == "text" else all(RELEASE_FILE in line and not re.search(r"[&|;]", line) for line in lines)
        # Commands stay in the text, so SOURCE still reads them. Only the fence itself goes.
        return "\n" + block[2] if fine else block[0]
    return FENCE.sub(keep, text)


def rules_for(code, entry, guides):
    """What is wrong with an entry and its guides, given what a reader may do with the code."""
    if code not in ("open", "view", "private"):
        return ["code: must be open, view or private"]
    typed = ["download: is typed by hand. Use installer"] if re.search(r"(?m)^  download: ", entry) else []
    typed += [f"{name}:{text.count(chr(10), 0, m.start()) + 1}: a release link typed by hand. Use _includes/release.html" for name, text in guides for m in TYPED_RELEASE.finditer(text)]
    if code == "open":
        return typed
    app = installer(code, entry)
    found = typed if app else typed + [f"{key}: is only for open source, or an official installer from the project's own releases" for key in ("start", "start_url", "installer") if re.search(rf"(?m)^  {key}: ", entry)]
    for name, text in guides:
        text = without_app_blocks(text) if app else text
        for pattern in (SOURCE, BLOCK) if app else (SOURCE, BLOCK, INSTALL):
            found += [f"{name}:{text.count(chr(10), 0, m.start()) + 1}: says how to run code that is not open source" for m in pattern.finditer(text)]
    if code == "private":
        found += ["repo: a private project has no link to its code"] if re.search(r"(?m)^  repo: ", entry) else []
        found += [f"{name}: links to GitHub, but the code is private" for name, text in guides if "github.com/" in text]
    return found


def on_github(code, repo, app):
    """Is the repository still what the entry says it is?"""
    raw = code == "open" or app
    url = f"https://raw.githubusercontent.com/{repo}/HEAD/LICENSE" if raw else f"https://github.com/{repo}"
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            text = r.read().decode(errors="replace") if raw else ""
    except urllib.error.HTTPError as error:
        if error.code != 404:
            raise
        return [f"{repo}: no LICENSE file, or not public. It is not {code}" if raw else f"{repo}: not public any more. Use private"]
    if code == "open" and not LICENSE.search(text):
        return [f"{repo}: its license is not an open source one"]
    if app and not re.search(r"\bofficial\b[^.]*\binstaller\b", text):
        return [f"{repo}: its license does not say that people may use the official installer"]
    return []


def without_installer(file, releases):
    """The newest version, when it has no installer with the expected name. The site then offers an older one. GitHub leaves out drafts for visitors."""
    if not releases:
        return "no release"
    newest = next((r for r in releases if not r["prerelease"]), releases[0])
    wanted = file.replace("VERSION", newest["tag_name"].replace("v", "", 1))
    return None if wanted in [a["name"] for a in newest["assets"]] else newest["tag_name"]


def self_test():
    guide = lambda text: [("a.md", text)]
    for text in ["## Run it", "```bash\nls\n```", "npm install", "Copy `.env`", "http://localhost:3000"]:
        assert rules_for("view", "", guide(text)), f"missed: {text}"
        assert not rules_for("open", "", guide(text))
    assert rules_for("view", '  download: "x"', []) and rules_for("private", '  repo: "a/b"', []) and rules_for("", "", [])
    assert rules_for("private", "", guide("https://github.com/a/b"))
    app = '  repo: "a/b"\n  start: "x"\n  start_url: "/docs/a/"\n  installer: "App_VERSION-setup.exe"\n'
    exe = RELEASE_FILE
    for text in ["## Install it", f"```bat\n{exe} /S\n```", "```text\n%LOCALAPPDATA%\\App\\data\n```"]:
        assert not rules_for("view", app, guide(text)), f"false alarm: {text}"
        assert rules_for("view", '  repo: "a/b"', guide(text)) and rules_for("private", "", guide(text)), f"missed: {text}"
    for text in ["## Run it", "## Set it up", "## Build it", "Install it from source", "git clone https://github.com/a/b", "npm install", "python -m venv", "cargo build", "Copy `.env`", "http://127.0.0.1:80",
                 "```bat\ncd app\n```", "```bat\nother.exe /S\n```", "[x](https://github.com/a/b/releases/download/v1/x.exe)", f"```bat\n{exe} /S\nstart-dev.ps1\n```", f"```bat\n{exe} && npm install\n```", f"```bat\n{exe}; make\n```", "```text\nmake all\n```", "```text\n%APP%\\x & make\n```", f"```bat\n{exe}"]:
        assert rules_for("view", app, guide(text)), f"missed for an installer: {text}"
    for wrong in [app.replace("VERSION", "1.0"), app.replace("App_", "https://example.com/App_"), app.replace(".exe", ".zip"), app.replace('  repo: "a/b"\n', "")]:
        assert len(rules_for("view", wrong, guide("## Install it"))) == 4, f"missed: {wrong}"
    assert len(rules_for("private", app, [])) == 4
    assert not rules_for("view", '  repo: "a/b"', guide("## How it works\n\nThe game runs in rounds. See https://github.com/a/b"))
    page = "<loc>https://www.zeankurt.dev/{}</loc>".format
    assert listed_projects(page("projects/clario") + page("beavr")) == {"clario", "beavr"}
    assert listed_projects("<loc>https://zeankurt.vercel.app/beavr</loc>") == {"beavr"} and not listed_projects("<loc>https://example.com/beavr</loc>")
    assert not listed_projects(page("") + page("projects") + page("uses") + page("photography/events"))
    assert rules_for("open", '  download: "x"', []) and rules_for("open", "", guide("https://github.com/a/b/releases/tag/v1"))
    release = lambda tag, pre, *files: {"tag_name": tag, "prerelease": pre, "assets": [{"name": f} for f in files]}
    v2, v3 = release("v2", False, "x_2.exe"), release("v3", True)
    assert without_installer("x_VERSION.exe", [v3]) == "v3" and without_installer("x_VERSION.exe", [])
    assert not without_installer("x_VERSION.exe", [v2]) and not without_installer("x_VERSION.exe", [v3, v2])
    assert LICENSE.search("MIT No Attribution") and not LICENSE.search("All rights reserved")
    bad = {
        "a.md": ["TOKEN=" + "abcd1234efgh", "C:\\Users\\" + "maria\\x", "me@" + "school.edu.ph", "0917 " + "123 4567"],
        "a.js": ["x.inner" + "HTML = y", "ghp_" + "a" * 36],
        "a.html": ['<script src="https://x.y/z.js"></script>', '<a href="/" target="_blank">'],
        ".env": ["x"], "data/app.sqlite": ["x"], "a.webp": ["EXIF"],
    }
    for name, texts in bad.items():
        for text in texts:
            assert scan(name, text.encode()), f"missed in {name}: {text}"
    for text in ["DISCORD_TOKEN=\nCLIENT_ID=", "SUPABASE_SERVICE_ROLE_KEY=", "KEY=your_supabase_anon_key", "http://localhost:3000", "C:\\xampp\\php"]:
        assert not scan("a.md", text.encode()), f"false alarm: {text}"
    assert not scan(".env.example", b"TOKEN=")


def published():
    out = subprocess.run(["git", "ls-files", "-coz", "--exclude-standard"], cwd=ROOT, capture_output=True, check=True).stdout
    return sorted({n for n in out.decode().split("\0") if n and (ROOT / n).is_file()})


def listed_projects(sitemap):
    """Project names in the portfolio's sitemap. A project page is at /projects/<name> or at /<name>."""
    pages = {"projects", "uses", "how-i-work", "events", "photography"}
    return set(re.findall(r"<loc>https://(?:www\.zeankurt\.dev|zeankurt\.vercel\.app)/(?:projects/)?([\w-]+)</loc>", sitemap)) - pages


def portfolio():
    with urllib.request.urlopen("https://www.zeankurt.dev/sitemap.xml", timeout=20) as r:
        listed = listed_projects(r.read().decode())
    if not listed:
        return ["portfolio: its sitemap has no projects, so nothing could be compared"]
    found, slugs, repos = [], set(), []
    for entry in re.split(r"(?m)^(?=- slug: )", (ROOT / "_data/projects.yml").read_text(encoding="utf-8"))[1:]:
        slug = re.search(r'^- slug: "([^"]+)"', entry)[1]
        page = re.search(r'(?m)^  portfolio: "([^"]+)"', entry)
        slugs.add(slug)
        if not page or page[1] not in listed:
            found.append(f"{slug}: not on the portfolio")
        code = (re.search(r'(?m)^  code: "([^"]+)"', entry) or ["", ""])[1]
        repo = re.search(r'(?m)^  repo: "([^"]+)"', entry)
        paths = [ROOT / f"_docs/{slug}.md", *(ROOT / f"_docs/{slug}").glob("*.md")]
        guides = [(p.relative_to(ROOT).as_posix(), p.read_text(encoding="utf-8")) for p in paths if p.is_file()]
        found += [f"{slug}: {problem}" for problem in rules_for(code, entry, guides)]
        if repo and code in ("open", "view"):
            repos.append((code, repo[1], installer(code, entry)))
        file = INSTALLER.search(entry)
        if repo and file:
            try:
                with urllib.request.urlopen(f"https://api.github.com/repos/{repo[1]}/releases?per_page=30", timeout=20) as r:
                    missing = without_installer(file[1], json.load(r))
                if missing:
                    print(f"Note: {slug}: {missing} has no {file[1]}, so the site offers an older version or only the release page")
            except urllib.error.HTTPError:
                print(f"Note: {slug}: GitHub did not say what the newest release is")
    with ThreadPoolExecutor(8) as pool:
        found += [p for problems in pool.map(lambda r: on_github(*r), repos) for p in problems]
    for doc in (ROOT / "_docs").rglob("*.md"):
        project = re.search(r"(?m)^project: (\S+)", doc.read_text(encoding="utf-8"))
        if not project or project[1] not in slugs:
            found.append(f"{doc.relative_to(ROOT).as_posix()}: its project is not in projects.yml")
    for folder in (ROOT / "assets/img").iterdir():
        if folder.is_dir() and folder.name not in slugs:
            found.append(f"assets/img/{folder.name}: pictures of a project that is not here")
    return found


if __name__ == "__main__":
    self_test()
    files = published()
    problems = [p for n in files for p in scan(n, (ROOT / n).read_bytes())]
    try:
        problems += portfolio()
    except OSError as error:
        problems.append(f"portfolio or GitHub: could not be reached ({error}). Try again before you commit.")
    if problems:
        sys.exit("\n".join(problems) + f"\n\n{len(problems)} to fix. Do not commit.")
    print(f"OK: {len(files)} files and every project checked")
