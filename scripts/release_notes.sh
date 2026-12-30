#!/usr/bin/env bash
# Prints the release notes for a version: its section of the family's CHANGELOG.md and a fixed footer.
# Fails if CHANGELOG.md has no section for it.
# Usage: ./scripts/release_notes.sh arede-tech 1.000
set -euo pipefail
cd "$(dirname "$0")/.."

FAMILY="${1:?usage: $0 <family> <version>}"
VERSION="${2:?usage: $0 <family> <version>}"
CHANGELOG="families/$FAMILY/CHANGELOG.md"

SECTION="$(awk -v v="$VERSION" '
  found && /^## / { exit }
  found {
    if ($0 ~ /^[[:space:]]*$/) { if (started) blank++ ; next }
    while (blank > 0) { print ""; blank-- }
    print; started = 1
  }
  $0 == "## " v || index($0, "## " v " ") == 1 { found = 1 }
' "$CHANGELOG")"

if [ -z "$SECTION" ]; then
  echo "error: $CHANGELOG has no section for $VERSION (expected a heading like \"## $VERSION — YYYY-MM-DD\")" >&2
  exit 1
fi

printf '%s\n\n---\n\n' "$SECTION"
printf 'Installation and web use are in the [README](https://github.com/arede-br/arede-fonts/tree/main/families/%s#install-and-use). ' "$FAMILY"
printf 'The zip carries the fonts, the license, the credits and the changelog.\n\nLicensed under the SIL Open Font License 1.1.\n'
