---
name: launchpad
description: Führt ein neues Vorhaben von der Idee (vage bis klar) über Recherche, Plan, Entscheidungen, Bauplan und Audit bis zu einem startklaren Repo mit BRIEF.md, PROMPTS.md und abhakbarem Laufzettel, bereit für einen Bau-Agenten. Für Software, Agentensysteme und Vorhaben ohne Code. Nutze ihn bei „ich hab eine Idee für ein neues Projekt“, „neues Projekt aufsetzen“, „von null bis Repo“, „Brief und Prompts für den Bau schreiben“, „new project from an idea“, /launchpad oder $launchpad. Nicht für einzelne Features in einem bestehenden Projekt.
---

# launchpad

Baut die Startrampe: von der Idee bis zu einem Repo, in dem ein Bau-Agent (z. B. 100x) sofort loslegen kann. Den Bau selbst begleitet launchpad nicht; das übernehmen der Bau-Agent und der Laufzettel.

## Grundregeln (gelten in jeder Phase)

1. **Der Mensch entscheidet, du schlägst vor.** Entscheidungen der Person und deine Vorschläge stehen immer getrennt. Jede Zahl, Regel oder Grenze, die du einbringst, ist ein Vorschlag, bis die Person zustimmt. In Dateien steht „Vorschlag“ oder wer entschieden hat.
2. **Erst prüfen, dann in Prompts schreiben.** Jeder Skill-Name, Befehl, jede Option und Installationszeile wird gegen Repo oder Doku geprüft, bevor sie in PROMPTS.md oder den Laufzettel kommt. Nichts aus dem Gedächtnis.
3. **Alle Mitentscheider einbeziehen.** Frag früh, wer außer der Person betroffen ist (weitere Nutzer, Team, Kunden). Regeln, die sie betreffen, gelten erst mit ihrer Zustimmung; plane Runden ein, in denen sie dabei sind.
4. **Keine Zeitschätzungen** in Wochen oder Tagen, außer auf Nachfrage. Reihenfolge nach Abhängigkeit.
5. **Nichts Ungefragtes hinzufügen.** Kein Betriebs-Standardpaket (Backup, Monitoring, CI) ohne Anlass aus den Anforderungen; stell es als offene Frage.
6. **Fragen gebündelt**, höchstens drei auf einmal, mit Empfehlung; Auswahl-Fragen nutzen, wo das Werkzeug sie anbietet.
7. **Fundament zuerst.** Was alle späteren Stufen trägt (Rechte, Datentrennung, Protokoll, Kostenbremse, Datenmodell), gehört in die erste echte Baustufe.
8. **Nichts installieren, anlegen oder ausführen, das außerhalb von `docs/launchpad/` wirkt, ohne Freigabe** (Skills, Scaffold, Pakete, Konten).

## Werkzeug der Person

Kläre zu Beginn, womit gebaut wird, und halte es in STATE.md fest:
- **Aufruf von Skills:** Claude Code `/name`, Codex `$name`. Schreib alle Prompts mit dem Präfix des Werkzeugs der Person; nutzt sie beide, nimm `/` und sag es einmal dazu.
- **Bau-Agent:** 100x oder ein anderer. Ohne 100x siehe phase-5, Abschnitt „Ohne 100x“.
- **Modelle:** welche Modelle und Effort-Stufen verfügbar sind (phase-5 §4).

## Projektordner und Zustand

Frag in Phase 1 nach dem Projektordner. Er ist ab dann das Repo; alles von launchpad liegt in `docs/launchpad/`. Zu Beginn jeder Sitzung `docs/launchpad/STATE.md` lesen und dort weitermachen; am Ende jeder Phase aktualisieren. Gerüst:

```markdown
# launchpad – Stand
Phase: <1–7> · Projektordner: <Pfad> · Werkzeug: <Claude Code|Codex> (Präfix /|$) · Bau-Agent: <…>
Modell-Standards: <…>
## Entscheidungen (mit Herkunft)
## Offene Fragen
## Ergebnisse (Pfade)
```

## Phasen

Jede Phase endet mit einem Tor; erst wenn die Person es bestätigt, geht es weiter. Lies die Referenz einer Phase erst, wenn du sie beginnst.

| # | Phase | Ergebnis | Referenz |
|---|---|---|---|
| 1 | Idee finden (je nach Reifegrad) | `docs/launchpad/IDEA.md` | [phase-1-idea.md](references/phase-1-idea.md) |
| 2 | Recherche, den ganzen Ozean | `docs/launchpad/RESEARCH.md` | [phase-2-research.md](references/phase-2-research.md) |
| 3 | Plan mit Bausteine-Check | `docs/launchpad/PLAN.md` | [phase-3-plan.md](references/phase-3-plan.md) |
| 4 | Entscheidungen | Abschnitt in PLAN.md | [phase-4-decisions.md](references/phase-4-decisions.md) |
| 5 | Bauplan + Entwürfe von Brief und Prompts | `BUILDPLAN.md`, `BRIEF.draft.md`, `PROMPTS.draft.md` in docs/launchpad | [phase-5-buildplan.md](references/phase-5-buildplan.md) |
| 6 | Audit mit drei Blickwinkeln | Befunde eingearbeitet | [phase-6-audit.md](references/phase-6-audit.md) |
| 7 | Startrampe: Dateien fertig, Laufzettel, Scaffold, Skills | `BRIEF.md`, `PLAN.md`, `PROMPTS.md`, `LAUFZETTEL.html` im Wurzelordner | [phase-7-launch.md](references/phase-7-launch.md) |

Phasen dürfen bei kleinen Vorhaben knapp ausfallen, aber keine wird still übersprungen: Sag in einem Satz, warum eine Phase kurz bleibt.

**Abkürzungen:**
- Liegt schon ein Plan vor: nach `docs/launchpad/PLAN.md` übernehmen, gegen den Bausteine-Check aus Phase 3 prüfen, Lücken als offene Fragen, dann Phase 4. Fehlende IDEA.md und RESEARCH.md in STATE.md als „nicht erstellt“ vermerken.
- Nur ein Laufzettel aus fertigen Prompts gewünscht: direkt phase-7, Abschnitt Laufzettel.

**Vorhaben ohne Code:** Phase 5 wird ein Handlungsplan (Stufen und Tore bleiben, Bau-Skills, Stack und Scaffold entfallen); Phase 7 erzeugt BRIEF.md, PLAN.md, PROMPTS.md (falls Agenten mitarbeiten) und den Laufzettel.

## Werkzeuge im Skill

- **Skill-Katalog** (geprüfte Namen, Aufrufe, Quellen): [skill-catalog.md](references/skill-catalog.md)
- **Skills installieren:** `scripts/install-skills.sh <gruppen>` nach Freigabe (phase-7 §5)
- **Laufzettel:** `python3 scripts/build_laufzettel.py <json> <html>`; Format: [laufzettel-format.md](references/laufzettel-format.md)
- **Vorlagen:** [BRIEF.template.md](assets/BRIEF.template.md), [PROMPTS.template.md](assets/PROMPTS.template.md)

## Subagenten

Wo das Werkzeug Subagenten kann, nutze sie für die breite Recherche (Phase 2) und die drei Audits (Phase 6). Ohne Subagenten: dieselben Schritte nacheinander, jeweils mit frischem Blick. Prüfe Befunde von Subagenten stichprobenartig selbst, bevor du sie übernimmst.

## Abschluss

Kurz: was im Repo liegt, der erste Schritt im Laufzettel, offene Fragen. Keine Wiederholung der Inhalte.
