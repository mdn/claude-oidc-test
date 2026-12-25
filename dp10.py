import re,html,urllib.request,json
u="https://platform.claude.com/docs/en/manage-claude/admin-api"
s=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'x'}),timeout=60).read().decode('utf-8','replace')
t=re.sub(r'<script.*?</script>','',s,flags=re.S)
t=re.sub(r'<style.*?</style>','',t,flags=re.S)
t=re.sub(r'<[^>]+>',' ',t); t=html.unescape(t); t=re.sub(r'\s+',' ',t)
k=t.find('API keys Monitor')
print(t[k:k+5000])
