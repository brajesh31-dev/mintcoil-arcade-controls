#!/usr/bin/env python3
"""Build the public gallery without modifying original runtime or artwork.
Create canonical static deep links from the existing query-demo, preserving its DOM/visual behavior.
"""
import html,json,re,shutil
from pathlib import Path
from xml.etree.ElementTree import Element,SubElement,tostring
root=Path(__file__).resolve().parents[1]
out=root/'_site'
base='https://brajesh31-dev.github.io/mintcoil-arcade-controls/'
catalog=(root/'catalog.js').read_text()
m=re.fullmatch(r'\s*export const TARGET=(\d+);\s*export const ITEMS=(\[.*\]);\s*',catalog,re.S)
assert m,'catalog format'
items=json.loads(m.group(2));assert len(items)==int(m.group(1))==202 and len({x['slug'] for x in items})==202
assert not out.exists(),'dedicated fresh output required'
out.mkdir()
for name in ('gallery.css','gallery.js','catalog.js'):
    shutil.copy2(root/name,out/name)
for name in ('controls','docs','assets'):
    shutil.copytree(root/name,out/name)
def meta(title,description,url,image=None):
    e=lambda value: html.escape(value,quote=True)
    content=[f'<link rel="canonical" href="{e(url)}">',f'<meta name="description" content="{e(description)}">',f'<meta property="og:title" content="{e(title)}">',f'<meta property="og:description" content="{e(description)}">',f'<meta property="og:url" content="{e(url)}">','<meta property="og:type" content="website">','<meta name="twitter:card" content="summary">']
    if image:content.append(f'<meta property="og:image" content="{e(base+image)}">')
    return ''.join(content)
def insert_head(source,extra):
    assert source.count('</head>')==1
    return source.replace('</head>',extra+'</head>',1)
source=(root/'index.html').read_text()
home=insert_head(source,meta('Mintcoil Arcade – 202 playable interface controls','Original illustrated arcade controls that respond to real native input, keyboard, motion and touch. Explore 202 zero-dependency controls.',base,'assets/arcade-hero.webp'))
(out/'index.html').write_text(home)
demo=(root/'demo.html').read_text()
(out/'demo.html').write_text(insert_head(demo,'<meta name="robots" content="noindex,follow">'))
query="new URL(location.href).searchParams.get('control')"
assert demo.count(query)==1
urls=[base]
for item in items:
    slug=item['slug'];assert re.fullmatch(r'mintcoil-[a-z0-9-]+',slug) and item['tag']==slug
    assert (root/'controls'/f'{slug}.js').is_file()
    relative='demos/'+slug+'/'
    url=base+relative
    page=demo.replace(query,json.dumps(slug),1)
    title=item['title']+' · Mintcoil Arcade'
    page=re.sub(r'<title>.*?</title>',lambda _: '<title>'+html.escape(title)+'</title>',page,count=1)
    # The original inline module resolves its catalog and source-relative paths from this base.
    page=page.replace('<head>','<head><base href="../../">',1)
    page=insert_head(page,meta(title,item['description'],url,'assets/'+item['art'][0]))
    target=out/relative;target.mkdir(parents=True)
    (target/'index.html').write_text(page)
    urls.append(url)
sitemap=Element('urlset',{'xmlns':'http://www.sitemaps.org/schemas/sitemap/0.9'})
for url in urls:SubElement(SubElement(sitemap,'url'),'loc').text=url
(out/'sitemap.xml').write_bytes(tostring(sitemap,encoding='utf-8',xml_declaration=True))
(out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n')
(out/'404.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>Control not found · Mintcoil Arcade</title><link rel="stylesheet" href="'+base+'gallery.css"></head><body><main><h1>Control not found.</h1><p><a href="'+base+'">Return to the Mintcoil arcade</a></p></main></body></html>')
(out/'.nojekyll').touch()
assert len(urls)==len(set(urls))==203
# Verify exact original runtime and artwork bytes in final artifact.
for name in ('controls','assets'):
    for source in (root/name).rglob('*'):
        if source.is_file():assert source.read_bytes()==(out/source.relative_to(root)).read_bytes()
print('Built 203 canonical routes, 202 standalone demos, sitemap, robots and noindex legacy/404; runtime and artwork unchanged.')
