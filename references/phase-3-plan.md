# Phase 3: Plan

Ziel: `docs/launchpad/PLAN.md`. Ein Leser, der den Chat nie gesehen hat, versteht danach, was gebaut wird, für wen, wie es sich im Alltag anfühlt und welche Grenzen gelten.

## Inhalt

1. **Kurzfassung** in wenigen Sätzen.
2. **Ausgangslage und Annahmen**, ausdrücklich als Annahmen markiert.
3. **Bausteine-Check** (unten), als Tabelle: Baustein · abgedeckt in Recherche? · wie im Plan umgesetzt. Dazu: was in keinem Modell vorkommt, aber für dieses Vorhaben zentral ist.
4. **Zielbild**: Architektur oder Ablauf, wo sinnvoll als Diagramm (Mermaid).
5. **Rollen** (Menschen, Agenten, Komponenten) mit Zuständigkeit und Rechten.
6. **Oberflächen / Kontaktpunkte**: wie Menschen damit im Alltag leben.
7. **Neue Ideen über die Recherche hinaus**: was das Vorhaben anders als die Vorbilder macht.
8. **Grenzen und Risiken**: Rechte, Privatsphäre, Kosten, was technisch erzwungen werden muss.
9. **Offene Fragen** für Phase 4.

## Bausteine-Checklisten

Wähle die Liste nach Projekttyp; mehrere sind möglich.

**Agentensystem**
1. Identity (System-Prompt, Rolle, Leitplanken; schlank, als Index)
2. Skills (Abläufe als Module, Progressive Disclosure)
3. Knowledge Base (eigenes Wissen, Suche/RAG)
4. Memory (kurz und lang, Bestätigung, Vergessen)
5. Tools (Aktionen über APIs, MCP)
6. Schedule (zeit- und ereignisgesteuert)
7. Guardrails (deterministische Regeln außerhalb des Modells, Freigaben)
Häufig vergessen: Oberflächen als eigener Baustein · mehrere Auftraggeber · Beobachtbarkeit und Undo · Aufmerksamkeitsbudget · Kosten und Evaluation · Betrieb, wenn kein Modell erreichbar ist.

**Software allgemein**
Nutzer und Kernaufgabe · Datenmodell · Oberflächen und Zustände (leer, Fehler, laden) · Auth und Rechte · Integrationen · Hintergrundjobs · Datenschutz · Betrieb und Kosten · Offline/Ausfall · Barrierefreiheit.

**Vorhaben ohne Code**
Ziel und Erfolg in Worten der Person · Beteiligte und Rollen · Ressourcen · Abhängigkeiten · Risiken · Entscheidungspunkte · Kommunikation · Abschluss.

## Stil

Kurze Sätze, Tabellen für Vergleiche, keine Floskeln, keine „nicht X, sondern Y“-Ketten. Vorschläge als Vorschläge kennzeichnen.

## Tor

Die Person hat PLAN.md gelesen und will weiter zu den Entscheidungen.
