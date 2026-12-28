#!/usr/bin/env python3
"""Independent clean offline installations and import-target resolution, never execute control code."""
import concurrent.futures, importlib.util, io, json, os, subprocess, tarfile, tempfile
from pathlib import Path, PurePosixPath
spec=importlib.util.spec_from_file_location('mintcoil_builder',Path(__file__).with_name('build-mintcoil-github.py'))
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
def tree(root):return sorted(x.relative_to(root).as_posix() for x in root.rglob('*') if x.is_file())
def inspect(data):
    files={}
    b.need(data[:2]==b'\x1f\x8b' and data[4:8]==b'\x00'*4,'gzip timestamp')
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz') as t:
        for member in t:
            p=PurePosixPath(member.name)
            b.need(member.isfile() and len(p.parts)>1 and p.parts[0]=='package' and '..' not in p.parts and str(p)==member.name,'unsafe tar member')
            b.need(member.uid==member.gid==member.mtime==0 and member.mode==0o644 and not member.uname and not member.gname,'unstable tar metadata')
            rel='/'.join(p.parts[1:]);b.need(rel not in files,'duplicate path')
            f=t.extractfile(member);data=f.read();b.need(len(data)==member.size,'member size')
            files[rel]=data
    b.need(list(files)==sorted(files),'tar entry ordering')
    return files
def clean_install(task,tmp):
    path,name,files,exports,control_count=task
    with tempfile.TemporaryDirectory(prefix='consumer-',dir=tmp) as sub:
        consumer=Path(sub);pkg=consumer/'package.json';pkg.write_text('{"name":"offline-test","version":"1.0.0","private":true}\n')
        user=consumer/'user.npmrc';glob=consumer/'global.npmrc';user.touch();glob.touch()
        env={**os.environ,'NPM_CONFIG_OFFLINE':'true','NPM_CONFIG_AUDIT':'false','NPM_CONFIG_REGISTRY':'http://127.0.0.1:9'}
        subprocess.run(['npm','install','--offline','--ignore-scripts','--no-audit','--no-fund','--no-update-notifier','--package-lock=false','--loglevel=error','--userconfig',str(user),'--globalconfig',str(glob),'--cache',str(consumer/'cache'),'--registry','http://127.0.0.1:9',str(path.resolve())],cwd=consumer,env=env,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        installed=consumer/'node_modules'/name
        b.need(tree(installed)==sorted(files),'installed inventory '+name)
        for p,data in files.items():b.need((installed/p).read_bytes()==data,'installed bytes '+name+' '+p)
        resolver=consumer/'resolve.mjs'
        resolver.write_text("""import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';const {name,root,exports}=JSON.parse(process.argv[2]);for(const [sub,target] of Object.entries(exports)){const spec=sub==='.'?name:name+'/'+sub.slice(2);if(fs.realpathSync(fileURLToPath(import.meta.resolve(spec)))!==fs.realpathSync(path.join(root,target)))throw Error('resolution '+spec);}
""")
        subprocess.run(['node',str(resolver),json.dumps({'name':name,'root':str(installed),'exports':exports})],cwd=consumer,check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        return control_count,len(exports),len(files)
def verify(source,audit_path,approval_path,output):
    audit,approval,controls,originals,license,notice=b.source_state(source,audit_path,approval_path)
    tasks=[];source_checks=0;export_checks=0
    for dest,scope,registry in b.VARIANTS:
        folder=output/dest/scope;expected_inventory=[];checks=[]
        for base,items,umbrella in b.plans(controls):
            name='@'+scope+'/'+base;filename=scope+'-'+base+'-'+audit['version']+'.tgz';rel='archives/'+filename
            path=folder/rel;data=path.read_bytes();files=inspect(data)
            expected_files={'LICENSE','NOTICE.md','README.md','package.json'}
            expected_exports={}
            expected_sources=[]
            for c in items:
                slug=c['slug'];entry=('controls/' if umbrella else '')+slug+'.js'
                expected_files.add(entry);expected_exports['./'+slug if umbrella else '.']='./'+entry
                b.need(files[entry]==originals[slug],'original runtime bytes mismatch '+slug)
                expected_sources.append({'sourcePath':c['sourcePath'],'archivePath':entry,'sha256':c['sha256'],'bytes':c['bytes'],'embeddedArt':c['embeddedArt']})
                source_checks+=1
            b.need(set(files)==expected_files,'archive exact allowlist '+name)
            b.need(files['LICENSE']==license and files['NOTICE.md']==notice,'original rights notices')
            manifest=json.loads(files['package.json'])
            b.need(manifest.get('name')==name and manifest.get('version')==audit['version'] and manifest.get('type')=='module' and manifest.get('license')=='MIT','identity')
            b.need(manifest.get('exports')==expected_exports,'export map')
            b.need(set(manifest.get('files',[]))==expected_files-{'package.json'},'manifest files')
            for field in ('private','dependencies','devDependencies','peerDependencies','optionalDependencies','bundledDependencies','bundleDependencies','scripts','bin'):
                b.need(field not in manifest,'unwanted manifest field '+field)
            b.need(manifest.get('publishConfig')=={'registry':registry,'access':'public'},'registry metadata')
            evidence_path='evidence/'+filename.replace('.tgz','.json');e=b.load(folder/evidence_path)
            b.need(e['package']==name and e['sha256']==b.sha(data) and e['bytes']==len(data) and e['archive']==rel and e['publication']=='not-performed','archive evidence')
            b.need(e['sourceAuditSha256']==b.sha(audit_path.read_bytes()) and e['approvalSha256']==b.sha(approval_path.read_bytes()),'audit evidence')
            b.need(e['originalSources']==expected_sources and e['exports']==expected_exports,'source/export evidence')
            b.need(e['files']==[{'path':p,'sha256':b.sha(v),'bytes':len(v)} for p,v in sorted(files.items())],'manifest evidence bytes')
            expected_inventory.extend([rel,evidence_path]);checks.append(e['sha256']+'  '+rel)
            tasks.append((path,name,files,expected_exports,len(items)));export_checks+=len(expected_exports)
        b.need(tree(folder)==sorted(expected_inventory+['SHA256SUMS']),'destination inventory')
        b.need((folder/'SHA256SUMS').read_text().splitlines()==sorted(checks),'destination checksum manifest')
    with tempfile.TemporaryDirectory(prefix='mintcoil-offline-verify-') as tmp:
        rebuilt=Path(tmp)/'replay';b.build(source,audit_path,approval_path,rebuilt)
        files=tree(output);b.need(files==tree(rebuilt),'replay inventory')
        for rel in files:b.need((output/rel).read_bytes()==(rebuilt/rel).read_bytes(),'non-deterministic replay '+rel)
        print(f'PASS exact {len(tasks)} tar allowlists; {source_checks} runtime byte checks; {len(files)} replay files byte-identical',flush=True)
        installed=payload=exports=file_checks=0
        with concurrent.futures.ThreadPoolExecutor(max_workers=6) as pool:
            for f in concurrent.futures.as_completed([pool.submit(clean_install,t,tmp) for t in tasks]):
                p,e,c=f.result();installed+=1;payload+=p;exports+=e;file_checks+=c
                if installed%50==0:print(f'PASS offline installs {installed}/{len(tasks)}',flush=True)
        b.need(installed==len(tasks) and payload==source_checks and exports==export_checks,'final count')
        print(f'PASS {installed} independent clean offline installs; {payload} installed original runtime byte matches; {exports} actual import resolutions; {file_checks} total installed file byte checks. No runtime evaluation or registry access.')
if __name__=='__main__':verify(*b.args())
