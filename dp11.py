import re,html,urllib.request
for u in ["https://platform.claude.com/docs/en/api/organization/api_keys","https://platform.claude.com/docs/en/manage-claude/admin-api-keys","https://platform.claude.com/docs/en/manage-claude/developer-api-keys"]:
    try:
        s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'x'}),timeout=60).read().decode('utf-8','replace')
    except Exception as e:
        print('ERR',u,e); continue
    t=re.sub(r'<script.*?</script>','',s,flags=re.S); t=re.sub(r'<style.*?</style>','',t,flags=re.S)
    t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
    print('===',u,len(t))
    for kw in ('create','POST','workspace_id','scope'):
        print(' CNT',kw,t.count(kw))
    i=t.find('POST')
    print(t[i-200:i+800] if i>0 else t[:800])
