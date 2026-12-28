#!/usr/bin/env python3
"""Manual bounded sequential GitHub-only immutable publication. Fail closed."""
import base64,hashlib,json,os,re,subprocess,sys,tempfile,time
from pathlib import Path
from urllib.parse import quote
from urllib.request import Request,build_opener,HTTPRedirectHandler
from urllib.error import HTTPError,URLError
ROOT=Path(__file__).resolve().parents[1]
REPO='brajesh31-dev/mintcoil-arcade-controls';OWNER='brajesh31-dev'
REGISTRY='https://npm.pkg.github.com'
AUDIT=ROOT/'publication/mintcoil-source-audit.json';APPROVAL=ROOT/'publication/mintcoil-rights-approval.json'
def need(ok,msg):
 if not ok:raise RuntimeError(msg)
def sha(data):return hashlib.sha256(data).hexdigest()
def integrity(data):return 'sha512-'+base64.b64encode(hashlib.sha512(data).digest()).decode('ascii')
def readjson(p):return json.loads(p.read_bytes())
def cmd(args,env=None):
 r=subprocess.run(args,cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=900)
 need(r.returncode==0,'Command failed; inspect authorized hosted job without retry: '+str(args[0]))
 return r.stdout
class NoRedirect(HTTPRedirectHandler):
 def redirect_request(self,*args,**kwargs):return None
OPENER=build_opener(NoRedirect)
def api(path,method='GET',body=None,allow404=False,asset=False):
 host='https://uploads.github.com' if asset else 'https://api.github.com'
 need(path.startswith('/') and not path.startswith('//'),'Invalid API path')
 headers={'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'mintcoil-immutable-github-release'}
 if body is not None:
  headers['Content-Type']='application/octet-stream' if asset else 'application/json'
  if not asset:body=json.dumps(body).encode('utf-8')
 request=Request(host+path,data=body,headers=headers,method=method)
 try:
  with OPENER.open(request,timeout=90) as resp:
   raw=resp.read();return json.loads(raw) if raw else None
 except HTTPError as exc:
  if exc.code==404 and allow404:return None
  raise RuntimeError(f'GitHub API {method} HTTP {exc.code}; halt batch, no alternate transport/retry') from None
 except URLError:
  raise RuntimeError('GitHub API transport failed; halt batch, no retry') from None
def repo(path,**kw):return api('/repos/'+REPO+path,**kw)
def head():
 r=repo('/git/ref/heads/main')
 need(r['object']['sha']==os.environ['EXPECTED_SHA'],'main advanced; stop publishing')
def run_gate(run_id,workflow):
 need(re.fullmatch(r'[1-9][0-9]*',run_id),'Invalid workflow run ID')
 r=repo('/actions/runs/'+run_id)
 need(r['id']==int(run_id) and r['head_sha']==os.environ['EXPECTED_SHA'] and r['head_branch']=='main' and r['conclusion']=='success' and r['status']=='completed','Required exact-main run not successful')
 need(r['path'].split('@')[0]=='.github/workflows/'+workflow,'Unexpected workflow identity')
 need(r['head_repository']['full_name'].lower()==REPO,'Unexpected workflow repository')
def tag_sha(tag):
 r=repo('/git/ref/tags/'+quote(tag,safe=''),allow404=True)
 if r is None:return None
 target=r['object']
 for _ in range(5):
  if target['type']=='commit':return target['sha']
  need(target['type']=='tag','Unexpected tag object')
  target=repo('/git/tags/'+target['sha'])['object']
 raise RuntimeError('Nested tag chain unsupported, stop')
def npm_view(spec,env):
 # Scope and version are generated from exact approved roster, no arbitrary input.
 r=subprocess.run(['npm','view',spec,'dist.integrity','--json','--registry='+REGISTRY],cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=120)
 if r.returncode==0:
  value=json.loads(r.stdout);need(isinstance(value,str) and value.startswith('sha512-'),'Unexpected registry integrity response')
  return value
 log=r.stdout+'\n'+r.stderr
 # Explicit denied/auth/rate/transport responses are never classified as absence.
 if re.search(r'\b(?:E401|E403|E429|ENEEDAUTH|ETIMEDOUT|ECONNRESET)\b|\b(?:401|403|429)\b',log,re.I):
  raise RuntimeError('GitHub npm registry authorization/rate/transport failure; halt all publication')
 if re.search(r'\bE404\b|\b404 Not Found\b',log,re.I):return None
 raise RuntimeError('Unexpected registry response; halt all publication')
def public_package(slug,owner_kind):
 r=api('/'+owner_kind+'/'+OWNER+'/packages/npm/'+quote(slug,safe=''))
 need(r.get('package_type')=='npm' and r.get('name') in (slug,'@'+OWNER+'/'+slug) and r.get('visibility')=='public','Package visibility/identity not verified public; stop')
 return r['id']
def expected_release_assets(row):
 return {p.name:{'size':p.stat().st_size,'digest':'sha256:'+sha(p.read_bytes())} for p in row['assets']}
def release_match(r,row,published=True):
 need(r.get('tag_name')==row['tag'],'Release tag mismatch')
 need(not r.get('prerelease') and bool(r.get('draft'))== (not published),'Unexpected existing draft/prerelease; preserve')
 if published:need(tag_sha(row['tag'])==os.environ['EXPECTED_SHA'],'Release tag target differs; preserve')
 else:need(r.get('target_commitish')==os.environ['EXPECTED_SHA'],'Draft release target differs')
 actual={a['name']:{'size':a['size'],'digest':a.get('digest')} for a in r.get('assets',[])}
 need(len(actual)==len(r.get('assets',[])) and actual==expected_release_assets(row),'Existing/created release assets differ or missing digest; preserve and stop')
 need(all(a.get('state')=='uploaded' for a in r['assets']),'Release asset not uploaded')
def delay():time.sleep(2.1)
def main():
 need(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_EVENT_NAME')=='workflow_dispatch' and os.environ.get('GITHUB_REF')=='refs/heads/main','Only manually dispatched main may publish')
 need(os.environ.get('GITHUB_REPOSITORY','').lower()==REPO and os.environ.get('CONFIRMATION')=='publish-github-only-immutable','Explicit repository and confirmation required')
 expected=os.environ['EXPECTED_SHA'];need(re.fullmatch(r'[0-9a-f]{40}',expected) and expected==os.environ['GITHUB_SHA']==cmd(['git','rev-parse','HEAD']).strip(),'Exact main SHA mismatch')
 need(os.environ.get('NODE_AUTH_TOKEN') and os.environ.get('GH_TOKEN'),'Authenticated GitHub Actions token required')
 start,count=os.environ['BATCH_START'],os.environ['BATCH_COUNT']
 need(re.fullmatch(r'[1-9][0-9]*',start) and re.fullmatch(r'[1-9][0-9]*',count),'Invalid bounded batch');start,count=int(start),int(count)
 need(1<=start<=203 and 1<=count<=20 and start+count-1<=203,'Batch is 1–20 entries within approved203')
 head()
 for envkey,workflow in [('ARCHIVE_RUN_ID','mintcoil-archive-gate.yml'),('CI_RUN_ID','ci.yml'),('CODEQL_RUN_ID','codeql.yml'),('PAGES_RUN_ID','pages.yml')]:
  run_gate(os.environ[envkey],workflow)
 need(repo('/code-scanning/alerts?state=open&per_page=1')==[],'Open CodeQL alert or unavailable alert verification; stop')
 owner=api('/users/'+OWNER);owner_kind='orgs' if owner.get('type')=='Organization' else 'users'
 need(owner.get('login','').lower()==OWNER,'GitHub owner identity mismatch')
 with tempfile.TemporaryDirectory(prefix='mintcoil-publish-',dir=os.environ['RUNNER_TEMP']) as tmpstr:
  tmp=Path(tmpstr);gate=tmp/'gate';gate.mkdir()
  cmd(['gh','run','download',os.environ['ARCHIVE_RUN_ID'],'--repo',REPO,'--name','mintcoil-offline-gate-'+expected,'--dir',str(gate)])
  marker=readjson(gate/'verification.json')
  need(marker=={'format':'mintcoil-github-offline-gate/1','sourceSha':expected,'runId':os.environ['ARCHIVE_RUN_ID'],'sourceAuditSha256':sha(AUDIT.read_bytes()),'approvalSha256':sha(APPROVAL.read_bytes()),'checksumManifestSha256':sha((gate/'SHA256SUMS').read_bytes()),'archiveCount':203,'runtimeByteChecks':404,'cleanOfflineInstalls':203,'runtimeEvaluated':False,'registryAccess':False},'Read-only gate evidence mismatches exact approved source')
  output=tmp/'build'
  cmd([sys.executable,str(ROOT/'scripts/build-mintcoil-github.py'),'--source',str(ROOT),'--audit',str(AUDIT),'--approval',str(APPROVAL),'--output',str(output)])
  folder=output/'github'/OWNER
  need((folder/'SHA256SUMS').read_bytes()==(gate/'SHA256SUMS').read_bytes(),'Archive bytes changed since clean offline install gate')
  approval=readjson(APPROVAL);slugs=approval['eligible']+['mintcoil-arcade-controls']
  need(len(slugs)==203 and len(set(slugs))==203 and not approval['held'] and set(x.name for x in output.iterdir())=={'github'},'Unexpected approved candidate roster')
  sums={rel:digest for digest,rel in (line.split('  ',1) for line in (folder/'SHA256SUMS').read_text().splitlines())}
  need(len(sums)==203,'Unexpected checksum manifest')
  rows=[]
  for slug in slugs[start-1:start-1+count]:
   need(re.fullmatch(r'mintcoil-[a-z][a-z0-9-]+',slug),'Invalid approved slug')
   name='@'+OWNER+'/'+slug;filename=OWNER+'-'+slug+'-0.1.0.tgz';rel='archives/'+filename;archive=folder/rel
   data=archive.read_bytes();ev=readjson(folder/'evidence'/filename.replace('.tgz','.json'))
   need(sha(data)==sums[rel]==ev['sha256'] and ev['package']==name and ev['version']=='0.1.0' and ev['registry']==REGISTRY and ev['destination']=='github','Archive evidence mismatch')
   evidence=tmp/(filename+'.evidence.json');checksum=tmp/(filename+'.sha256')
   checksum.write_text(sha(data)+'  '+filename+'\n')
   evidence.write_text(json.dumps({'format':'mintcoil-original-package-release/1','sourceSha':expected,'registryIntegrity':integrity(data),'candidate':ev},sort_keys=True,indent=2)+'\n')
   tag='v0.1.0' if slug=='mintcoil-arcade-controls' else slug+'-v0.1.0'
   rows.append({'slug':slug,'name':name,'spec':name+'@0.1.0','archive':archive,'tag':tag,'integrity':integrity(data),'assets':[archive,checksum,evidence]})
  # Isolated npm configuration: token placeholder expanded by npm; no inherited home/config or alternate registry.
  user=tmp/'npmrc';glob=tmp/'global-npmrc';glob.touch()
  user.write_text('@'+OWNER+':registry='+REGISTRY+'\nregistry='+REGISTRY+'\n//npm.pkg.github.com/:_authToken=${NODE_AUTH_TOKEN}\nfetch-retries=0\naudit=false\nfund=false\nupdate-notifier=false\n')
  user.chmod(0o600)
  env={k:v for k,v in os.environ.items() if not k.lower().startswith('npm_config_') and k not in ('GH_TOKEN','GITHUB_TOKEN')}
  env.update({'NPM_CONFIG_USERCONFIG':str(user),'NPM_CONFIG_GLOBALCONFIG':str(glob),'NPM_CONFIG_REGISTRY':REGISTRY,'NPM_CONFIG_CACHE':str(tmp/'npm-cache'),'NPM_CONFIG_FETCH_RETRIES':'0','NPM_CONFIG_AUDIT':'false','NPM_CONFIG_FUND':'false','NPM_CONFIG_UPDATE_NOTIFIER':'false','NPM_CONFIG_PREFER_ONLINE':'true'})
  # Preflight every selected package and named release BEFORE any write.
  for row in rows:
   existing=npm_view(row['spec'],env)
   need(existing is None or existing==row['integrity'],'Existing registry version differs; preserve and halt')
   row['existing']=existing is not None
   if row['existing']:public_package(row['slug'],owner_kind)
   r=repo('/releases/tags/'+quote(row['tag'],safe=''),allow404=True)
   existing_tag=tag_sha(row['tag'])
   if r is not None:
    release_match(r,row);need(row['existing'],'Release already exists but registry version absent; stop')
   elif existing_tag is not None:
    need(existing_tag==expected,'Existing tag points at other commit; preserve')
   row['release_exists']=r is not None
  print(f'PASS preflight {len(rows)} exact candidates; all existing versions matched, no writes yet',flush=True)
  head()
  for row in rows:
   head()
   if not row['existing']:
    # Recheck to catch an external publication since preflight; no overwrite.
    current=npm_view(row['spec'],env)
    if current is not None:
     need(current==row['integrity'],'Version appeared with other integrity; halt')
    else:
     result=subprocess.run(['npm','publish',str(row['archive']),'--registry='+REGISTRY,'--access=public','--ignore-scripts'],cwd=ROOT,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,timeout=180)
     need(result.returncode==0,'GitHub registry publication failed; halt all writes, no retry')
     delay()
   need(npm_view(row['spec'],env)==row['integrity'],'Registry verification failed; stop, no retry')
   pkgid=public_package(row['slug'],owner_kind)
   print('Verified public GitHub package and exact SHA512:',row['spec'],'package-id',pkgid,flush=True)
   if row['release_exists']:continue
   # A racing release or incompatible tag must not be changed or replaced.
   head()
   need(repo('/releases/tags/'+quote(row['tag'],safe=''),allow404=True) is None,'Release appeared after preflight; preserve')
   need(tag_sha(row['tag']) in (None,expected),'Tag changed; preserve')
   title=('Mintcoil Arcade Controls — v0.1.0' if row['slug']=='mintcoil-arcade-controls' else row['slug']+' — v0.1.0')
   notes='Original standalone code and verified embedded original artwork. Exact reviewed source: '+expected+'. GitHub Packages integrity verified: '+row['integrity']+'. Archive, SHA256 and source evidence attached. No public npm publication performed.'
   draft=repo('/releases',method='POST',body={'tag_name':row['tag'],'target_commitish':expected,'name':title,'body':notes,'draft':True,'prerelease':False})
   need(draft['draft'] and draft['tag_name']==row['tag'] and draft['target_commitish']==expected,'Draft creation mismatch; stop')
   rid=str(draft['id']);delay()
   for asset_path in row['assets']:
    raw=asset_path.read_bytes()
    uploaded=api('/repos/'+REPO+'/releases/'+rid+'/assets?name='+quote(asset_path.name,safe=''),method='POST',body=raw,asset=True)
    need(uploaded['name']==asset_path.name and uploaded['size']==len(raw) and uploaded.get('digest')=='sha256:'+sha(raw) and uploaded.get('state')=='uploaded','Release asset digest mismatch; preserve draft and stop')
    delay()
   release_match(repo('/releases/'+rid),row,published=False)
   head()
   final=repo('/releases/'+rid,method='PATCH',body={'draft':False,'make_latest':'false'})
   need(final['id']==int(rid),'Publish response mismatch')
   release_match(final,row)
   print('Verified public release and three exact assets:',row['tag'],flush=True);delay()
  print(f'PASS immutable GitHub-only batch {start}–{start+count-1}',flush=True)
if __name__=='__main__':main()
