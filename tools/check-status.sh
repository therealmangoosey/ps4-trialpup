#!/usr/bin/env bash
#
# check-status.sh — scan public PS4 scene feeds for 13.02 jailbreak news.
#
# Run from anywhere:  bash tools/check-status.sh
# Exit code 0 always; individual feeds failing to load is not an error.
#
set -u

PATTERN='13\.02|13\.2[0-9]|kernel exploit|poops|vueafterfree|bd-j'

FEEDS=(
  "ONE Jailbreak|https://onejailbreak.com/feed/"
  "Wololo|https://wololo.net/feed/"
  "PSX-Place forum|https://www.psx-place.com/forums/-/index.rss"
  "ConsoleMods wiki (recent changes)|https://consolemods.org/w/api.php?action=feedrecentchanges&feedformat=rss"
)

GREP=$(command -v grep) || GREP=""
NOW=$(date -u +"%Y-%m-%d %H:%M UTC")

echo "=============================================================="
echo " PS4 13.02 jailbreak — scene status check"
echo " $NOW"
echo " Baseline (2026-08-30): no public chain for 13.02;"
echo " public kernel exploits top out at 13.00."
echo "=============================================================="
echo

TOTAL=0
REACHED=0
for entry in "${FEEDS[@]}"; do
  name="${entry%%|*}"
  url="${entry#*|}"
  echo "--- $name"
  xml=$(curl --silent --location --max-time 20 "$url" 2>/dev/null) || xml=""
  if [ -z "$xml" ]; then
    echo "    (feed unreachable from this machine)"
    echo
    continue
  fi
  REACHED=$((REACHED + 1))
  hits=$(printf '%s' "$xml" \
    | tr '\n' ' ' \
    | grep -oiE '<title>[^<]*</title>' \
    | grep -iE "$PATTERN" \
    | head -n 8)
  if [ -n "$hits" ]; then
    count=$(printf '%s\n' "$hits" | wc -l | tr -d ' ')
    TOTAL=$((TOTAL + count))
    printf '%s\n' "$hits" | sed -e 's/<[^>]*>//g' -e 's/^/    /'
  else
    echo "    (no matching headlines in the latest items)"
  fi
  echo
done

if [ "$REACHED" -eq 0 ]; then
  echo ">>> Could not reach ANY feed — check this machine's internet connection."
  echo ">>> This is not a scene status result."
elif [ "$TOTAL" -gt 0 ]; then
  echo ">>> $TOTAL matching headline(s) found. Read them in full before acting —"
  echo ">>> a userland release is NOT a jailbreak; you need userland + kernel."
else
  echo ">>> No matching headlines in $REACHED/$REACHED feeds. Nothing has changed:"
  echo ">>> 13.02 is still not jailbreakable."
fi
