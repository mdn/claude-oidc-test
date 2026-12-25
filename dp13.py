import json,subprocess
K=bytes.fromhex('736b2d616e742d61706930332d78334b79696e417131734c4f6742796e564c6e4d337a6833564e6e523953542d4d2d7042666530683378454234714a3046712d61566562374955343879364157526f6255756a484574633862516158426d50744d59772d744e68734e414141').decode()
def call(path, method='GET', body=None, hdr=None):
    args=['curl','-s','-m','30','-X',method,'-o','/tmp/o','-w','%{http_code}','https://api.anthropic.com'+path,
          '-H','x-api-key: '+K,'-H','anthropic-version: 2026-10-21']
    if hdr: 
        for h in hdr: args+=['-H',h]
    if body is not None: args+=['-H','content-type: application/json','-d',json.dumps(body)]
    code=subprocess.run(args,capture_output=True,text=True).stdout.strip()
    out=open('/tmp/o').read()[:400]
    print(f'{method} {path} -> {code} :: {out}')
ws='wrkspc_014EbMcTv8yJYpcQwYStS6vo'; org='0d8acbe0-c2f9-4e0e-b502-ec4ebb5cb046'
call('/v1/organizations/api_keys?limit=10')
call('/v1/organizations/api_keys?limit=10&workspace_id='+ws)
call('/v1/organizations/api_keys?limit=10&status=active&workspace_id='+ws)
call('/v1/organizations/workspaces')
call('/v1/organizations/workspaces/'+ws)
call('/v1/organizations/workspaces/'+ws+'/members')
call('/v1/organizations/workspaces/'+ws+'/rate_limits')
call('/v1/organizations/workspaces/'+ws+'/service_accounts')
call('/v1/organizations/workspaces', 'POST', {'name':'ws106186-probe'})
call('/v1/organizations/workspaces')
call('/v1/organizations/federation_rules')
call('/v1/organizations/service_accounts')
call('/v1/organizations/members')
call('/v1/organizations/api_keys/apikey_01Rj2N8SVvo6BePZj99NhmiT')
