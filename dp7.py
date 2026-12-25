import re,sys,urllib.request
urls=["https://platform.claude.com/docs/en/manage-claude/admin-api-keys","https://platform.claude.com/docs/en/manage-claude/admin-api","https://platform.claude.com/docs/en/manage-claude/wif-admin-api","https://platform.claude.com/docs/en/manage-claude/enterprise-admin-api-key-scopes"]
for u in urls:
    try:
        req=urllib.request.Request(u,headers={'User-Agent':'x'})
        s=urllib.request.urlopen(req,timeout=60).read().decode('utf-8','replace')
    except Exception as e:
        print('ERR',u,e); continue
    print('===',u,len(s))
    for kw in ('workspace_id','/v1/organizations/api_keys','organization-scoped','Admin API key','scope'):
        print('  COUNT',kw,s.count(kw))
    for m in list(re.finditer(r'/v1/organizations/api_keys', s))[:5]:
        print('  CTX', re.sub(r'\s+',' ', s[max(0,m.start()-300):m.start()+500])[:800])
    for m in list(re.finditer(r'workspace_id', s))[:4]:
        print('  WSCTX', re.sub(r'\s+',' ', s[max(0,m.start()-250):m.start()+250])[:500])
