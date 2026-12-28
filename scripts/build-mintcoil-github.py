#!/usr/bin/env python3
"""Strict offline original-source package candidates; explicit audited rights decision required."""
import argparse, gzip, hashlib, io, json, re, tarfile
from pathlib import Path
VARIANTS=(('github','brajesh31-dev','https://npm.pkg.github.com'),)
def need(ok,msg):
    if not ok:raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def jb(obj):return (json.dumps(obj,indent=2,ensure_ascii=False)+'\n').encode()
def load(path):return json.loads(path.read_bytes())
def read_exact(source,rel,hash_):
    p=source/rel;need(p.is_file() and not p.is_symlink(),'not a regular source file '+rel)
    data=p.read_bytes();need(sha(data)==hash_,'source digest mismatch '+rel);return data
def pack(files):
    raw=io.BytesIO()
    with tarfile.open(fileobj=raw,mode='w',format=tarfile.USTAR_FORMAT) as tar:
        for name,data in sorted(files.items()):
            h=tarfile.TarInfo('package/'+name);h.size=len(data);h.mode=0o644;h.mtime=h.uid=h.gid=0;h.uname=h.gname='';tar.addfile(h,io.BytesIO(data))
    out=io.BytesIO()
    with gzip.GzipFile(filename='',mode='wb',fileobj=out,mtime=0,compresslevel=9) as z:z.write(raw.getvalue())
    return out.getvalue()
def source_state(source,audit_path,approval_path):
    audit=load(audit_path);approval=load(approval_path)
    need(audit.get('format')=='mintcoil-static-source-audit/1','static audit schema')
    need(audit.get('baseline')=='2ccced1','baseline')
    need(approval.get('format')=='mintcoil-original-rights-approval/1' and approval.get('sourceAuditSha256')==sha(audit_path.read_bytes()),'explicit root audited approval hash required')
    need(approval.get('embeddedOriginalArtApproved') is True,'embedded original art requires root approval')
    need(approval.get('originalCodeApproved') is True,'original code requires root approval')
    roster=audit['originalControls'];need(len(roster)==202 and len({x['slug'] for x in roster})==202,'roster')
    approved=approval['eligible'];held=approval['held']
    need(isinstance(approved,list) and isinstance(held,list),'approval roster')
    good=set(approved);bad={x['slug'] for x in held}
    need(len(good)==len(approved) and len(bad)==len(held) and not good&bad and good|bad=={x['slug'] for x in roster},'exact eligibility partition required')
    need(all(isinstance(x.get('reason'),str) and x['reason'] for x in held),'held reasons required')
    read_exact(source,'catalog.js',audit['catalogSha256'])
    # Source manifest may receive deliberate private/metadata edits: pin source JS and catalog, not mutable source packaging metadata.
    source_manifest=load(source/'package.json')
    need(source_manifest['name']=='@brajesh31-dev/mintcoil-arcade-controls' and source_manifest['version']==audit['version'],'source identity')
    need(source_manifest['exports']=={'./'+c['slug']:'./'+c['sourcePath'] for c in roster},'source export allowlist changed')
    license=read_exact(source,'LICENSE',audit['licenseSha256']);notice=read_exact(source,'NOTICE.md',audit['noticeSha256'])
    originals={}
    for c in roster:
        slug=c['slug'];need(re.fullmatch(r'mintcoil-[a-z][a-z0-9-]+',slug) is not None and c['sourcePath']=='controls/'+slug+'.js','invalid source path')
        data=read_exact(source,c['sourcePath'],c['sha256']);need(len(data)==c['bytes'],'source bytes')
        for art in c['embeddedArt']:
            need(art['mime']=='webp' and all(sha((source/'assets'/file).read_bytes())==art['sha256'] for file in art['sourceAssets']),'art source digest')
        originals[slug]=data
    return audit,approval,[c for c in roster if c['slug'] in good],originals,license,notice
def plans(controls):
    return [(c['slug'],[c],False) for c in controls]+[('mintcoil-arcade-controls',controls,True)]
def readme(name,version,controls,umbrella):
    lines=['# '+name,'','Original code-only source candidate '+version+'. This archive is offline preparation, not proof of registry publication.','',
           'This native custom-element package contains exact original single-file ES modules with original embedded WebP artwork approved for redistribution, not external art files or a gallery. It has no runtime dependencies. The original MIT license and original project notice are included.','',
           'Load a standalone module in a browser document using a module script or an application bundler; define the matching native element in the consumer-owned DOM. These modules require a DOM, not server-side execution. The umbrella provides explicit per-control import paths, not an import-all entry.','',
           'The original source may implement optional short nonmusical contact effects, caller-controlled local data, local file selection, local export, clipboard, or local storage. These interfaces are opt-in consumer actions; installation verification does not evaluate modules, play audio, process files, touch clipboard, write user storage, export anything, or connect to services. No real payments or external messages.','',
           '## Included controls','']
    for c in controls:
        slug=c['slug'];lines.extend(['- `'+slug+'`: '+c['description']+' Import subpath: `'+('./'+slug if umbrella else '.')+'`.'])
    lines.extend(['','Original source repository: https://github.com/brajesh31-dev/mintcoil-arcade-controls','','LICENSE and NOTICE.md preserve original rights boundaries. No external media/HTML/gallery assets packaged.',''])
    return '\n'.join(lines).encode()
def package_file_plan(base,controls,umbrella,scope,registry,audit,originals,license,notice):
    name='@'+scope+'/'+base;version=audit['version'];files={'LICENSE':license,'NOTICE.md':notice};exports={}
    for c in controls:
        slug=c['slug'];entry=('controls/' if umbrella else '')+slug+'.js';files[entry]=originals[slug]
        exports['./'+slug if umbrella else '.']='./'+entry
    files['README.md']=readme(name,version,controls,umbrella)
    manifest={'name':name,'version':version,'type':'module','description':'Original dependency-free Mintcoil native arcade controls (approved embedded original artwork). ' if umbrella else controls[0]['description'],'license':'MIT','exports':exports,'files':sorted(files),'repository':{'type':'git','url':'git+https://github.com/brajesh31-dev/mintcoil-arcade-controls.git'},'publishConfig':{'registry':registry,'access':'public'}}
    files['package.json']=jb(manifest);return files,manifest
def build(source,audit_path,approval_path,output):
    audit,approval,controls,originals,license,notice=source_state(source,audit_path,approval_path)
    need(controls,'no eligible source controls')
    need(not output.exists() or output.is_dir() and not any(output.iterdir()),'fresh output only');output.mkdir(parents=True,exist_ok=True)
    rows=[]
    for dest,scope,registry in VARIANTS:
        folder=output/dest/scope;(folder/'archives').mkdir(parents=True);(folder/'evidence').mkdir()
        checks=[]
        for base,items,umbrella in plans(controls):
            files,manifest=package_file_plan(base,items,umbrella,scope,registry,audit,originals,license,notice)
            data=pack(files);file=scope+'-'+base+'-'+audit['version']+'.tgz';rel='archives/'+file
            (folder/rel).write_bytes(data)
            evidence={'package':manifest['name'],'version':manifest['version'],'registry':registry,'destination':dest,'sourceAuditSha256':sha(audit_path.read_bytes()),'approvalSha256':sha(approval_path.read_bytes()),'archive':rel,'sha256':sha(data),'bytes':len(data),'publication':'not-performed','runtimeDependencies':0,'controls':[c['slug'] for c in items],'held':approval['held'],'files':[{'path':p,'sha256':sha(v),'bytes':len(v)} for p,v in sorted(files.items())],'originalSources':[{'sourcePath':c['sourcePath'],'archivePath':('controls/' if umbrella else '')+c['slug']+'.js','sha256':c['sha256'],'bytes':c['bytes'],'embeddedArt':c['embeddedArt']} for c in items],'exports':manifest['exports']}
            (folder/'evidence'/file.replace('.tgz','.json')).write_bytes(jb(evidence));checks.append(evidence['sha256']+'  '+rel);rows.append(evidence)
        (folder/'SHA256SUMS').write_text('\n'.join(sorted(checks))+'\n')
    print(f'Prepared {len(rows)} offline candidates, {len(controls)} eligible controls + umbrella per destination. No registry calls.')
    return rows
def args():
    p=argparse.ArgumentParser()
    for name in ('source','audit','approval','output'):p.add_argument('--'+name,required=True,type=Path)
    a=p.parse_args();return tuple(getattr(a,n).resolve() for n in ('source','audit','approval','output'))
if __name__=='__main__':build(*args())
