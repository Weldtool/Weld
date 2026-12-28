#!/usr/bin/env bash
# Build the SANER RR revision as ONE PDF: revised report, then response letter.
#
#   ./build-submission.sh        -> build/SANER_RR_SUBMISSION.pdf
#
# The letter has no bibliography of its own: \rc{key} prints the report's
# reference number, read from the report's .aux, so build order matters.
# Fails if a placeholder is left or the page budget (12 + 1 refs) is exceeded.
set -euo pipefail
cd "$(dirname "$0")"

latexmk -pdf -outdir=build -interaction=nonstopmode -quiet WELD_SANER_RR_STAGE1.tex
sed -nE 's/^\\bibcite\{([^}]*)\}\{([^}]*)\}$/\\expandafter\\gdef\\csname rc@\1\\endcsname{\2}/p' \
  build/WELD_SANER_RR_STAGE1.aux > build/report-cites.tex
latexmk -pdf -outdir=build -interaction=nonstopmode -quiet -g SANER_RR_RESPONSE_LETTER.tex

qpdf --empty --pages build/WELD_SANER_RR_STAGE1.pdf build/SANER_RR_RESPONSE_LETTER.pdf -- \
  build/SANER_RR_SUBMISSION.pdf

fail=0
if grep -q 'Citation.*undefined\|Reference.*undefined' build/WELD_SANER_RR_STAGE1.log; then
  echo "report: undefined citation or reference"; fail=1
fi
if grep -q 'unknown report citation' build/SANER_RR_RESPONSE_LETTER.log; then
  grep 'unknown report citation' build/SANER_RR_RESPONSE_LETTER.log; fail=1
fi
left=$(grep -n 'OPEN{\|PH{' WELD_SANER_RR_STAGE1.tex SANER_RR_RESPONSE_LETTER.tex \
       | grep -v 'newcommand\|:[0-9]*:%' || true)
if [ -n "$left" ]; then echo "placeholders left:"; echo "$left"; fail=1; fi

pages() { pdfinfo "$1" | awk '/^Pages:/{print $2}'; }
r=$(pages build/WELD_SANER_RR_STAGE1.pdf); l=$(pages build/SANER_RR_RESPONSE_LETTER.pdf)
echo "report $r pages, letter $l pages, total $((r + l)) (limit: report <= 8, total <= 13 incl. 1 page refs)"
[ "$r" -le 8 ] && [ $((r + l)) -le 13 ] || { echo "OVER PAGE BUDGET"; fail=1; }

echo "-> build/SANER_RR_SUBMISSION.pdf"
exit $fail
