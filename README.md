# launchpad

Ein Agent-Skill für **Claude Code** und **Codex**, der ein neues Vorhaben von der ersten Idee bis zu einem startklaren Repo führt: Idee schärfen, breit recherchieren, planen, entscheiden, Bauplan schreiben, von drei unabhängigen Prüfern auditieren lassen und am Ende `BRIEF.md`, `PLAN.md`, `PROMPTS.md` und einen abhakbaren Laufzettel ins Repo legen. Danach kann ein Bau-Agent wie [100x](https://github.com/DeadInternetStudios/100x-engineer-skill) sofort loslegen.

*An agent skill (Claude Code & Codex) that takes a project from a rough idea to a ready-to-build repo. Instructions are in German.*

## Ablauf

| # | Phase | Ergebnis |
|---|---|---|
| 1 | Idee finden, je nach Reifegrad (Bauchgefühl, grobe Idee, klare Idee) | `docs/launchpad/IDEA.md` |
| 2 | Recherche über alle Achsen, nicht nur die naheliegende | `docs/launchpad/RESEARCH.md` |
| 3 | Plan mit Bausteine-Check (Agentensystem, Software, ohne Code) | `docs/launchpad/PLAN.md` |
| 4 | Entscheidungen, getrennt von Vorschlägen | Tabelle in PLAN.md |
| 5 | Bauplan: Stufen mit Toren, Skills, Stack, Modell und Effort je Schritt | `docs/launchpad/BUILDPLAN.md` + Entwürfe |
| 6 | Audit mit drei Blickwinkeln (Konsistenz, Fakten, Red Team) | Befunde eingearbeitet |
| 7 | Startrampe: Dateien, Laufzettel, Scaffold und Skills nach Freigabe | `BRIEF.md`, `PLAN.md`, `PROMPTS.md`, `LAUFZETTEL.html` |

Jede Phase endet mit einem Tor, das du bestätigst. Der Stand liegt in `docs/launchpad/STATE.md`; eine unterbrochene Sitzung macht dort weiter.

## Installation

Voraussetzung: Node.js (für `npx`). Die Befehle installieren für **Claude Code und Codex gleichzeitig** und **global**, also für alle Projekte auf diesem Rechner. Ohne `-g` landet alles nur im aktuellen Projektordner.

### 1. launchpad selbst

```bash
npx -y skills@1.10.1 add SamiKay94/launchpad -g -a claude-code -a codex -y
```

### 2. Skills, die launchpad nutzt

Alles auf einmal (kopieren und einfügen):

```bash
# core: Klären, Aufräumen, Prüfen
npx -y skills@1.10.1 add mattpocock/skills -s grill-me -s grilling -s improve-codebase-architecture -g -a claude-code -a codex -y
npx -y skills@1.10.1 add https://github.com/cursor/plugins/tree/main/cursor-team-kit -s deslop -g -a claude-code -a codex -y
npx -y skills@1.10.1 add https://github.com/cursor/plugins/tree/main/thermos -s thermos -s thermo-nuclear-review -s thermo-nuclear-code-quality-review -g -a claude-code -a codex -y
npx -y skills@1.10.1 add https://github.com/cursor/plugins/tree/main/pstack -s create-verification-skill -s maintain-verification-skill -s reframe -g -a claude-code -a codex -y
# lint: nur für JavaScript/TypeScript
npx -y skills@1.10.1 add cloudflare/oxlint-config -s migrate-oxlint-config -g -a claude-code -a codex -y
# design: Oberflächen
npx -y skills@1.10.1 add pbakaus/impeccable -s impeccable -g -a claude-code -a codex -y
npx -y skills@1.10.1 add jakubkrehel/skills -s '*' -g -a claude-code -a codex -y
npx -y skills@1.10.1 add emilkowalski/skills -s '*' -g -a claude-code -a codex -y
# ideation: Ideen finden
npx -y skills@1.10.1 add jwynia/agent-skills -s brainstorming -g -a claude-code -a codex -y
npx -y skills@1.10.1 add mthines/agent-skills -s ideate -s confidence -s critical -g -a claude-code -a codex -y
npx -y skills@1.10.1 add ysskrishna/ai-agent-skills -s lateral-thinking -g -a claude-code -a codex -y
npx -y skills@1.10.1 add b1rdmania/claude-premortem-skill -s premortem -g -a claude-code -a codex -y
# market: nur bei Vorhaben mit Kunden und Konkurrenz
npx -y skills@1.10.1 add wondelai/skills -s jobs-to-be-done -s blue-ocean-strategy -s mom-test -g -a claude-code -a codex -y
```

Oder nur bestimmte Gruppen mit dem mitgelieferten Skript (nach Schritt 1 liegt es im Skill-Ordner):

```bash
bash ~/.agents/skills/launchpad/scripts/install-skills.sh --global core design ideation
```

Gruppen: `core`, `lint`, `design`, `ideation`, `market`. Ohne `--global` installiert das Skript in den aktuellen Projektordner.

Danach Claude Code bzw. Codex neu starten. Aktualisieren: `npx -y skills@1.10.1 update -g`.

**Hinweis:** Skills laufen mit vollen Agentenrechten. Schau dir die SKILL.md fremder Skills kurz an, bevor du sie das erste Mal nutzt.

### 3. Bau-Agent (optional)

100x wird bewusst nicht über diese Befehle installiert, weil es aus einem festgelegten Release mit Prüfsumme kommt. Folge der Anleitung in [docs/install.md](https://github.com/DeadInternetStudios/100x-engineer-skill/blob/main/docs/install.md), dann `100x install` und `/100x-setup` (in Codex `$100x-setup`). launchpad funktioniert auch mit einem anderen Bau-Agenten.

## Die Skills im Überblick

| Gruppe | Skill | Wofür in launchpad | Quelle |
|---|---|---|---|
| core | grill-me, grilling | Idee und Stufen im Interview schärfen | [mattpocock/skills](https://github.com/mattpocock/skills) |
| core | improve-codebase-architecture | Struktur vor riskanten Stufen prüfen | [mattpocock/skills](https://github.com/mattpocock/skills) |
| core | reframe | Fachbegriffe und Nachbarfelder für eine vage Idee | [cursor/plugins](https://github.com/cursor/plugins) (pstack) |
| core | deslop | KI-Ballast im Code entfernen | [cursor/plugins](https://github.com/cursor/plugins) (cursor-team-kit) |
| core | thermos (+ zwei Reviews) | Sicherheit, Korrektheit und Wartbarkeit prüfen | [cursor/plugins](https://github.com/cursor/plugins) (thermos) |
| core | create-/maintain-verification-skill | Projekteigenen Prüf-Skill erzeugen und pflegen | [cursor/plugins](https://github.com/cursor/plugins) (pstack) |
| lint | migrate-oxlint-config | Strenge Lint-Regeln für JS/TS | [cloudflare/oxlint-config](https://github.com/cloudflare/oxlint-config) |
| design | impeccable | Designsprache, Kritik, Feinschliff, Audit | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) |
| design | better-interface, better-motion, … | Interface-Feinschliff | [jakubkrehel/skills](https://github.com/jakubkrehel/skills) |
| design | mobile-native, review-animations, prototype, … | Natives Gefühl auf dem Handy, Bewegung, Varianten | [emilkowalski/skills](https://github.com/emilkowalski/skills) |
| ideation | brainstorming | Ideen erweitern, aus festgefahrenem Denken ausbrechen | [jwynia/agent-skills](https://github.com/jwynia/agent-skills) |
| ideation | ideate (+ confidence, critical) | Unabhängige Ideen-Generatoren und Judges | [mthines/agent-skills](https://github.com/mthines/agent-skills) |
| ideation | lateral-thinking | Provokation und Perspektivwechsel | [ysskrishna/ai-agent-skills](https://github.com/ysskrishna/ai-agent-skills) |
| ideation | premortem | Plan als gescheitert annehmen, Gründe finden | [b1rdmania/claude-premortem-skill](https://github.com/b1rdmania/claude-premortem-skill) |
| market | jobs-to-be-done, blue-ocean-strategy, mom-test | Job hinter dem Wunsch, freier Marktraum, ehrliche Kundengespräche | [wondelai/skills](https://github.com/wondelai/skills) |

Fehlt ein Skill, arbeitet launchpad mit der beschriebenen Methode ohne ihn weiter und bietet die Installation an.

## Nutzung

In einem leeren oder neuen Projektordner:

```text
/launchpad Ich habe eine Idee: …
```

In Codex `$launchpad`. launchpad fragt nach Reifegrad, Werkzeug und Mitentscheidern und führt dann Phase für Phase durch.

## Inhalt

```text
SKILL.md                     Einstieg für den Agenten
references/                  eine Datei pro Phase, Skill-Katalog, Laufzettel-Format
assets/                      Vorlagen für Brief und Prompts, Laufzettel-Vorlage, Beispiel
scripts/build_laufzettel.py  baut aus einer JSON-Datei den Laufzettel (HTML)
scripts/install-skills.sh    installiert die Skill-Gruppen
```

Geprüft am 8. Dezember 2026: Skill-Namen in den Repos, Installation aller Gruppen mit `skills@1.10.1` für Claude Code und Codex.

## Lizenz

MIT, siehe [LICENSE](LICENSE). Die installierten Skills anderer Autoren haben ihre eigenen Lizenzen.
