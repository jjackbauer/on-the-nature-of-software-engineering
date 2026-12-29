#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python harness/book.py build
mkdir -p reader
cp build/manuscript.md reader/book.md
sed '1,6d' reader/book.md > build/reader-body.md
common=(--from=markdown --toc --toc-depth=2 -M 'title=On the Nature of Software Engineering' -M 'subtitle=A critique of its ends, methods, and material conditions' -M 'author=Ricardo Medeiros' -M 'lang=en')
pandoc build/reader-body.md "${common[@]}" --standalone --mathml --css=book.css -M 'date=Working manuscript v0.60-research — December 2026' -o reader/book.html
pandoc build/reader-body.md "${common[@]}" --to=epub3 -M 'date=December 2026' -o reader/book.epub
# The original PDF renderer requires a working XeLaTeX format and fonts.
# The supplied PDF is the original v0.60 typesetting with the authorized byline corrected.
# To regenerate from scratch rather than overwrite that derivative:
# bash harness/render_release.sh
