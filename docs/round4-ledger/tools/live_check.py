"""Compare the live site with the build, byte for byte.

Usage: python -I live_check.py <loganw.dev root> <base url> <commit>

Every file `git ls-files public` lists is fetched from <base url>/<path> and compared with the committed
file at HEAD, BUILD apart: BUILD is written by the deploy, and must name <commit>. Also: /resume must be the
same bytes as resume.html, and resume.pdf must be served as application/pdf. Prints one line per problem and a
summary; exits 1 on any problem.
"""
import hashlib
import subprocess
import sys
import urllib.request

root, base, commit = sys.argv[1], sys.argv[2].rstrip("/"), sys.argv[3]


def fetch(path):
    req = urllib.request.Request("%s/%s" % (base, path), headers={"User-Agent": "loganw-dev-live-check",
                                                                  "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers.get("Content-Type", "")


def committed(path):
    return subprocess.run(["git", "-C", root, "show", "HEAD:" + path], capture_output=True, check=True).stdout


files = subprocess.run(["git", "-C", root, "ls-files", "public"], capture_output=True, check=True,
                       text=True).stdout.split()
problems, same = [], 0
for f in files:
    rel = f[len("public/"):]
    try:
        live, ctype = fetch(rel)
    except Exception as e:
        problems.append("%s: not fetched: %s" % (rel, e))
        continue
    if rel == "BUILD":
        text = live.decode("utf-8", "replace").strip()
        if commit not in text:
            problems.append("BUILD: %r does not name %s" % (text[:120], commit))
        else:
            print("BUILD: %s" % text[:120])
        continue
    local = committed(f)
    if live == local:
        same += 1
    else:
        problems.append("%s: live %d bytes sha256 %s, build %d bytes sha256 %s"
                        % (rel, len(live), hashlib.sha256(live).hexdigest()[:12], len(local),
                           hashlib.sha256(local).hexdigest()[:12]))
    if rel == "resume.pdf" and not ctype.startswith("application/pdf"):
        problems.append("resume.pdf: served as %r" % ctype)

try:
    r, _ = fetch("resume")
    if r != committed("public/resume.html"):
        problems.append("/resume: not the same bytes as resume.html")
    else:
        print("/resume: the same bytes as resume.html")
except Exception as e:
    problems.append("/resume: not fetched: %s" % e)

for p in problems:
    print("PROBLEM " + p)
print("%d of %d published files byte-identical (BUILD apart); %d problem(s)" % (same, len(files) - 1, len(problems)))
sys.exit(1 if problems else 0)
