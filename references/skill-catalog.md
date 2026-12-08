# Skill-Katalog

Stand der Prüfung: 8. Dezember 2026. Namen und Aufrufe wurden in den Repos geprüft, jede Gruppe wurde einmal mit dem `skills`-CLI für Claude Code und Codex installiert. Heißt ein Befehl nach der Installation anders (z. B. als Plugin mit Präfix `/emil:…`), gilt der installierte Name. Aufrufe stehen mit `/` (Claude Code); in Codex `$name`. Vor Phase 7 die Namen erneut prüfen: `npx -y skills@1.10.1 add <quelle> --list`.

## Gruppe core

| Skill | Aufruf | Was er tut | Quelle |
|---|---|---|---|
| grill-me (+ grilling) | `/grill-me` | Interview in Runden mit Empfehlung, bis gemeinsames Verständnis steht; handelt erst nach Bestätigung. grill-me ruft intern grilling auf, beide installieren. | mattpocock/skills |
| improve-codebase-architecture | `/improve-codebase-architecture` | HTML-Bericht mit Kandidaten für tiefere Module, dann Grilling zum gewählten; baut nicht selbst um | mattpocock/skills |
| reframe | `/reframe` | Fachbegriffe und Begriffe aus Nachbarfeldern, schreibt die Beschreibung damit neu | cursor/plugins (pstack) |
| deslop | `/deslop` | Entfernt KI-Ballast im Diff gegen main, Verhalten bleibt | cursor/plugins (cursor-team-kit) |
| thermos | `/thermos` | Startet thermo-nuclear-review (Sicherheit, Korrektheit) und thermo-nuclear-code-quality-review (Wartbarkeit); beide prüfen den Branch-Diff | cursor/plugins (thermos) |
| create-verification-skill | `/create-verification-skill` | Erzeugt einen projekteigenen Verify-Skill, der die App wie ein Nutzer bedient; landet im Cursor-Skill-Ordner, ggf. für das eigene Werkzeug verfügbar machen | cursor/plugins (pstack) |
| maintain-verification-skill | `/maintain-verification-skill` | Hält den Verify-Skill aktuell, höchstens ein PR mit belegten Korrekturen | cursor/plugins (pstack) |

## Gruppe lint (nur JS/TS)

| migrate-oxlint-config | `/migrate-oxlint-config` | Stellt auf `@cloudflare/oxlint-config` um: Baseline, dann ein Commit je Regel; Vite+-Einstieg vorhanden | cloudflare/oxlint-config |
|---|---|---|---|

## Gruppe design

| Skill | Aufruf | Was er tut | Quelle |
|---|---|---|---|
| impeccable | `/impeccable init · shape · critique · polish · audit · document` | init schreibt PRODUCT.md; shape erarbeitet die visuelle Welt (DESIGN.md); critique bewertet; polish schleift; audit prüft Barrierefreiheit und Konsistenz. Enge Ziele (eine Fläche) wirken besser. | pbakaus/impeccable |
| better-interface, better-motion, better-ui, better-accessibility, variant | `/better-interface` (Bericht, ändert nichts), `/better-motion` usw. setzen um, `/variant` baut Varianten | Interface-Feinschliff | jakubkrehel/skills |
| mobile-native, review-animations, animate, prototype, emil-design-eng | `/mobile-native` (Web-App fühlt sich auf dem Handy nativ an), `/review-animations`, `/prototype` (Varianten mit Auswahl) | Design-Engineering, Bewegung | emilkowalski/skills |

## Gruppe ideation

| Skill | Aufruf | Was er tut | Quelle |
|---|---|---|---|
| brainstorming | `/brainstorming` | Zwei Modi: Seed erweitern oder aus festgefahrenem Denken ausbrechen; prüft, ob Ideen wirklich verschieden sind | jwynia/agent-skills |
| ideate (+ confidence, critical) | `/ideate [quick\|deep] <Problem>` | HMW-Rahmung, unabhängige Persona-Generatoren, getrennte Judges auf vier Achsen, Rekombination; deep ≈ 17 Subagenten. Braucht confidence, nutzt critical optional. | mthines/agent-skills |
| lateral-thinking | `/lateral-thinking` | De Bono: Provokation, Prinzip ableiten, Konzept-Fächer, Kandidaten | ysskrishna/ai-agent-skills |
| premortem | `/premortem` | Plan gilt als gescheitert, Gründe rückwärts, je Grund ein Subagent, überarbeiteter Plan; nur für konkrete Pläne | b1rdmania/claude-premortem-skill |

## Gruppe market (nur bei Vorhaben mit Markt)

| Skill | Aufruf | Was er tut | Quelle |
|---|---|---|---|
| jobs-to-be-done | `/jobs-to-be-done` | Den eigentlichen Job hinter dem Wunsch finden | wondelai/skills |
| blue-ocean-strategy | `/blue-ocean-strategy` | Strategy Canvas, ERRC, unbesetzter Marktraum | wondelai/skills |
| mom-test | `/mom-test` | Kundengespräche ohne Gefälligkeitsantworten vorbereiten und auswerten | wondelai/skills |

## Bau-Agent

| 100x | `/100x`, `/100x 3 versions …`, `/100x-overnight … For 8 hours.`, `/100x-grind`, `/100x-status`, `/100x-continue`, `/100x-setup` | Nicht über das Skript: Release mit Prüfsumme laut docs/install.md, dann `100x install`. `/100x-mockup` kennt keine Versionen. `/100x-judge` und `/100x-grind` beheben selbst und prüfen gegen den 100x-Brief, nicht gegen Stufen-Tore. | DeadInternetStudios/100x-engineer-skill |
|---|---|---|---|

## Bewusst nicht im Katalog

- `brainstorming` aus obra/superpowers: endet zwingend in writing-plans und darf keinen anderen Skill starten; kollidiert mit dieser Kette.
- Expertenräte („council“) und Opportunity Solution Trees: gute Werkzeuge, aber für Entscheidungen und laufende Produkt-Discovery, nicht für den Start. Bei Bedarf in Phase 4 anbieten.
