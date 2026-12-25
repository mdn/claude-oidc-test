import re,html,urllib.request
u="https://platform.claude.com/docs/en/manage-claude/admin-api"
s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'x'}),timeout=60).read().decode('utf-8','replace')
t=re.sub(r'<script.*?</script>','',s,flags=re.S)
t=re.sub(r'<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
open('/tmp/t.txt','w').write(t)
for kw in ('create an api key','Create an API key','POST /v1/organizations/api_keys','workspace_id','Admin API key','organization-scoped','scopes','scope'):
    for m in list(re.finditer(kw, t))[:6]:
        print('>>>',kw,'::', t[max(0,m.start()-250):m.start()+400])
        print()
print('TOTAL LEN', len(t))
