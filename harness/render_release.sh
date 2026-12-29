#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python harness/book.py build
{ printf '\\newpage\n\n'; sed '1,6d' build/manuscript.md; } > build/manuscript-body.md
pandoc build/manuscript-body.md --from=markdown+autolink_bare_uris --pdf-engine=xelatex --toc --toc-depth=2 \
  -M 'title=On the Nature of Software Engineering' \
  -V 'subtitle=A critique of its ends, methods, and material conditions' \
  -M 'author=Ricardo Medeiros' \
  -V 'date=Working manuscript v0.60-research - December 2026' \
  -V 'geometry:paperwidth=6.8in,paperheight=9.6in,top=0.78in,bottom=0.8in,left=0.8in,right=0.8in' \
  -V 'fontsize=10pt' -V 'mainfont=DejaVu Serif' -V 'sansfont=DejaVu Sans' \
  -V 'colorlinks=true' -V 'linkcolor=teal' -V 'urlcolor=teal' -V 'linestretch=1.1' \
  -V 'header-includes=\usepackage{xurl}' -V 'documentclass=article' -o build/book-v60-research.pdf
