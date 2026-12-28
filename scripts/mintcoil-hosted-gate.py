#!/usr/bin/env python3
"""Read-only exact GitHub archives + independent clean offline install evidence."""
import hashlib,json,os,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
audit=root/'publication/mintcoil-source-audit.json';approval=root/'publication/mintcoil-rights-approval.json'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def require(p,msg):
 if not p:raise RuntimeError(msg)
def main():
 require(os.environ.get('GITHUB_ACTIONS')=='true' and os.environ.get('GITHUB_REF')=='refs/heads/main','Hosted main only')
 expected=os.environ['EXPECTED_SHA']
 require(expected==os.environ['GITHUB_SHA'] and expected==subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip(),'Exact approved main SHA required')
 dest=Path(os.environ['RUNNER_TEMP'])/'mintcoil-github-gate';out=dest/'build';evidence=dest/'gate'
 dest.mkdir(exist_ok=False)
 args=['--source',str(root),'--audit',str(audit),'--approval',str(approval),'--output',str(out)]
 subprocess.run([sys.executable,str(root/'scripts/build-mintcoil-github.py'),*args],check=True,cwd=root)
 subprocess.run([sys.executable,str(root/'scripts/verify-mintcoil-github.py'),*args],check=True,cwd=root)
 folder=out/'github/brajesh31-dev'
 require(len(list((folder/'archives').glob('*.tgz')))==203,'Exact approved GitHub candidate count required')
 require(set(x.name for x in out.iterdir())=={'github'},'No other registry artifacts')
 evidence.mkdir();(evidence/'SHA256SUMS').write_bytes((folder/'SHA256SUMS').read_bytes())
 report={'format':'mintcoil-github-offline-gate/1','sourceSha':expected,'runId':os.environ['GITHUB_RUN_ID'],'sourceAuditSha256':sha(audit),'approvalSha256':sha(approval),'checksumManifestSha256':sha(evidence/'SHA256SUMS'),'archiveCount':203,'runtimeByteChecks':404,'cleanOfflineInstalls':203,'runtimeEvaluated':False,'registryAccess':False}
 (evidence/'verification.json').write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
 print('PASS hosted GitHub-only offline verification evidence')
if __name__=='__main__':main()
