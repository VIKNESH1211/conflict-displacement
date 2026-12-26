import pandas as pd, numpy as np, json, subprocess
D='data/'
j=pd.read_csv(D+'joined_country_year.csv'); m=pd.read_csv(D+'ucdp_country_month.csv')
fl=pd.read_csv(D+'unhcr_flows.csv')
fl['n']=fl[['refugees','asylum_seekers','refugee_like','oip']].sum(axis=1)
fl=fl[fl.year.between(1989,2025)&(fl.n>0)]
num=json.loads(subprocess.check_output(['node','-e',"const c=require('i18n-iso-countries');console.log(JSON.stringify(c.getAlpha3Codes()&&Object.fromEntries(Object.keys(c.getAlpha3Codes()).map(a=>[a,c.alpha3ToNumeric(a)]))))"]))
names=dict(zip(fl.coo_iso,fl.coo_name)); names.update(zip(fl.coa_iso,fl.coa_name))
short={'SYR':'Syria','COD':'DR Congo','IRN':'Iran','RUS':'Russia','VEN':'Venezuela','TZA':'Tanzania','GBR':'United Kingdom','USA':'United States','BOL':'Bolivia','TUR':'Türkiye','BIH':'Bosnia & Herz.','CAF':'Central African Rep.','NLD':'Netherlands','COG':'Congo'}
names.update(short)
g=j.groupby('iso3')[['deaths','displaced']].sum()
keep=list(g[(g.deaths>5000)&(g.displaced>50000)].index)
g['s']=g.deaths.rank()+g.displaced.rank()
top=list(g.sort_values('s',ascending=False).head(18).index); assert set(top)<=set(keep)
iso={c:n for n,c in m[['country','iso3']].drop_duplicates().itertuples(index=False)}
import glob
ev=pd.read_csv(glob.glob('data/GEDEvent*.csv')[0],usecols=['country','type_of_violence','best','date_start','date_end'])
M={n:[[0.0,0.0,0.0] for _ in range(444)] for n in ev.country.unique()}
for r in ev.itertuples():
    a=(int(r.date_start[:4])-1989)*12+int(r.date_start[5:7])-1; z=(int(r.date_end[:4])-1989)*12+int(r.date_end[5:7])-1
    for i in range(a,z+1): M[r.country][i][r.type_of_violence-1]+=r.best/(z-a+1)
M={k:[[round(x) for x in t] for t in v] for k,v in M.items()}
C={}
for c in keep:
    s=j[j.iso3==c].set_index('year').reindex(range(1989,2026)).fillna(0)
    monthly=M[iso[c]]
    dest={}
    for y,d in fl[fl.coo_iso==c].groupby('year'):
        a=d.groupby('coa_iso').n.sum().sort_values(ascending=False)
        dest[int(y)]={'top':[[k,int(v)] for k,v in a.head(12).items()],'total':int(a.sum())}
    C[c]={'name':names[c],'num':num.get(c),'deaths':[int(x) for x in s.deaths],'disp':[int(x) for x in s.displaced],'month':monthly,'dest':dest}
    # all-years destinations
    a=fl[fl.coo_iso==c].groupby('coa_iso').n.sum().sort_values(ascending=False)
    C[c]['dest']['all']={'top':[[k,int(v)] for k,v in a.head(12).items()],'total':int(a.sum())}
    assert sum(C[c]['disp'])==C[c]['dest']['all']['total']
used={k for v in C.values() for d in v['dest'].values() for k,_ in d['top']}
data={'C':C,'top':top,'P':{k:{'name':names.get(k,k),'num':num.get(k)} for k in used}}
html=open('template.html').read()
for tag,p in [('/*D3*/','node_modules/d3/dist/d3.min.js'),('/*TOPO*/','node_modules/topojson-client/dist/topojson-client.min.js')]:
    html=html.replace(tag,open(p).read())
html=html.replace('__WORLD__',open('node_modules/world-atlas/countries-50m.json').read()).replace('__DATA__',json.dumps(data,separators=(',',':')))
open('index.html','w').write(html)
print(len(html)//1024,'KB',len(C),top)
