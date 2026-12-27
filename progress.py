#!/usr/bin/env python3
"""Render a short progress page from JSON. Usage: progress.py '{"title": ...}', progress.py state.json, or progress.py - for standard input"""
import html
import json
import os
import re
import sys
import tempfile
import time
import unicodedata
from pathlib import Path

LABEL = {"done": "Listo", "doing": "En curso", "todo": "Pendiente", "blocked": "Bloqueado"}
MODE = {"parallel": "En paralelo", "sequence": "En secuencia"}
STAGES = [("base", "1. Base común"), ("parts", "2. Partes a la vez"), ("join", "3. Unir y probar"), ("review", "4. Revisión final")]
ARROW = '<svg class="a" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 7.5l5 5 5-5"/></svg>'
CSS = """
*{box-sizing:border-box}body{margin:0;font:14px/1.45 var(--font-sans,system-ui,sans-serif);background:var(--background,#fff);color:var(--foreground,#171717)}
h1{font-size:17px;margin:0 0 2px}h2{font-size:12px;font-weight:600;margin:16px 0 6px;color:var(--muted-foreground,#666)}
p{margin:0}.m{color:var(--muted-foreground,#666);font-size:13px}
.bar{display:flex;gap:3px;margin:12px 0 4px}.bar i{flex:1;height:6px;border-radius:3px;background:var(--border,#ddd)}
.bar .done{background:var(--ok)}.bar .doing{background:var(--go)}.bar .blocked{background:var(--destructive,#dc2626)}
.g{display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:8px}.l{display:grid;gap:8px}
.s{border:1px solid var(--border,#ddd);border-radius:var(--radius,8px);padding:10px 12px}
.s b{display:block;font-weight:600}.t{font-size:12px;font-weight:600}.t.done{color:var(--ok)}.t.doing{color:var(--go)}
.t.todo{color:var(--muted-foreground,#666)}.t.blocked{color:var(--destructive,#dc2626)}
summary{display:block;position:relative;padding-right:32px;cursor:pointer;list-style:none;border-radius:var(--radius,8px)}
summary::-webkit-details-marker{display:none}summary:focus-visible{outline:2px solid var(--ring,#2563eb);outline-offset:2px}
summary span.m{display:block}.a{position:absolute;right:4px;top:4px;width:20px;height:20px;color:var(--muted-foreground,#666);transition:transform .15s}
summary:hover .a{color:var(--foreground,#171717)}details[open] .a{transform:rotate(180deg)}
@media (prefers-reduced-motion:reduce){.a{transition:none}}
.n{margin-top:14px}.y{margin-top:14px;padding:12px 16px;border-radius:var(--radius,8px);background:var(--muted,#f3f3f3)}
html{--ok:#15803d;--go:#2563eb;color-scheme:light dark}
@media (prefers-color-scheme:dark){html{--ok:#4ade80;--go:#60a5fa}}
"""


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    arg = sys.argv[1]
    if arg.lstrip().startswith("{"):
        text = arg
    else:
        text = sys.stdin.read() if arg == "-" else Path(arg).read_text()
    d = json.loads(text)
    steps, mode = d.get("steps") or [], d.get("mode")
    if mode not in MODE or not steps:
        sys.exit("error: 'mode' must be parallel or sequence, and 'steps' cannot be empty")
    e = lambda v: html.escape(str(v or ""))
    for s in steps:
        if s.get("status") not in LABEL:
            sys.exit(f"error: unknown status in step {s.get('name')!r}")
        if mode == "parallel" and s.get("stage") not in dict(STAGES):
            sys.exit(f"error: unknown stage in step {s.get('name')!r}")

    def card(s):
        who = f" · {e(s['who'])}" if s.get("who") else ""
        note = f'<p class="m">{e(s["note"])}</p>' if s.get("note") else ""
        return f'<div class="s"><span class="t {s["status"]}">{LABEL[s["status"]]}</span><span class="m">{who}</span><b>{e(s["name"])}</b>{note}</div>'

    done = sum(s["status"] == "done" for s in steps)
    if mode == "parallel":
        body = "".join(
            f'<h2>{title}</h2><div class="g">{"".join(card(s) for s in steps if s["stage"] == key)}</div>'
            for key, title in STAGES if any(s["stage"] == key for s in steps)
        )
    else:
        body = '<h2>Pasos en orden</h2><div class="l">' + "".join(card(s) for s in steps) + "</div>"
    reason = f": {e(d['reason'])}" if d.get("reason") else ""
    bar = "".join(f'<i class="{s["status"]}"></i>' for s in steps)
    tail = f'<p class="n"><b>Sigue:</b> {e(d["next"])}</p>' if d.get("next") else ""
    tail += f'<div class="y"><b>Necesito de ti:</b> {e(d["needs_you"])}</div>' if d.get("needs_you") else ""
    # The details start closed, so the visible line must say when something needs attention.
    blocked = sum(s["status"] == "blocked" for s in steps)
    flags = (f" · {blocked} con bloqueo" if blocked else "") + (" · <b>Necesito de ti</b>" if d.get("needs_you") else "")
    page = f"""<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>{e(d.get("title"))}</title><style>{CSS}</style><details><summary><h1>{e(d.get("title"))}</h1><span class="m">{MODE[mode]}{reason}</span>
<div class="bar">{bar}</div><span class="m">{done} de {len(steps)} listos{flags}</span>{ARROW}</summary>{body}{tail}</details></html>"""

    chat = os.environ.get("ORCA_CHAT_SCRATCH_DIR")
    folder = Path(chat) if chat and os.access(chat, os.W_OK) else Path(tempfile.gettempdir())
    plain = unicodedata.normalize("NFKD", str(d.get("title", ""))).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-z0-9]+", "-", plain.lower()).strip("-")[:40] or "progreso"
    out = folder / f"progreso-{slug}-{time.time_ns() // 1_000_000 % 10**9}.html"
    out.write_text(page)
    if folder != Path(tempfile.gettempdir()):
        print("Put this line alone in your reply, outside a code block:")
        print(f'::orca-visual{{file="{out.name}" title="Progreso"}}')
    else:
        print(f"Give the user this path to open in a browser: {out}")


if __name__ == "__main__":
    main()
