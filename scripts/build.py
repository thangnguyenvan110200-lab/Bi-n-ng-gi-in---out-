"""Build index.html from the Excel file.
Usage: python3 scripts/extract.py <file.xlsx> data.json && python3 scripts/build.py data.json
"""
import sys, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
d = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').replace('</', '<\\/')
t = (root / 'scripts' / 'template.html').read_text(encoding='utf-8')
(root / 'index.html').write_text(t.replace('__DATA__', d), encoding='utf-8')
print('index.html written')
