"""Build index.html from extracted JSON.
Usage: python3 scripts/extract.py <file.xlsm> data.json && python3 scripts/build.py data.json
"""
import sys, pathlib, base64
root = pathlib.Path(__file__).resolve().parent.parent
import json as _j
_D = _j.loads(pathlib.Path(sys.argv[1]).read_text(encoding='utf-8'))
_ov = root / 'scripts' / 'po_override.json'
if _ov.exists():
    for m, pos in _j.loads(_ov.read_text(encoding='utf-8')).items():
        if m.startswith('_'): continue
        for p, tot in pos.items():
            o = (_D['demand'].get(p) or {}).get(m) or {}; t0 = o.get('tot') or 0; nk = o.get('nkd') or 0; ex = o.get('exp') or 0
            if t0: nk2 = round(tot * nk / t0); ex2 = tot - nk2 if (nk or ex) else 0
            else: nk2, ex2 = 0, 0
            if p in _D['demand'] or p in _D['alloc']:
                _D['demand'].setdefault(p, {})[m] = dict(o, tot=tot, nkd=nk2, exp=ex2, ov=t0)
d = _j.dumps(_D, ensure_ascii=False).replace('</', '<\\/')
logo = 'data:image/png;base64,' + base64.b64encode((root / 'assets' / 'nikon-logo.png').read_bytes()).decode()
t = (root / 'scripts' / 'template.html').read_text(encoding='utf-8')
import json, importlib.util
spec = importlib.util.spec_from_file_location('i18n_dict', root / 'scripts' / 'i18n_dict.py'); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
t = t.replace('__I18N__', json.dumps(mod.D, ensure_ascii=False).replace('</', '<\\/'))
(root / 'index.html').write_text(t.replace('__DATA__', d).replace('__LOGO__', logo), encoding='utf-8')
print('index.html written')
