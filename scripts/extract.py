"""Extract dashboard data from Nikon_Top10_Body_Combo_BB_PMD.xlsx.

- Sheet "Top 10 Body": body / combo / component hierarchy (names, parts, flags)
- Sheet "PO Combo":    one row per PO bundle line and month (qty, price, FCA, rebate)

Usage: python3 scripts/extract.py <file.xlsx> <out.json>
"""
import json, re, sys, warnings, collections
import openpyxl

warnings.filterwarnings('ignore')
wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
MONTHS = ['2026-06', '2026-07', '2026-08', '2026-09', '2026-10', '2026-11']

# ---------- Top 10 Body: hierarchy ----------
ws = wb['Top 10 Body']
def ser(r, start):
    return [None if ws.cell(r, k).value is None else round(float(ws.cell(r, k).value), 2) for k in range(start, start + 6)]

bodies, cur, combo = [], None, None
for r in range(9, ws.max_row + 1):
    b = ws.cell(r, 2).value
    if b is None:
        continue
    role, qty = ws.cell(r, 3).value, ws.cell(r, 4).value
    m = re.match(r'^(\d{2})\s+(\S+?)(\*?)\s+\|\s+(.+)$', b.strip())
    if m:
        cur = dict(rank=int(m.group(1)), code=m.group(2), conv=bool(m.group(3)), model=m.group(4).strip(),
                   customers=role, qty=qty, combos=[])
        bodies.append(cur)
        continue
    sku, _, name = [x.strip() for x in b.partition('|')]
    if ws.cell(r, 2).font.b:
        review = '[Cần KT]' in name
        name = name.replace('[Cần KT]', '').strip()
        if '(bán riêng)' in name:
            typ = 'Bán riêng'
        elif sku.startswith(('VOK', 'VBK')):
            typ = 'Kit + phụ kiện'
        else:
            typ = 'Body + phụ kiện / lens'
        combo = dict(id=f"{cur['code']}-{len(cur['combos'])}", sku=sku, name=name, customer=role, qty=qty,
                     review=review, type=typ, parts=[])
        cur['combos'].append(combo)
    else:
        combo['parts'].append(dict(sku=sku, name=name, role=role, fca=ser(r, 5)))

# ---------- PO Combo: monthly facts ----------
ws2 = wb['PO Combo']
raw = [r[1:] for r in ws2.iter_rows(min_row=8, values_only=True) if r[1]]
groups = collections.defaultdict(int)
for r in raw:
    groups[(r[0], r[2], r[4], r[7])] += r[8]

combo_index = {}
for b in bodies:
    for c in b['combos']:
        combo_index.setdefault((b['code'], c['customer'], c['sku'], c['qty']), []).append(c['id'])
gkey = {}
for k, q in groups.items():
    ids = combo_index.get((k[0], k[1], k[2], q), [])
    if len(ids) != 1:
        sys.exit(f'Không ghép được cấu hình {k} (SL {q}) với sheet Top 10 Body: {ids}')
    gkey[k] = ids[0]

def f(v):
    return None if v is None else round(float(v), 4)

facts = []
for r in raw:
    facts.append(dict(
        b=r[0], c=r[2], m=MONTHS.index(r[3].strftime('%Y-%m')), k=gkey[(r[0], r[2], r[4], r[7])],
        q=r[8], p=f(r[9]), fm=f(r[10]), fl=f(r[11]) or 0, fa=f(r[12]) or 0, g=f(r[13]), rb=f(r[14]),
        st=r[18], chk=r[19], rchk=r[20], po=f'{r[21]} › {r[22]} › dòng {r[23]}'))

tq = sum(x['q'] for x in facts)
print(f'{len(facts)} dòng PO · {tq} máy · {sum(len(b["combos"]) for b in bodies)} cấu hình', file=sys.stderr)
json.dump(dict(months=MONTHS, bodies=bodies, facts=facts,
               meta=dict(title=wb['Top 10 Body']['B2'].value, sub=wb['Top 10 Body']['B5'].value)),
          open(sys.argv[2], 'w'), ensure_ascii=False)
