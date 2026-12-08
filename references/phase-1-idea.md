# Phase 1: Idee finden

Ziel: eine geschärfte Idee in `docs/launchpad/IDEA.md` – Problem, für wen, warum jetzt, was Erfolg heißt, wer mitentscheidet, was ausdrücklich nicht dazugehört.

## 0. Rahmen

Frag nach dem Projektordner (er wird das Repo), dem Werkzeug (Claude Code `/` oder Codex `$`) und den Mitentscheidern. Leg `docs/launchpad/STATE.md` an.

## 1. Reifegrad klären

Frag die Person (eine Auswahl-Frage):

| Reifegrad | Woran man ihn erkennt | Weg |
|---|---|---|
| **Bauchgefühl** | „irgendwas mit…“, ein Ärgernis ohne Lösung | A |
| **Grobe Idee** | eine Richtung, aber viele Varianten denkbar | B |
| **Klare Idee** | Lösung steht, Details offen | C |

Zusatzfrage, wenn passend: Hat das Vorhaben einen Markt (Kunden, Konkurrenz, Preis)? Dann Weg M zusätzlich.

## 2. Wege

Die Skills unten stehen im Katalog. Die Aufrufe sind mit `/` geschrieben; in Codex `$`. Fehlt einer, biete die Installation nach Freigabe an (`scripts/install-skills.sh core ideation`, bei Weg M zusätzlich `market`; danach ggf. das Werkzeug neu starten) oder arbeite mit der beschriebenen Methode ohne Skill.

**A – Bauchgefühl**
1. `/reframe`: Fachbegriffe und Nachbarfelder für das, was die Person meint; macht aus einem Ärgernis ein benennbares Problem.
2. Divergieren: `/brainstorming` (jwynia, Modus Seed oder Stuck) oder `/ideate deep <Problem>` (mthines; mehrere unabhängige Generatoren, getrennte Judges; teuer, ~17 Subagenten).
3. Hängt es fest: `/lateral-thinking`.
4. Auswahl: Kriterien zuerst benennen und von der Person bestätigen lassen, dann auswählen. Immer eine mutige Idee als Joker behalten.
5. `/grill-me` auf die gewählte Richtung.

**B – Grobe Idee**
1. Divergieren: `/ideate quick <Problem>` oder `/brainstorming`.
2. Auswahl wie oben.
3. `/grill-me`.

**C – Klare Idee**
1. `/grill-me`.
2. `/premortem` auf die geschärfte Idee (wirkt nur bei einem konkreten Plan, nicht bei einer vagen Idee).

**M – Markt (zusätzlich)**
- `/jobs-to-be-done` für den eigentlichen Job hinter dem Wunsch.
- `/blue-ocean-strategy`, wenn der Markt voll wirkt.
- `/mom-test`, um Gespräche mit echten Nutzern vorzubereiten. Erinnere daran, dass nur echte Gespräche validieren, keine Simulation.

## 3. Gegen Einheitsbrei (auch ohne Skill)

Modelle liefern ohne Gegenmaßnahme typische Ideen. Wenn du selbst Ideen erzeugst:
- Fordere dich auf, mehrere Antworten mit geschätzter Wahrscheinlichkeit zu erzeugen, und nimm auch die unwahrscheinlichen ernst (Verbalized Sampling).
- Trenne Erzeugen und Bewerten strikt; bewerte nie in derselben Runde.
- Prüfe: Würden drei Leute unabhängig dieselbe Liste schreiben? Dann ist noch nicht divergiert.

## 4. Tor

IDEA.md liegt vor, die Person sagt: „Das ist die Idee.“ Mitentscheider sind benannt, und es ist klar, ob sie in späteren Runden dabei sind.
