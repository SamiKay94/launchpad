#!/usr/bin/env python3
"""Baut aus einer laufzettel.json eine einzelne LAUFZETTEL.html.
Aufruf: python3 build_laufzettel.py <laufzettel.json> <ziel.html>
Format: references/laufzettel-format.md"""
import json, sys, html
from pathlib import Path


def fail(msg):
    sys.exit(f"Fehler: {msg}")


def check_model(m, where):
    if m is None:
        return
    if isinstance(m, list) and len(m) >= 2 and all(isinstance(v, str) for v in m):
        return
    if isinstance(m, dict) and m.get("x") in ("h", "vh"):
        return
    fail(f"{where}: 'model' muss [Modell, Effort, Grund] (Strings) oder {{\"x\": \"h\"|\"vh\"}} sein")


def check_branch(b, where):
    if not isinstance(b, dict) or not isinstance(b.get("title"), str) or not b["title"]:
        fail(f"{where}: Abzweigung braucht 'title'")
    if "prompts" in b and not (isinstance(b["prompts"], list) and all(isinstance(p, str) for p in b["prompts"])):
        fail(f"{where}: 'prompts' muss eine Liste von Strings sein")
    check_model(b.get("model"), where)


def validate(d):
    if not isinstance(d, dict):
        fail("Wurzel muss ein Objekt sein")
    if not isinstance(d.get("title"), str) or not d["title"]:
        fail("'title' fehlt")
    if d.get("invokePrefix", "/") not in ("/", "$"):
        fail("'invokePrefix' muss \"/\" oder \"$\" sein")
    stages = d.get("stages")
    if not isinstance(stages, list) or not stages:
        fail("'stages' fehlt oder ist leer")
    choices = d.get("choices", {}) or {}
    check_model(d.get("feedbackModel"), "feedbackModel")
    ids = set()

    def new_id(v, where):
        if not isinstance(v, str) or not v:
            fail(f"{where}: 'id' muss ein nicht leerer String sein")
        if v in ids:
            fail(f"doppelte id '{v}'")
        ids.add(v)

    def step(s, where):
        if not isinstance(s, dict):
            fail(f"{where}: Schritt ist kein Objekt")
        new_id(s.get("id"), where)
        if not isinstance(s.get("title"), str) or not s["title"]:
            fail(f"{where}: 'title' fehlt")
        if "run" in s and not (isinstance(s["run"], dict) and isinstance(s["run"].get("body"), str) and s["run"]["body"]):
            fail(f"{s['id']}: run.body fehlt")
        if "run" in s and s["run"].get("default", "day") not in ("day", "night"):
            fail(f"{s['id']}: run.default muss \"day\" oder \"night\" sein")
        if s.get("choice") and s["choice"] not in choices:
            fail(f"{s['id']}: choice '{s['choice']}' nicht in 'choices'")
        check_model(s.get("model"), s["id"])
        for k, b in enumerate(s.get("branches", []) or []):
            check_branch(b, f"{s['id']}.branches[{k}]")

    for i, st in enumerate(stages):
        w = f"stages[{i}]"
        if not isinstance(st, dict):
            fail(f"{w}: Stufe ist kein Objekt")
        new_id(st.get("id"), w)
        if not isinstance(st.get("name"), str) or not st["name"]:
            fail(f"{w}: 'name' fehlt")
        for j, s in enumerate(st.get("steps", []) or []):
            step(s, f"{w}.steps[{j}]")
        if st.get("after"):
            step(st["after"], f"{w}.after")
        if st.get("gateNo"):
            check_branch(st["gateNo"], f"{w}.gateNo")
        if st.get("choiceHint") and st["choiceHint"] not in choices:
            fail(f"{w}: choiceHint '{st['choiceHint']}' unbekannt")
    return len(ids)


def main():
    if len(sys.argv) != 3:
        fail("Aufruf: build_laufzettel.py <laufzettel.json> <ziel.html>")
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    try:
        data = json.loads(src.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"Datei nicht gefunden: {src}")
    except json.JSONDecodeError as e:
        fail(f"{src} ist kein gültiges JSON (Zeile {e.lineno}, Spalte {e.colno}: {e.msg})")
    n = validate(data)
    tpl = (Path(__file__).resolve().parent.parent / "assets" / "laufzettel.template.html").read_text(encoding="utf-8")
    payload = json.dumps(data, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    out = tpl.replace("/*__DATA__*/null", payload, 1).replace("__TITLE__", html.escape(data["title"]), 1)
    dst.write_text(out, encoding="utf-8")
    print(f"OK: {dst} ({n} Einträge mit id, {len(data['stages'])} Stufen)")


if __name__ == "__main__":
    main()
