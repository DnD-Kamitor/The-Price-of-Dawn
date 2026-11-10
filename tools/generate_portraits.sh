#!/usr/bin/env bash
# Generates the Dawnborn portrait set through the Antigravity CLI (agy).
# Usage: tools/generate_portraits.sh [name-filter]
set -euo pipefail
cd "$(dirname "$0")/.."
STYLE="Painterly fantasy character portrait in the style of a 19th-century oil painting, half-length, warm amber lamplight in a city of permanent twilight, muted earthy palette, dark background, consistent series style, no text, no border, portrait orientation."
while IFS=$'\t' read -r file subject; do
  [[ -n "${1:-}" && "$file" != *"$1"* ]] && continue
  echo "Generating $file"
  agy -p "Use your image generation tool to create ONE image and save it as PNG at $PWD/images/$file (overwrite). Do nothing else. $STYLE Subject: $subject." \
    --dangerously-skip-permissions --add-dir "$PWD/images"
done < tools/portrait-prompts.tsv
