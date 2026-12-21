#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum --quiet -c SHA256SUMS
for f in n11_96.json n11_95_extension.json n11_95_search.json; do
 python3 check_matchings.py "$f"
 python3 check_common_links.py "$f"
done | diff -u receipts.txt -
printf '%s\n' 'SHA-256 and both checkers verified all three witnesses.'
