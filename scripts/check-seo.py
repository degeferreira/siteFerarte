"""Validate the built multilingual site's discovery and contact essentials.

Usage: python3 scripts/check-seo.py public
Uses only Python's standard library; runs before GitHub Pages publication.
"""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import json
import sys
import xml.etree.ElementTree as ET

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.elements=[]; self.ids=set(); self.schema=[]; self.json_buffer=None
        self.titles=[]; self.title_buffer=None
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a=dict(attrs);self.elements.append((tag,a))
        if a.get('id'): self.ids.add(a['id'])
        if tag=='script' and a.get('type')=='application/ld+json':self.json_buffer=''
        if tag=='title':self.title_buffer=''
    def handle_data(self,data):
        if self.json_buffer is not None:self.json_buffer+=data
        if self.title_buffer is not None:self.title_buffer+=data
    def handle_endtag(self,tag):
        if tag=='script' and self.json_buffer is not None:
            self.schema.append(json.loads(self.json_buffer));self.json_buffer=None
        if tag=='title' and self.title_buffer is not None:
            self.titles.append(self.title_buffer);self.title_buffer=None
    def select(self,tag,**attrs):
        return [a for t,a in self.elements if t==tag and all(a.get(k)==v for k,v in attrs.items())]

def check(directory):
    pages={lang:Page((directory/path/'index.html').read_text()) for lang,path in [('pt-BR',''),('en','en'),('fr','fr')]}
    base=pages['pt-BR'].select('link',rel='canonical')[0]['href']
    origin=urlsplit(base);basepath=origin.path
    expected={'pt-BR':base,'en':base+'en/','fr':base+'fr/','x-default':base}
    titles=set()
    for lang,page in pages.items():
        assert page.select('html')[0]['lang']==lang
        assert len(page.titles)==1 and page.titles[0] not in titles
        titles.add(page.titles[0])
        assert len(page.select('h1'))==1
        assert len(page.select('link',rel='canonical'))==1
        assert page.select('link',rel='canonical')[0]['href']==expected[lang]
        assert 50<=len(page.select('meta',name='description')[0]['content'])<=180
        assert 'noindex' not in page.select('meta',name='robots')[0]['content']
        alternates={a['hreflang']:a['href'] for a in page.select('link',rel='alternate')}
        assert alternates==expected,(lang,alternates)
        assert page.select('meta',property='og:url')[0]['content']==expected[lang]
        assert page.select('meta',property='og:image')[0]['content'].startswith(base)
        assert len(page.select('details'))==3
        assert len(page.schema)==1
        graph=page.schema[0]['@graph']
        business=next(o for o in graph if o['@type']=='HomeAndConstructionBusiness')
        assert business['telephone']=='+552420176714'
        assert business['address']['postalCode']=='25740-360'
        assert len(business['contactPoint'])==2
        photos=[o for o in graph if o['@type']=='ImageObject']
        assert len(photos)==6 and len(business['image'])==6
        assert len(business['hasOfferCatalog']['itemListElement'])==3
        for image in photos:
            assert image['caption'] and image['width']>0 and image['height']>0
        for tag,a in page.elements:
            if tag=='img' and a.get('src'):
                assert a.get('alt') and a.get('width') and a.get('height')
            for attribute in (['src'] if tag in ['img','script'] else ['href'] if tag in ['a','link'] else []):
                href=a.get(attribute,'');u=urlsplit(href)
                if href.startswith('#'):
                    assert href[1:] in page.ids,(lang,href)
                elif u.scheme in ['',origin.scheme] and u.netloc in ['',origin.netloc] and u.path:
                    path=unquote(u.path)
                    assert path.startswith(basepath),(lang,path)
                    local=directory/path[len(basepath):]
                    assert local.exists(),(lang,href,local)
                    if u.fragment and u.path==urlsplit(expected[lang]).path:
                        assert u.fragment in page.ids
        assert page.select('a',href='tel:+552420176714')
        assert len([a for a in page.select('a') if a.get('href','').startswith('https://wa.me/')])==2
    tree=ET.parse(directory/'sitemap.xml');ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9','i':'http://www.google.com/schemas/sitemap-image/1.1'}
    entries=tree.findall('s:url',ns)
    assert {e.find('s:loc',ns).text for e in entries}==set(expected.values())
    for entry in entries:
        assert len(entry.findall('i:image/i:loc',ns))==6
        assert entry.find('s:lastmod',ns) is None # Do not invent modification dates.
    assert 'Sitemap: '+base+'sitemap.xml' in (directory/'robots.txt').read_text()
    print('SEO OK: PT/EN/FR, canonical, hreflang, metadata, local links, photos, sitemap and business data.')

if __name__=='__main__':check(Path(sys.argv[1] if len(sys.argv)>1 else 'public'))
