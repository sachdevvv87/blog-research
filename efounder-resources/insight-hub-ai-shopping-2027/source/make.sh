#!/bin/bash
# Builds all four guides: HTML, then PDFs. Negative numbers in the output mean a page is too full.
set -e
for g in g1 g2 g3 g4; do python3 $g.py; done
python3 -c "import glob,json;json.dump(sorted(f[:-5] for f in glob.glob('eFounder-*.html')),open('jobs.json','w'))"
node render.js
