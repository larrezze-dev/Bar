#!/usr/bin/env python3
"""Regenerate progress.md and progress.html from TASKLIST.md and docs/SESSION_LOG.md.

Usage:  python tools/update_progress.py
No third-party dependencies. Safe to run any time.
"""
from __future__ import annotations

import datetime as dt
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TASKLIST = ROOT / "TASKLIST.md"
LOG = ROOT / "docs" / "SESSION_LOG.md"
OUT_MD = ROOT / "progress.md"
OUT_HTML = ROOT / "progress.html"

PHASE_RE = re.compile(r"^##\s+(P\d+)\s+[—-]\s+(.+?)\s*$")
TASK_RE = re.compile(r"^-\s+\[(.)\]\s+(P\d+-\d+)\s+(.+?)\s*$")
WEIGHT_RE = re.compile(r"\{w=(\d+(?:\.\d+)?)\}")

STATUS = {" ": "todo", "~": "doing", "x": "done", "X": "done", "!": "blocked"}
STATUS_ES = {"todo": "Pendiente", "doing": "En curso", "done": "Hecho", "blocked": "Bloqueado"}
# In-progress tasks count as half done for the weighted percentage.
CREDIT = {"todo": 0.0, "doing": 0.5, "done": 1.0, "blocked": 0.0}


def parse_tasklist() -> list[dict]:
    phases: list[dict] = []
    for line in TASKLIST.read_text(encoding="utf-8").splitlines():
        if m := PHASE_RE.match(line):
            phases.append({"id": m.group(1), "title": m.group(2), "tasks": []})
        elif (m := TASK_RE.match(line)) and phases:
            text = m.group(3)
            w = WEIGHT_RE.search(text)
            phases[-1]["tasks"].append({
                "id": m.group(2),
                "status": STATUS.get(m.group(1), "todo"),
                "text": WEIGHT_RE.sub("", text).strip(),
                "w": float(w.group(1)) if w else 1.0,
            })
    for p in phases:
        tw = sum(t["w"] for t in p["tasks"]) or 1.0
        p["pct"] = round(100 * sum(t["w"] * CREDIT[t["status"]] for t in p["tasks"]) / tw, 1)
        p["counts"] = {s: sum(1 for t in p["tasks"] if t["status"] == s) for s in CREDIT}
        p["weight"] = tw
    return phases


def parse_log(limit: int = 5) -> list[dict]:
    """Entries start with '## YYYY-MM-DD ...'. Newest on top."""
    if not LOG.exists():
        return []
    entries, cur = [], None
    for line in LOG.read_text(encoding="utf-8").splitlines():
        if re.match(r"^## \d{4}-\d{2}-\d{2}", line):
            if cur:
                entries.append(cur)
            cur = {"title": line[3:].strip(), "body": []}
        elif cur is not None:
            cur["body"].append(line)
    if cur:
        entries.append(cur)
    return [{"title": e["title"], "body": "\n".join(e["body"]).strip()} for e in entries[:limit]]


def overall(phases: list[dict]) -> float:
    tw = sum(p["weight"] for p in phases) or 1.0
    return round(sum(p["pct"] * p["weight"] for p in phases) / tw, 1)


def bar(pct: float, width: int = 20) -> str:
    n = round(pct / 100 * width)
    return "█" * n + "░" * (width - n)


def write_md(phases, log, total, now) -> None:
    all_tasks = [t for p in phases for t in p["tasks"]]
    doing = [t for t in all_tasks if t["status"] == "doing"]
    blocked = [t for t in all_tasks if t["status"] == "blocked"]
    nxt = [t for t in all_tasks if t["status"] == "todo"][:5]
    L = [
        "# Progreso — Bar",
        "",
        f"_Generado automáticamente por `tools/update_progress.py` el {now}. No editar a mano._",
        "",
        f"**Avance global (ponderado): {total} %**  `{bar(total, 30)}`",
        "",
        f"Tareas: {sum(t['status']=='done' for t in all_tasks)} hechas · {len(doing)} en curso · "
        f"{len(blocked)} bloqueadas · {len(all_tasks)} en total",
        "",
        "## Fases",
        "",
        "| Fase | Nombre | Avance | Hechas / Total |",
        "|---|---|---|---|",
    ]
    for p in phases:
        L.append(f"| {p['id']} | {p['title']} | `{bar(p['pct'])}` {p['pct']} % | "
                 f"{p['counts']['done']} / {len(p['tasks'])} |")
    L += ["", "## En curso", ""] + ([f"- **{t['id']}** {t['text']}" for t in doing] or ["- (nada)"])
    L += ["", "## Bloqueadas", ""] + ([f"- **{t['id']}** {t['text']}" for t in blocked] or ["- (nada)"])
    L += ["", "## Próximas tareas", ""] + ([f"- **{t['id']}** {t['text']}" for t in nxt] or ["- (nada)"])
    L += ["", "## Últimas sesiones", ""]
    for e in log:
        L += [f"### {e['title']}", "", e["body"], ""]
    if not log:
        L.append("- (sin sesiones registradas)")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")


def write_html(phases, log, total, now) -> None:
    data = json.dumps({"phases": phases, "log": log, "total": total, "now": now,
                       "statusEs": STATUS_ES}, ensure_ascii=False).replace("</", "<\\/")
    tpl = (ROOT / "tools" / "progress_template.html").read_text(encoding="utf-8")
    OUT_HTML.write_text(tpl.replace("/*__DATA__*/null", data), encoding="utf-8")


def main() -> None:
    phases = parse_tasklist()
    log = parse_log()
    total = overall(phases)
    now = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    write_md(phases, log, total, now)
    write_html(phases, log, total, now)
    print(f"progress updated: {total} % overall, {len(phases)} phases")


if __name__ == "__main__":
    main()
