#!/bin/bash
# Clean ~/Downloads: move to the Trash only the files whose CONTENT already exists in the
# Seattle Capstone project folder (same SHA-256), whatever their name.
# Everything else is only listed, never touched. Folders in Downloads are listed, not opened.
#
# Usage:
#   bash cleanup_downloads.sh            # dry run: only shows what would happen
#   bash cleanup_downloads.sh --apply    # moves the duplicates to the Trash (recoverable)
#   DL=~/Downloads/Seattle bash cleanup_downloads.sh   # check another folder (subfolders included)

set -uo pipefail
DL="${DL:-$HOME/Downloads}"
PROJ="$HOME/Library/Mobile Documents/com~apple~CloudDocs/Documents/Dev/Claude/Seattle Capstone"
APPLY=0
[ "${1:-}" = "--apply" ] && APPLY=1

[ -d "$PROJ" ] || { echo "Project folder not found: $PROJ"; exit 1; }
WORK=$(mktemp -d)
trap 'rm -rf "$WORK"' EXIT

# 1. Sizes of the files in Downloads (top level only)
find "$DL" -type f ! -name ".DS_Store" -print0 | xargs -0 stat -f%z 2>/dev/null | sort -u > "$WORK/sizes"

# 2. Hash only the project files with a matching size (avoids downloading the whole iCloud folder)
find "$PROJ" -type f ! -path "*/.git/*" ! -path "*/node_modules/*" ! -name ".DS_Store" -print0 |
while IFS= read -r -d '' p; do
  s=$(stat -f%z "$p" 2>/dev/null) || continue
  if grep -qx "$s" "$WORK/sizes"; then
    h=$(shasum -a 256 "$p" | cut -d' ' -f1)
    printf '%s\t%s\n' "$h" "${p#$PROJ/}"
  fi
done > "$WORK/proj_hashes"

# 3. Compare each file in Downloads
dup=0; keep=0
echo "=== Already in the project (same content) -> $( [ $APPLY = 1 ] && echo 'moved to Trash' || echo 'would go to Trash' ) ==="
: > "$WORK/keep"
while IFS= read -r -d '' f; do
  name="${f#$DL/}"
  if [ -d "$f" ]; then
    [ "$f" = "$DL" ] && continue
    [ "$(dirname "$f")" = "$DL" ] || continue
    printf 'FOLDER\t%s\n' "$name" >> "$WORK/keep"; keep=$((keep+1)); continue
  fi
  [ -f "$f" ] || continue
  [ "$(basename "$f")" = ".DS_Store" ] && continue
  h=$(shasum -a 256 "$f" | cut -d' ' -f1)
  match=$(grep -m1 "^$h" "$WORK/proj_hashes" | cut -f2)
  if [ -n "$match" ]; then
    echo "  $name  =  $match"
    dup=$((dup+1))
    if [ $APPLY = 1 ]; then
      dest="$HOME/.Trash/$(basename "$f")"
      [ -e "$dest" ] && dest="$HOME/.Trash/$(date +%H%M%S)_$(basename "$f")"
      mv "$f" "$dest"
    fi
  else
    when=$(stat -f '%Sm' -t '%Y-%m-%d' "$f")
    size=$(stat -f%z "$f")
    printf 'FILE\t%s\t%s\t%s KB\n' "$name" "$when" "$((size/1024))" >> "$WORK/keep"
    keep=$((keep+1))
  fi
done < <(if [ "$DL" = "$HOME/Downloads" ]; then find "$DL" -mindepth 1 -maxdepth 1 -print0; else find "$DL" -mindepth 1 -print0; fi)

echo
echo "=== Not in the project: NOT touched (ask before deleting) ==="
sort -t$'\t' -k3 -r "$WORK/keep" | awk -F'\t' '{ if ($1=="FOLDER") printf "  [folder] %s\n", $2; else printf "  %s   (%s, %s)\n", $2, $3, $4 }'
echo
echo "Summary: $dup duplicate(s) $( [ $APPLY = 1 ] && echo 'moved to the Trash' || echo 'found (dry run, nothing moved)' ); $keep item(s) left untouched."
[ $APPLY = 0 ] && echo "Run again with --apply to move the duplicates to the Trash."
