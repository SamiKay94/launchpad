#!/usr/bin/env bash
# Installiert die Skills aus dem launchpad-Katalog projektlokal für Claude Code und Codex.
# Aufruf im Projektordner:  bash install-skills.sh core lint design ideation market
# Für alle Projekte auf diesem Rechner: --global voranstellen, z. B. bash install-skills.sh --global core design
# Ohne Gruppen: core design
# Gruppen:
#   core      grill-me, grilling, improve-codebase-architecture, reframe, deslop, thermos (+2 Reviews),
#             create-verification-skill, maintain-verification-skill
#   lint      migrate-oxlint-config (nur JS/TS)
#   design    impeccable, jakubkrehel/skills (alle), emilkowalski/skills (alle)
#   ideation  brainstorming, ideate (+confidence, critical), lateral-thinking, premortem
#   market    jobs-to-be-done, blue-ocean-strategy, mom-test
# 100x wird hier bewusst NICHT installiert (Release mit Prüfsumme, siehe 100x docs/install.md).
set -u
scope=(); groups=()
for a in "$@"; do if [ "$a" = "--global" ] || [ "$a" = "-g" ]; then scope=(-g); else groups+=("$a"); fi; done
[ ${#groups[@]} -eq 0 ] && groups=(core design)
fail=0
SKILLS_CLI="skills@1.10.1"   # geprüfte Version; bei Bedarf bewusst anheben
add() { echo "→ $*"; local out; if ! out=$(npx -y "$SKILLS_CLI" add "$@" ${scope[@]+"${scope[@]}"} -a claude-code -a codex -y 2>&1); then echo "  FEHLER bei: $*"; echo "$out" | tail -15; fail=1; fi; }
for g in "${groups[@]}"; do
  case "$g" in
    core)
      add mattpocock/skills -s grill-me -s grilling -s improve-codebase-architecture
      add https://github.com/cursor/plugins/tree/main/cursor-team-kit -s deslop
      add https://github.com/cursor/plugins/tree/main/thermos -s thermos -s thermo-nuclear-review -s thermo-nuclear-code-quality-review
      add https://github.com/cursor/plugins/tree/main/pstack -s create-verification-skill -s maintain-verification-skill -s reframe ;;
    lint)
      add cloudflare/oxlint-config -s migrate-oxlint-config ;;
    design)
      add pbakaus/impeccable -s impeccable
      add jakubkrehel/skills -s '*'
      add emilkowalski/skills -s '*' ;;
    ideation)
      add jwynia/agent-skills -s brainstorming
      add mthines/agent-skills -s ideate -s confidence -s critical
      add ysskrishna/ai-agent-skills -s lateral-thinking
      add b1rdmania/claude-premortem-skill -s premortem ;;
    market)
      add wondelai/skills -s jobs-to-be-done -s blue-ocean-strategy -s mom-test ;;
    *) echo "Unbekannte Gruppe: $g"; fail=1 ;;
  esac
done
echo; dir=.agents/skills; [ ${#scope[@]} -gt 0 ] && dir="$HOME/.agents/skills"
[ -d "$dir" ] && { echo "Installiert in $dir:"; ls "$dir" | tr '\n' ' '; echo; }
[ $fail -eq 0 ] && echo "Fertig. Skills laufen mit vollen Agentenrechten: vor dem ersten Lauf kurz ansehen." || { echo "Mit Fehlern beendet."; exit 1; }
