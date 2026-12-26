import pandas as pd, sys
fl=pd.read_csv('unhcr_flows.csv')
iso=dict(zip(fl.coo_name,fl.coo_iso))
# UCDP names that differ from UNHCR names
fix={'Bolivia':'BOL','Bosnia-Herzegovina':'BIH','Cambodia (Kampuchea)':'KHM','Central African Republic':'CAF','Congo':'COG','DR Congo (Zaire)':'COD','Iran':'IRN','Ivory Coast':'CIV','Kingdom of eSwatini (Swaziland)':'SWZ','Laos':'LAO','Madagascar (Malagasy)':'MDG','Moldova':'MDA','Myanmar (Burma)':'MMR','Netherlands':'NLD','Russia (Soviet Union)':'RUS','Serbia (Yugoslavia)':'SRB','Syria':'SYR','Tanzania':'TZA','Turkey':'TUR','Venezuela':'VEN','Yemen (North Yemen)':'YEM','Zimbabwe (Rhodesia)':'ZWE'}
iso.update(fix)
c=pd.read_csv('ucdp_country_month.csv')
c['iso3']=c.country.map(iso)
assert c.iso3.notna().all()
c.to_csv('ucdp_country_month.csv',index=False)
c['year']=c.month.str[:4].astype(int)
conf=c.groupby(['iso3','year'],as_index=False)[['events','deaths','civilian_deaths']].sum()
fl['displaced']=fl[['refugees','asylum_seekers','refugee_like','oip']].sum(axis=1)
out=fl[fl.year.between(1989,2025)].groupby(['coo_iso','year'],as_index=False).displaced.sum().rename(columns={'coo_iso':'iso3'})
j=conf.merge(out,on=['iso3','year'],how='outer').fillna(0)
j=j[j.iso3.isin(conf.iso3)]
j.to_csv('joined_country_year.csv',index=False)
print(len(j), j.iso3.nunique())
s=j[j.iso3=='SYR'].query('2010<=year<=2018'); print(s.to_string(index=False))
