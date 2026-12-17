# -*- coding: utf-8 -*-
"""Generate BibTeX entries + plant wiring for the 2026-12-15 literature set."""
import json,re,sys,io,unicodedata,collections,os
import html as _html
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
W='C:/Users/rsera/AppData/Local/Temp/claude/s/320224073612/scratchpad/work/'
DB='C:/Users/rsera/Desktop/Omnia Sana/plant-database/'
P=json.load(open(W+'Papers.json',encoding='utf-8'))
C={c['Paper ID']:c for c in json.load(open(W+'Checks.json',encoding='utf-8'))}
F=json.load(open(W+'cache/pubmed_full.json',encoding='utf-8'))
X=json.load(open(W+'cache/crossref.json',encoding='utf-8'))
ST=json.load(open(W+'study_type_map.json',encoding='utf-8'))
BIBP=json.load(open(W+'bib_parsed.json',encoding='utf-8'))
PIDX=json.load(open(W+'plant_index.json',encoding='utf-8'))
bysci=PIDX['bysci']

existing_keys={e['key'] for e in BIBP}
START=5811

# ---------- helpers ----------
def clean_ws(s):
    s=str(s or '')
    if '&' in s:
        for _ in range(2): s=_html.unescape(s)
    return re.sub(r'\s+',' ',s).strip()

def strip_braces(s):
    """Abstracts/titles go in on ONE line with braces removed: the builders use
    regex, not a real BibTeX parser, so a stray } truncates the entry."""
    s=clean_ws(s)
    return s.replace('{','').replace('}','')

DASH=re.compile('[\u2013\u2014\u2012\u2015]')
def editorial(s):
    """Editorial prose (the `summary` field). House rule: no en/em dashes anywhere in
    copy or data - plain hyphen only. Abstracts and titles are verbatim and exempt."""
    s=strip_braces(s)
    s=DASH.sub('-',s)
    return s.strip()

def clean_title(t):
    t=str(t or '')
    for _ in range(2): t=_html.unescape(t)
    t=re.sub(r'<[^>]+>','',t)
    t=t.replace('\u2010','-').replace('\u201e','"').replace('\u201c','"').replace('\u201d','"')
    t=strip_braces(t)
    # PubMed wraps translated titles in [ ] and ends with .
    if t.startswith('[') and t.rstrip('.').endswith(']'): t=t.rstrip('.')[1:-1]
    t=re.sub(r'\.$','',t)
    return t.strip()

def clean_journal(pm_full,pm_iso,cr,sheet):
    for cand in (cr,pm_full,sheet,pm_iso):
        j=clean_ws(cand)
        if not j: continue
        j=re.sub(r'\s*:\s*(official journal|eCAM|IJPR|the official.*)$','',j,flags=re.I)
        j=re.sub(r'\s*\((?:London|New York|Lond|NY|Bristol|Oxford)[^)]*\)\s*$','',j)
        j=strip_braces(j).strip(' .,')
        if j: return j
    return ''

def fmt_authors_pubmed(auths):
    """PubMed gives 'Smith JA' -> 'Smith, J.A.'; join ', ' with ' and ' before the last,
    the dominant style in bibliography.bibtex (3709/4580 entries)."""
    out=[]
    for a in auths:
        a=clean_ws(a)
        if not a: continue
        m=re.match(r'^(.*?)\s+([A-Z\u00c0-\u017f]{1,4})$',a)
        if m:
            last,ini=m.group(1),m.group(2)
            out.append('%s, %s'%(last,'.'.join(list(ini))+'.'))
        else:
            out.append(a)          # collective name
    if not out: return ''
    if len(out)==1: return out[0]
    return ', '.join(out[:-1])+' and '+out[-1]

STOP={'the','a','an','of','in','on','and','for','with','from','to','by','its','their','new',
      'effects','effect','study','studies','evaluation','assessment','analysis','activity',
      'activities','potential','role','comparative','clinical','randomized','randomised','trial'}
def make_key(authors_raw, year, title, species, used):
    m=re.match(r'^([^,]+)',clean_ws(authors_raw) or '')
    last=m.group(1) if m else ''
    last=unicodedata.normalize('NFKD',last).encode('ascii','ignore').decode()
    last=re.sub(r'[^A-Za-z]','',last).lower() or 'anon'
    yr=re.sub(r'[^0-9]','',str(year))[:4] or 'nd'
    # keyword: species epithet, else first significant title word
    epi=''
    parts=clean_ws(species).split()
    if len(parts)>=2: epi=re.sub(r'[^a-z]','',parts[1].lower())
    kw=epi
    if not kw:
        for w in re.findall(r'[A-Za-z]+',clean_ws(title).lower()):
            if w not in STOP and len(w)>3: kw=w; break
    kw=unicodedata.normalize('NFKD',kw).encode('ascii','ignore').decode()
    kw=re.sub(r'[^a-z]','',kw)[:18] or 'study'
    base='%s%s%s'%(last,yr,kw)
    base=base[:60]
    k=base; n=1
    while k in used or k in existing_keys:
        n+=1; k='%s%s'%(base,n)
    used.add(k)
    return k

# ---------- build ----------
entries=[]; wiring=collections.defaultdict(list); report=[]
used=set()
# deterministic order: by paper id so REF ids are reproducible
order=sorted(P,key=lambda p:(str(p['Scientific name']),str(p['Paper ID'])))
ref_n=START
for p in order:
    pid=p['Paper ID']; pm=str(p.get('PubMed ID') or '')
    rec=F.get(pm) or {}
    doi=clean_ws(p.get('DOI')).lower()
    cr=X.get(doi) or {}
    if cr.get('__notfound__') or cr.get('__error__'): cr={}
    sci=clean_ws(p.get('Scientific name'))
    plant_id=bysci.get(sci.lower())
    title=clean_title(rec.get('title') or p.get('Publication title') or cr.get('title'))
    year=clean_ws(rec.get('year') or (cr.get('issued') or [''])[0] or p.get('Year'))
    if not year:
        mm=re.search(r'\d{4}',clean_ws(rec.get('medlinedate'))); year=mm.group(0) if mm else clean_ws(p.get('Year'))
    journal=clean_journal(rec.get('journal'),rec.get('iso'),cr.get('container'),p.get('Journal or proceedings'))
    authors=fmt_authors_pubmed(rec.get('authors') or []) or strip_braces(p.get('Authors'))
    volume=clean_ws(rec.get('volume') or cr.get('volume'))
    number=clean_ws(rec.get('issue') or cr.get('issue'))
    pages=clean_ws(rec.get('pages') or cr.get('page')).replace('--','-').replace('-','--') if (rec.get('pages') or cr.get('page')) else ''
    abstract=strip_braces(rec.get('abstract') or '')
    # `summary` = the workbook's reviewed finding plus its stated limits. CLAUDE.md:
    # `abstract` is the real published abstract only; editorial one-liners go here.
    bits=[editorial(p.get('Finding and limits')),editorial(p.get('Clinical limits'))]
    summary=' '.join(b for b in bits if b).strip()
    if summary and not summary.endswith('.'): summary+='.'
    st=ST[pid]
    key=make_key(authors,year,title,sci,used)
    ref='REF-%04d'%ref_n; ref_n+=1
    f=[]
    if authors: f.append(('author',authors))
    f.append(('title',title))
    if journal: f.append(('journal',journal))
    if year: f.append(('year',year))
    if volume: f.append(('volume',volume))
    if number: f.append(('number',number))
    if pages: f.append(('pages',pages))
    if doi: f.append(('doi',doi))
    if pm: f.append(('pmid',pm))
    f.append(('note',ref))
    f.append(('study_type',st))
    if summary: f.append(('summary',summary))
    if abstract: f.append(('abstract',abstract))
    width=max(len(k) for k,_ in f)
    body=',\n'.join('  %-*s = {%s}'%(width,k,v) for k,v in f)
    entries.append((key,'@article{%s,\n%s\n}'%(key,body)))
    if plant_id: wiring[plant_id].append(ref)
    report.append({'pid':pid,'ref':ref,'key':key,'plant':plant_id,'species':sci,'study_type':st,
                   'doi':doi,'pmid':pm,'year':year,'has_abstract':bool(abstract),
                   'has_summary':bool(summary),'title':title})

entries.sort(key=lambda t:t[0])
json.dump(report,open(W+'integration_manifest.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump({k:v for k,v in wiring.items()},open(W+'wiring.json','w',encoding='utf-8'),indent=1)
open(W+'new_entries.bibtex','w',encoding='utf-8').write('\n\n'.join(e for _,e in entries)+'\n')

print('entries generated      :',len(entries))
print('REF range              : REF-%04d .. REF-%04d'%(START,ref_n-1))
print('plants wired           :',len(wiring))
print('with abstract          :',sum(1 for r in report if r['has_abstract']))
print('with summary           :',sum(1 for r in report if r['has_summary']))
print('key collisions w/ exist:',len({k for k,_ in entries}&existing_keys))
print('duplicate new keys     :',len(entries)-len({k for k,_ in entries}))
print('rows missing plant id  :',sum(1 for r in report if not r['plant']))
print('study_type dist        :',dict(collections.Counter(r['study_type'] for r in report)))
print('\n--- first entry ---');print(entries[0][1][:900])
