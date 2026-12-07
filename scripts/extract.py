import openpyxl,warnings,re,json,sys
warnings.filterwarnings('ignore')
wb=openpyxl.load_workbook(sys.argv[1],data_only=True)
ws=wb['Top 10 Body']
months=['2026-06','2026-07','2026-08','2026-09','2026-10','2026-11']
def ser(r,start): 
    out=[]
    for k in range(start,start+6):
        v=ws.cell(r,k).value
        out.append(None if v is None else round(float(v),2))
    return out
bodies=[];cur=None;combo=None
for r in range(9,ws.max_row+1):
    b=ws.cell(r,2).value
    if b is None: continue
    role=ws.cell(r,3).value; qty=ws.cell(r,4).value
    fca,reb,price=ser(r,5),ser(r,12),ser(r,19)
    m=re.match(r'^(\d{2})\s+(\S+?)(\*?)\s+\|\s+(.+)$',b.strip())
    if m:
        cur=dict(rank=int(m.group(1)),code=m.group(2),conv=bool(m.group(3)),model=m.group(4).strip(),
                 customers=role,qty=qty,fca=fca,rebate=reb,price=price,combos=[])
        bodies.append(cur);continue
    sku,_,name=[x.strip() for x in b.partition('|')]
    if ws.cell(r,2).font.b:
        review='[Cần KT]' in name
        name=name.replace('[Cần KT]','').strip()
        if '(bán riêng)' in name: typ='Bán riêng'
        elif sku.startswith(('VOK','VBK')): typ='Kit + phụ kiện'
        else: typ='Body + combo'
        combo=dict(sku=sku,name=name,customer=role,qty=qty,review=review,type=typ,fca=fca,rebate=reb,price=price,parts=[])
        cur['combos'].append(combo)
    else:
        combo['parts'].append(dict(sku=sku,name=name,role=role,fca=fca,rebate=reb,price=price))
# SKU names
names={}
ws2=wb['Ánh xạ SKU']
for row in ws2.iter_rows(min_row=8,max_row=31,values_only=True):
    if row[1] and row[2]: names[row[1]]=row[2]
tq=sum(b['qty'] for b in bodies); nc=sum(len(b['combos']) for b in bodies)
print('total',tq,'configs',nc,file=sys.stderr)
for b in bodies: print(b['rank'],b['code'],b['qty'],sum(c['qty'] for c in b['combos']),file=sys.stderr)
json.dump(dict(months=months,bodies=bodies,skuNames=names,meta=dict(title=ws['B2'].value,sub=ws['B5'].value,note=ws['B6'].value)),open(sys.argv[2],'w'),ensure_ascii=False)
