import re,html,urllib.request
u="https://platform.claude.com/docs/en/api/organization/api_keys"
s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'x'}),timeout=60).read().decode('utf-8','replace')
print('pagesize',len(s))
routes=sorted(set(re.findall(r'/v1/organizations[^"\\<]{0,70}', s)))
for r in routes[:60]: print('R',r)
for kw in ('workspace_id','create','POST'):
    for m in list(re.finditer(kw, s))[:6]:
        print('CTX',kw, re.sub(r'\s+',' ', s[max(0,m.start()-150):m.start()+200])[:400])
