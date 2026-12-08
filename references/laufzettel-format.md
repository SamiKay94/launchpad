# Laufzettel-Format

`build_laufzettel.py` liest eine JSON-Datei und erzeugt eine einzelne HTML-Datei (einzige externe Quelle: Google Fonts, mit Systemschrift als Fallback). Alle Texte sind reiner Text, kein HTML.

Vollständiges Beispiel: [assets/examples/beispiel-laufzettel.json](../assets/examples/beispiel-laufzettel.json) (65 Einträge, 8 Stufen, mit Auswahl, Toren, Umschaltern).

## Wurzel

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `title` | ja | Titel der Seite |
| `storageKey` | empfohlen | Schlüssel für den Browser-Speicher, **eindeutig pro Projekt** (lokale Dateien teilen sich oft einen Speicher) |
| `invokePrefix` | nein | `"/"` (Claude Code, Standard) oder `"$"` (Codex); gilt für die 100x-Umschalter. Prompts selbst mit dem passenden Präfix schreiben. |
| `lead`, `footer` | nein | Einleitung, Fußzeile |
| `defaults100x` | nur bei 100x | `{ "builder": "…", "judge": { "h": "…", "vh": "…" } }` |
| `feedbackPrompt` | empfohlen | Rückkanal-Prompt bei „Tor noch nicht“; `{N}` wird durch die Notizen ersetzt |
| `feedbackModel` | nein | Modellangabe für den Rückkanal |
| `choices` | nein | `{ "<key>": { "options": { "<wert>": ["Titel", "Text"] }, "hints": { "<wert>": "…" }, "missingHint": "…" } }` |
| `legend` | nein | Liste von `[Begriff, Erklärung]` für den aufklappbaren Kasten „Modelle und Effort“ |
| `stages` | ja | Liste der Stufen |

## Stufe

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `id`, `name` | ja | eindeutige id (String), Name |
| `num`, `who`, `goal` | nein | Nummer, wer daran sitzt, Ziel in einem Satz |
| `choiceHint` | nein | Schlüssel aus `choices`; zeigt den Hinweis zur getroffenen Auswahl |
| `steps` | ja | Liste der Schritte |
| `gate` | nein | Tor-Text; erzeugt „erreicht / noch nicht“ und bei „noch nicht“ das Rückkanal-Feld |
| `gateNo` | nein | zusätzliche Abzweigung bei „noch nicht“ |
| `after` | nein | Schritt nach dem Tor (z. B. Zweig zusammenführen) |

## Schritt

| Feld | Pflicht | Bedeutung |
|---|---|---|
| `id`, `title` | ja | id (String, eindeutig über den ganzen Laufzettel; beim Überarbeiten beibehalten, sonst gehen Häkchen verloren), Titel |
| `kind` | nein | Etikett: Prompt, Handgriff, Abschluss, Entscheidung … |
| `prompt` | nein | kopierbarer Text |
| `run` | nein, nur 100x | statt `prompt`: `{ "body": "…ohne Befehl…", "default": "day"` oder `"night", "hours": 8 }`; erzeugt den Umschalter Jetzt/Über Nacht |
| `model` | nein | `["Modell", "Effort", "Begründung"]` oder für 100x `{ "x": "h"` oder `"vh", "why": "…" }` |
| `note`, `list` | nein | Hinweis, Aufzählung (Strings) |
| `choice` | nein | Schlüssel aus `choices`; der Schritt wird zur Auswahl und gilt als erledigt, sobald gewählt |
| `branches` | nein | Abzweigungen: `{ "title": "…", "text": "…", "prompts": ["…"], "model": … }` |

## Kurzes Beispiel

```json
{
  "title": "Vereinsplaner: Laufzettel",
  "storageKey": "vereinsplaner",
  "invokePrefix": "/",
  "feedbackPrompt": "Hier sind unsere Beobachtungen: {N}. Ordne sie ein und behebe die Fehler dieser Stufe.",
  "stages": [
    { "id": "s2", "num": "2", "name": "Kern", "steps": [
      { "id": "s2-1", "kind": "Prompt", "title": "Umfang klären", "prompt": "/grill-me Lies BRIEF.md und PLAN.md …", "model": ["Opus", "high", "Legt das Fundament fest."] },
      { "id": "s2-2", "kind": "Prompt", "title": "Kern bauen", "run": { "body": "Baue die Stufe Kern laut PLAN.md. Halte die Regeln für den Bau aus BRIEF.md ein.", "default": "day" }, "model": { "x": "vh", "why": "Fundament." } }
    ], "gate": "Im Alltag genutzt, Kernaussagen stimmen." }
  ]
}
```

Der Fortschritt zählt alle Schritte, Tore (erreicht) und Auswahlen (gewählt). Der Stand liegt im Browser; „Stand exportieren/importieren“ trägt ihn auf andere Geräte.
