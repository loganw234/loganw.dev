"""Extract each round-4 agent's final messages, exactly, from the lead's session transcript.

Usage: python -I extract_reports.py <lead transcript .jsonl> <out dir>

A task notification reaches the transcript as a queue-operation "enqueue" record whose content holds
<task-id>, <result> and <usage>. The result text is HTML-escaped by the runtime (&lt; &gt; &amp;); it is
unescaped here, and nothing else is changed. One file per notification: <agent id>-<n>.md, numbered in
the order the notifications were enqueued, with the enqueue time on its first line. A report filed into
the ledger after it was sent is copied from these files by command, never retyped (round 3: a retyped
report differed from the message in 12 places).
"""
import html
import json
import os
import re
import sys

src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
seen = {}
with open(src, encoding="utf-8") as f:
    for line in f:
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if rec.get("type") != "queue-operation" or rec.get("operation") != "enqueue":
            continue
        content = rec.get("content")
        if not isinstance(content, str) or "<task-notification>" not in content:
            continue
        tid = re.search(r"<task-id>([^<]+)</task-id>", content)
        res = re.search(r"<result>(.*?)</result>", content, re.S)
        if not tid or not res:
            continue
        key = (tid.group(1), res.group(1))
        if key in seen:
            continue
        n = sum(1 for k in seen if k[0] == tid.group(1)) + 1
        seen[key] = n
        path = os.path.join(out, "%s-%d.md" % (tid.group(1), n))
        with open(path, "w", encoding="utf-8", newline="\n") as g:
            g.write("enqueued %s\n\n" % rec.get("timestamp"))
            g.write(html.unescape(res.group(1)))
            g.write("\n")
        print(path, len(res.group(1)))
