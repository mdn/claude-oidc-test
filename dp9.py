import re,html,urllib.request
u="https://platform.claude.com/docs/en/manage-claude/admin-api"
s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'x'}),timeout=60).read().decode('utf-8','replace')
t=re.sub(r'<script.*?</script>','',s,flags=re.S)
t=re.sub(r'<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
i=t.find('API keys ')
# find the 'API keys' section body
for m in re.finditer(r'API keys', t):
    pass
j=t.find('workspace_id')
# print section around 'API keys' heading occurrences after 'Workspace members'
k=t.find('API keys ', t.find('Workspace members'))
print('K',k)
print(t[k:k+6000])
