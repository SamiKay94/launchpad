# <Projektname> – Prompts von 0 bis 1.0

Pro Agenten-Lauf ein Prompt, in dieser Reihenfolge. Aufrufe mit `/` (Claude Code) bzw. `$` (Codex). Bei Prompts mit „wir“ sitzen alle Mitentscheider davor. Befehlsnamen geprüft am <Datum>; heißt ein Befehl nach der Installation anders, gilt der installierte Name. Interaktiv abhaken: LAUFZETTEL.html.

## Vorbereitung (einmalig, ohne Prompt)

Falls launchpad das nicht schon erledigt hat:
1. Repo und Stack anlegen (siehe docs/launchpad/BUILDPLAN.md).
2. Bau-Agent installieren und einrichten.
3. Skills installieren.
4. BRIEF.md und PLAN.md im Wurzelordner prüfen.

## Nach jedem Tor

```text
Hier sind unsere Beobachtungen aus dem Alltag: [NOTIZEN]. Ordne jede ein: Fehler, Wunsch oder gehört nach 1.0. Trag sie in PLAN.md ein und behebe die Fehler dieser Stufe. Wünsche setzt du erst um, wenn alle zugestimmt haben.
```

## Abschluss jeder Baustufe

```text
/deslop
```

```text
/thermos Prüfe diesen Zweig auf Sicherheit, Korrektheit und Wartbarkeit. Achte besonders auf <die heiklen Stellen dieses Projekts>.
```

```text
/maintain-verification-skill
```

```text
Prüfe den Stand gegen BRIEF.md und den Abschnitt dieser Stufe in PLAN.md. Das Tor prüfen wir selbst. Liste nur auf, was technisch noch fehlt, damit wir es erreichen können, und belege jeden Punkt.
```

## Stufe 0: Grundlagen-Runde

```text
/grill-me Lies BRIEF.md. Wir sitzen zu <zweit/dritt> davor. Kläre jeden Punkt unter „Noch offen“. Eine Regel gilt erst, wenn alle zugestimmt haben. Sind wir uns uneinig, frag nach und entscheide nicht. Schreib das Ergebnis erst nach unserer Bestätigung in VERFASSUNG.md, mit Vermerk, wer zugestimmt hat, und übertrag die Entscheidungen in BRIEF.md.
```

Tor: Alle haben zugestimmt.

## Stufe 1: Prototyp

<init/shape → Varianten → getrennt anschauen → critique ohne Empfehlung → Wahl in PLAN.md>

## Stufe 2: Kern

Neuer Zweig. <grill-me zum Umfang → Lint → Bau mit „Fundament zuerst“ → Verify-Skill nur mit Testpersonen → Abschluss → erreichbar machen nach Freigabe mit Kostenangabe>

## Stufe 3: Alpha · Stufe 4: Beta · Stufe 5: RC · Stufe 6: 1.0

<je: neuer Zweig → grill-me (mit allen, wo Regeln betroffen) → Bau-Lauf mit „Halte die Regeln für den Bau aus BRIEF.md ein.“ → Feinschliff/Prüfung → Abschluss → Tor>
