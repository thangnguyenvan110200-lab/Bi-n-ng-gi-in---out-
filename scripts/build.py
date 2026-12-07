"""Build index.html from extracted JSON.
Usage: python3 scripts/extract.py <file.xlsm> data.json && python3 scripts/build.py data.json
"""
import sys, pathlib, base64
root = pathlib.Path(__file__).resolve().parent.parent
d = pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').replace('</', '<\\/')
logo = 'data:image/png;base64,' + base64.b64encode((root / 'assets' / 'nikon-logo.png').read_bytes()).decode()
t = (root / 'scripts' / 'template.html').read_text(encoding='utf-8')
(root / 'index.html').write_text(t.replace('__DATA__', d).replace('__LOGO__', logo), encoding='utf-8')
print('index.html written')
