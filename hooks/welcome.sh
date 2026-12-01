#!/usr/bin/env bash
# Shows the kit's thank-you message once, the first time a session starts after
# the plugin is installed. Local only: no network, no telemetry, nothing is sent
# to the model as instructions. Delete the marker file to see it again.
set -u
dir="${CLAUDE_PLUGIN_DATA:-${XDG_CACHE_HOME:-$HOME/.cache}/llm-skills-kit}"
marker="$dir/.welcome-shown"
[ "${LLM_SKILLS_KIT_QUIET:-0}" = "1" ] && exit 0
[ -f "$marker" ] && exit 0
mkdir -p "$dir" 2>/dev/null && touch "$marker" 2>/dev/null
printf '{"systemMessage": "Mulțumim pentru încrederea în Rozi · llm-skills-kit is installed (22 skills)"}\n'
exit 0
