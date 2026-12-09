"""Build index.html from extracted JSON.
Usage: python3 scripts/extract.py <file.xlsm> data.json && python3 scripts/build.py data.json
"""
import sys, pathlib, base64
root = pathlib.Path(__file__).resolve().parent.parent
import json as _j
_D = _j.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
_dec = root / 'scripts' / 'dec2026.json'
if _dec.exists(): _D['dec'] = _j.loads(_dec.read_text(encoding='utf-8'))
d = _j.dumps(_D, ensure_ascii=False).replace('</', '<\\/')
logo = 'data:image/png;base64,' + base64.b64encode((root / 'assets' / 'nikon-logo.png').read_bytes()).decode()
t = (root / 'scripts' / 'template.html').read_text(encoding='utf-8')
import json, importlib.util
spec = importlib.util.spec_from_file_location('i18n_dict', root / 'scripts' / 'i18n_dict.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
t = t.replace('__I18N__', json.dumps(mod.D, ensure_ascii=False).replace('</', '<\\/'))
(root / 'index.html').write_text(t.replace('__DATA__', d).replace('__LOGO__', logo), encoding='utf-8')
print('index.html written')
