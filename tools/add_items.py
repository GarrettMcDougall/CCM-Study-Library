#!/usr/bin/env python3
"""Append new resources to library.json.
Usage: python3 tools/add_items.py new_items.json
new_items.json is a list of objects with keys:
  title, date (YYYY-MM-DD, date of the session/email), domain (exact name from folders.json),
  type, presenter, session, format (PDF/PPTX/DOCX/XLSM/Link/...), url, id (Drive file ID or URL)
Items whose id is already present are skipped. Sets 'added' and 'updated' to today (America/Toronto)."""
import json,sys,datetime,zoneinfo
root=__file__.rsplit('/tools/',1)[0]
lib=json.load(open(f'{root}/library.json'))
names={d['name'] for d in lib['domains']}
today=datetime.datetime.now(zoneinfo.ZoneInfo('America/Toronto')).date().isoformat()
have={i['id'] for i in lib['items']}
new=json.load(open(sys.argv[1])); n=0
for it in new:
    assert it['domain'] in names, f"unknown domain: {it['domain']}"
    for k in ('title','date','type','format','url','id'): assert it.get(k) is not None, f'missing {k}'
    if it['id'] in have: continue
    it['added']=today; it.pop('pending',None); lib['items'].append(it); have.add(it['id']); n+=1
lib['items']=[i for i in lib['items'] if not (i.get('pending') and any(j['title']==i['title'] and not j.get('pending') for j in lib['items']))]
lib['items'].sort(key=lambda x:x['date'],reverse=True)
lib['updated']=today
json.dump(lib,open(f'{root}/library.json','w'),indent=1,ensure_ascii=False)
print(f'added {n}; total {len(lib["items"])}')
