"""Run the named pages' own controls() in-process, as build.py's control stage does for every page.

Usage: python -I page_controls.py <loganw.dev root> <module> [<module> ...]
"""
import importlib
import os
import sys

root = sys.argv[1]
os.chdir(root)
sys.path.insert(0, os.path.join(root, "site"))

caught = total = 0
for name in sys.argv[2:]:
    m = importlib.import_module("pages." + name)
    for cname, ok, how in getattr(m, "controls", lambda: [])():
        total += 1
        caught += bool(ok)
        print("%-8s %-40s %s" % ("caught" if ok else "PASSED", cname, how[:110].replace("\n", " ")))
print("%d of %d caught" % (caught, total))
