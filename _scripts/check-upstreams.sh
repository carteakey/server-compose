#!/usr/bin/env bash
# check-upstreams.sh — flag catalog entries whose upstream GitHub repo is
# archived, missing/renamed, or has had no pushes for STALE_DAYS.
#
# Scans README.md and services.yaml for github.com/<owner>/<repo> references.
# Prints a Markdown report to stdout; exits 1 if anything was flagged.
#
# Requires: gh (authenticated, or GH_TOKEN set), jq.
# Usage: _scripts/check-upstreams.sh [--stale-days N]
set -euo pipefail

STALE_DAYS=365
[[ "${1:-}" == "--stale-days" ]] && STALE_DAYS="$2"

cd "$(dirname "$0")/.."

repos=$( {
  grep -oE 'github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' README.md | sed 's#github.com/##'
  awk '/^\s*repo:/ {print $2}' services.yaml
} | sed -E 's/\.git$//; s/[).,]+$//' | sort -fu )

cutoff=$(( $(date +%s) - STALE_DAYS * 86400 ))
to_epoch() { date -d "$1" +%s 2>/dev/null || date -j -f '%Y-%m-%dT%H:%M:%SZ' "$1" +%s; }

flagged=0
rows=""
for r in $repos; do
  if ! info=$(gh api "repos/$r" --jq '[.full_name, .archived, .pushed_at] | @tsv' 2>/dev/null); then
    rows+="| \`$r\` | not found (deleted, private or renamed) | — |"$'\n'; flagged=$((flagged+1)); continue
  fi
  IFS=$'\t' read -r name archived pushed <<<"$info"
  note=""
  [[ "$(tr A-Z a-z <<<"$name")" != "$(tr A-Z a-z <<<"$r")" ]] && note="renamed → \`$name\`"
  if [[ "$archived" == "true" ]]; then
    note="${note:+$note; }**archived**"
  elif (( $(to_epoch "$pushed") < cutoff )); then
    note="${note:+$note; }no pushes in ${STALE_DAYS}+ days"
  fi
  if [[ -n "$note" ]]; then
    rows+="| \`$r\` | $note | ${pushed:0:10} |"$'\n'; flagged=$((flagged+1))
  fi
done

echo "## Upstream health report ($(date -u +%Y-%m-%d))"
echo
if (( flagged == 0 )); then
  echo "All $(wc -w <<<"$repos" | tr -d ' ') upstream repos look healthy."
  exit 0
fi
echo "$flagged of $(wc -w <<<"$repos" | tr -d ' ') upstream repos need attention:"
echo
echo "| Repo | Problem | Last push |"
echo "|---|---|---|"
printf '%s' "$rows"
echo
echo "Fix: update the README row / compose image to the successor project, or move the service to \`archive/\`."
exit 1
