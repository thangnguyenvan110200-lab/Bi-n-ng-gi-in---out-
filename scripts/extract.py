"""Extract dashboard data from Nikon_Allocation_System_Top10_All_Customers_Fixed.xlsm.

Sheets used
- "Top 10 Body"        : body > combo > line > reference hierarchy with 6-month Gross FCA, Rebate, Price
- Fact_Sales_Final     : actual sales (NKD) + PO bundles (BB/PMD) per month / customer / SKU
- Fact_Rebate          : monthly price list (Gross FCA, applied rebate, Net FCA) per SKU
- Fact_Allocation      : monthly SOH and allocation plan per SKU
- Fact_Demand_Group    : monthly demand (NKD / Export) per SKU
- Dim_Product, Dim_Customer, Allocation_Inputs

Usage: python3 scripts/extract.py <file.xlsm> <out.json>
"""
import datetime, json, re, sys, warnings, collections
import openpyxl

warnings.filterwarnings('ignore')
wb = openpyxl.load_workbook(sys.argv[1], data_only=True)
EXCEL0 = datetime.datetime(1899, 12, 30)


def mkey(v):
    if v is None:
        return None
    if isinstance(v, (int, float)):
        v = EXCEL0 + datetime.timedelta(days=int(v))
    if isinstance(v, str):
        return v[:7]
    return v.strftime('%Y-%m')


def num(v, d=4):
    return None if v is None or v == '' else round(float(v), d)


def table(name):
    rows = list(wb[name].iter_rows(values_only=True))
    h = rows[0]
    return [dict(zip(h, r)) for r in rows[1:] if any(x is not None for x in r)]


# ---------- Top 10 Body ----------
ws = wb['Top 10 Body']
hdr = [ws.cell(8, c).value for c in range(5, 11)]
MONTHS = [mkey(v) for v in hdr]
top = []
for r in range(10, ws.max_row + 1):
    lvl = ws.cell(r, 29).value
    if lvl not in ('BODY', 'COMBO', 'LINE', 'REF'):
        continue
    raw = ws.cell(r, 2).value or ''
    top.append(dict(
        lv=lvl, label=raw.strip(), who=ws.cell(r, 3).value, q=ws.cell(r, 4).value,
        fca=[num(ws.cell(r, c).value, 2) for c in range(5, 11)],
        reb=[num(ws.cell(r, c).value, 2) for c in range(12, 18)],
        price=[num(ws.cell(r, c).value, 2) for c in range(20, 26)],
        net=num(ws.cell(r, 19).value, 2), avgP=num(ws.cell(r, 27).value, 2), prof=num(ws.cell(r, 28).value, 2),
        body=ws.cell(r, 31).value, st=ws.cell(r, 32).value))
notes = [ws.cell(5, 2).value, ws.cell(6, 2).value]

# ---------- dimensions ----------
cust = {}
EXPORT = {'BEST BUY COMPANY', 'PRINT MACHINERY DIGITAL PTE LTD'}
for c in table('Dim_Customer'):
    cust[c['CustomerKey']] = dict(label=c['CustomerLabel'] or c['CustomerName'], grp='Xuất' if c['CustomerKey'] in EXPORT else 'NKD', ch=c['ChannelList'])
pname = {p['ProductKey']: p['ProductName'] for p in table('Dim_Product')}

# ---------- price list ----------
plist = collections.defaultdict(dict)
for r in table('Fact_Rebate'):
    m = mkey(r['Month'])
    plist[r['ProductKey']][m] = [num(r['GrossFCA_USD'], 2), num(r['AppliedRebate_USD'], 2), num(r['NetFCA_USD'], 2)]

# ---------- sales (NKD actual + BB/PMD PO bundles) ----------
sales = []
for r in table('Fact_Sales_Final'):
    if not r['SalesQty']:
        continue  # blank / zero-qty lines carry no sale
    k = r['CustomerKey']
    if k not in cust:
        cust[k] = dict(label=r['CustomerName'] or k, grp='Xuất' if k in EXPORT else 'NKD')
    p = r['ProductKey']
    pname.setdefault(p, p)
    sales.append(dict(m=mkey(r['Month']), c=k, p=p, q=r['SalesQty'], rev=num(r['Revenue_USD'], 2),
                      src='PO' if r['SalesSource'] == 'PO' else 'Sales',
                      g=num(r['FCA_USD'], 2), rb=num(r['SalesRebate_USD'], 2), n=num(r['NetFCA_USD'], 2),
                      acc=num(r['AddOnFCA_USD'], 2), sig=r['BundleSignature'], add=r['AddOn_List'],
                      bst=r['BundleStatus'], rck=r['RebateCheck']))

_dropped = collections.Counter(x['m'] for x in sales if x['m'] not in MONTHS)
if _dropped: print('sales outside the 6-month window (dropped):', dict(_dropped), file=sys.stderr)
sales = [x for x in sales if x['m'] in MONTHS]

# ---------- monthly qty per Top 10 combo (match sales by SKU + customer + bundle) ----------
def _acc(sig):
    out = collections.Counter()
    for part in re.split(r'[|+]', sig.split('|', 1)[1] if '|' in sig else ''):
        m = re.match(r'\s*([A-Z0-9]+)\s*x\s*(\d+)', part.strip())
        if m: out[m.group(1)[:7]] += int(m.group(2))
    return tuple(sorted(out.items()))
_lab = {}
for k, v in cust.items(): _lab.setdefault((v['label'] or '').lower(), k)
_lab.update({'bb': 'BEST BUY COMPANY', 'pmd': 'PRINT MACHINERY DIGITAL PTE LTD'})
for i, r in enumerate(top):
    if r['lv'] != 'COMBO': continue
    codes = {c.strip() for c in r['label'].split('|')[0].split('/')}
    key = _lab.get((r['who'] or '').lower()); acc = collections.Counter(); j = i + 1
    while j < len(top) and top[j]['lv'] in ('LINE', 'REF'):
        x = top[j]
        if x['lv'] == 'LINE' and x['who'] in ('Phụ kiện', 'Lens combo'):
            m = re.search(r'×\s*(\d+)', x['label']); acc[x['label'].split('|')[0].strip()[:7]] += int(m.group(1)) if m else 1
        j += 1
    sig = tuple(sorted(acc.items())); skusale = 'NKD - theo SKU' in r['label']; qm = [0] * len(MONTHS)
    for x in sales:
        if x['p'] not in codes or x['c'] != key: continue
        ok = (x['sig'] is None) if skusale else (x['sig'] is not None and _acc(x['sig']) == sig)
        if ok: qm[MONTHS.index(x['m'])] += x['q']; x['tk'] = i
    if sum(qm) != (r['q'] or 0): print('qty mismatch', r['label'][:60], r['who'], r['q'], qm, file=sys.stderr)
    r['qm'] = [q or None for q in qm]

# ---------- allocation & demand ----------
alloc = collections.defaultdict(dict)
for r in table('Fact_Allocation'):
    alloc[r['ProductKey']][mkey(r['Month'])] = dict(soh=r['SOH'], plan=r['TotalPlanQty'])
demand = collections.defaultdict(dict)
for r in table('Fact_Demand_Group'):
    demand[r['ProductKey']][mkey(r['Month'])] = dict(tot=r['POQty_Total'], nkd=r['POQty_NKD'], exp=r['POQty_Export'], rv=r['Review'])

# Allocation scenario inputs (from the workbook's optimizer)
ai = list(wb['Allocation_Inputs'].iter_rows(values_only=True))
scen = dict(month=mkey(ai[1][0]), p=ai[1][1], avail=ai[1][2], gross=num(ai[1][4], 2), cust=[])
for r in ai[1:]:
    if r[8]:
        scen['cust'].append(dict(c=r[8], dem=r[9], price=num(r[10], 2), minq=r[11], reb=num(r[12], 2)))

used = {s['p'] for s in sales}
out = dict(
    months=MONTHS, notes=notes, top=top, cust=cust,
    products={p: pname.get(p, p) for p in sorted(used)},
    plist={p: plist[p] for p in used if p in plist},
    sales=sales,
    alloc={p: v for p, v in alloc.items() if p in used},
    demand={p: v for p, v in demand.items() if p in used},
    scen=scen, built=datetime.date.today().isoformat())
print(f"top rows {len(top)} · sales rows {len(sales)} · SKU {len(used)} · qty {sum(s['q'] for s in sales)}", file=sys.stderr)
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
