# Phase 6: Audit mit drei Blickwinkeln

Ziel: Fehler finden, bevor ein Bau-Agent ihnen folgt. Drei unabhängige Prüfer, je ein Blickwinkel, parallel als Subagenten, wenn möglich. Jeder ändert nichts, sondern liefert eine priorisierte Liste (kritisch / wichtig / klein, höchstens 25 Punkte): Fundstelle mit kurzem Zitat, Problem in einem Satz, konkreter Fix, gesichert oder Vermutung.

Gib jedem Prüfer: Pfade zu IDEA.md, RESEARCH.md, PLAN.md, BUILDPLAN.md und `docs/launchpad/BRIEF.draft.md` und `PROMPTS.draft.md` (am Ende von Phase 5 geschrieben); die Entscheidungen der Person wörtlich; seinen Auftrag unten.

## Prüfer 1: Konsistenz und Vollständigkeit

- Widersprüche zwischen Plan, Bauplan, Entscheidungen, Brief und Prompts (wer nutzt wann, Tore, Zahlen, alte Reste wie verworfene Kanäle).
- Lücken: Was braucht der Bau, das nirgends steht (Konten, Zugänge, Erreichbarkeit, Einladungen, Dateien, auf die Prompts verweisen)?
- Bausteine aus Phase 3: im Bauplan und in den Prompts wiederzufinden, nicht nur im Plan?
- Vorschläge, die wie Beschlüsse dastehen; Zeitschätzungen; ungefragte Zusätze; Text-Tics.
- Stimmt die Stufenleiter fachlich?

## Prüfer 2: Fakten, Werkzeuge, Stack

- Jeder Skill-Name, Slash-Befehl, jede Option, jede Installationszeile: existiert so, tut das Beschriebene? Im Repo prüfen (klonen, SKILL.md lesen), nicht auf Registry-Seiten verlassen.
- Stack-Aussagen gegen Doku (Context7, Herstellerdoku), Kombinierbarkeit (z. B. better-fullstack-Regeln), Kosten.
- Stack-Urteil: Schlägt eine Alternative die Wahl an den harten Anforderungen?
- Ergebnis zusätzlich als Tabelle: Skill → korrekter Aufruf → was er tut → Quelle.

## Prüfer 3: Durchspielen und Red Team

- Die Prompts als kalter Agent durchgehen, der nur Repo, BRIEF.md und PLAN.md kennt: Fehlt ein Schritt, ohne den ein späterer scheitert? Kommt das Fundament zu spät? Ist jeder Prompt eindeutig, nicht vorgekaut, frei von versteckter Technik?
- Wo könnte ein Bau-Agent Schaden anrichten (echte Nachrichten, Käufe, fremde Daten, Secrets, live schalten)? Fehlen Regeln für den Bau?
- Mitentscheider: kommen sie im Bau vor, entscheiden sie mit, was würde ihre Akzeptanz kippen?
- Gibt es einen Rückweg von Beobachtungen im Alltag zurück in den Bau?

## Danach

1. Prüfe die wichtigsten Befunde stichprobenartig selbst (z. B. im geklonten Repo nachschlagen).
2. Arbeite gesicherte Befunde ein. Befunde, die eine Entscheidung der Person berühren, als Frage an sie.
3. Sag der Person in wenigen Zeilen, was die Audits gefunden haben und was sich geändert hat.

## Tor

Keine kritischen Befunde offen; die Person hat die Änderungen gesehen.
