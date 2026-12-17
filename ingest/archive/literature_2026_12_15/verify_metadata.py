import json,re,unicodedata,collections,difflib
W='C:/Users/rsera/AppData/Local/Temp/claude/s/320224073612/scratchpad/work/'
P=json.load(open(W+'Papers.json',encoding='utf-8'))
F=json.load(open(W+'cache/pubmed_full.json',encoding='utf-8'))
C=json.load(open(W+'Checks.json',encoding='utf-8'))
CK={c['Paper ID']:c for c in C}

def nt(t):
    if not t: return ''
    t=unicodedata.normalize('NFKD',str(t)).replace('{','').replace('}','')
    t=re.sub(r'<[^>]+>','',t).lower()
    t=re.sub(r'\[|\]','',t)
    return ' '.join(re.sub(r'[^a-z0-9]+',' ',t).split())
def sim(a,b): return difflib.SequenceMatcher(None,a,b).ratio()

issues=collections.defaultdict(list)
rows=[]
for p in P:
    pid=p['Paper ID']; pmid=str(p.get('PubMed ID') or '')
    r={'pid':pid,'pmid':pmid,'flags':[]}
    rec=F.get(pmid) if pmid else None
    if pmid and (not rec or rec.get('__missing__')):
        r['flags'].append('pmid_unresolved'); rows.append(r); issues['pmid_unresolved'].append(pid); continue
    if not pmid:
        r['flags'].append('no_pmid'); issues['no_pmid'].append(pid)
    if rec:
        # title
        a,b=nt(p.get('Publication title')),nt(rec.get('title'))
        s=sim(a,b); r['title_sim']=round(s,3)
        if s<0.90:
            r['flags'].append('title_mismatch'); issues['title_mismatch'].append((pid,s,p.get('Publication title'),rec.get('title')))
        # year
        py=str(p.get('Year') or '').strip()
        ry=rec.get('year') or (re.search(r'\d{4}',rec.get('medlinedate','')) or [None])
        ry=rec.get('year') or (re.search(r'\d{4}',rec.get('medlinedate','')).group(0) if re.search(r'\d{4}',rec.get('medlinedate','')) else '')
        if py and ry and py!=ry:
            r['flags'].append('year_mismatch'); issues['year_mismatch'].append((pid,py,ry,rec.get('medlinedate')))
        # doi
        pd=str(p.get('DOI') or '').strip().lower(); rd=(rec.get('doi') or '').strip().lower()
        if pd and rd and pd!=rd:
            r['flags'].append('doi_mismatch'); issues['doi_mismatch'].append((pid,pd,rd))
        if pd and not rd: issues['doi_not_in_pubmed'].append((pid,pd))
        if not pd and rd: issues['doi_missing_in_sheet'].append((pid,rd))
        # pmc
        pc=str(p.get('PMC ID') or '').strip(); rc=(rec.get('pmc') or '').strip()
        if pc and rc and pc!=rc:
            r['flags'].append('pmc_mismatch'); issues['pmc_mismatch'].append((pid,pc,rc))
        if not pc and rc: issues['pmc_missing_in_sheet'].append((pid,rc))
        # journal
        pj=nt(p.get('Journal or proceedings')); rj=nt(rec.get('journal')); ri=nt(rec.get('iso'))
        if pj and not (sim(pj,rj)>0.85 or sim(pj,ri)>0.85 or pj in rj or pj in ri or rj in pj):
            r['flags'].append('journal_mismatch'); issues['journal_mismatch'].append((pid,p.get('Journal or proceedings'),rec.get('journal'),rec.get('iso')))
        # first author surname
        pa=str(p.get('Authors') or '')
        first_sheet=re.split(r'[ ,]',pa.strip())[0].lower() if pa.strip() else ''
        ra=rec.get('authors') or []
        first_pm=(ra[0].split()[0].lower() if ra and ra[0] else '')
        if first_sheet and first_pm and sim(nt(first_sheet),nt(first_pm))<0.8:
            r['flags'].append('author_mismatch'); issues['author_mismatch'].append((pid,pa[:50],'; '.join(ra[:2])))
        # species present in title/abstract?
        sp=str(p.get('Scientific name') or '').strip()
        hay=(rec.get('title','')+' '+rec.get('abstract','')+' '+' '.join(rec.get('mesh',[])))
        hayl=nt(hay)
        genus,_,epi=sp.partition(' ')
        epi=epi.split()[0] if epi else ''
        full_hit = nt(sp) in hayl
        abbr_hit = bool(epi) and bool(re.search(r'\b'+re.escape(genus[0].lower())+r'\s*\.?\s*'+re.escape(epi.lower())+r'\b',hayl))
        epi_hit = bool(epi) and re.search(r'\b'+re.escape(epi.lower())+r'\b',hayl)
        genus_hit = bool(re.search(r'\b'+re.escape(genus.lower())+r'\b',hayl))
        r['species']={'full':full_hit,'abbr':bool(abbr_hit),'epithet':bool(epi_hit),'genus':genus_hit}
        if not (full_hit or abbr_hit):
            if genus_hit and epi_hit: issues['species_partial'].append((pid,sp,rec.get('title','')[:70]))
            elif genus_hit: issues['species_genus_only'].append((pid,sp,rec.get('title','')[:70]))
            else: issues['species_absent'].append((pid,sp,rec.get('title','')[:70]))
            r['flags'].append('species_check')
        # evidence class vs pubtypes
        pt=set(rec.get('pubtypes',[]))
        ev=str(p.get('Evidence') or '')
        human_pt = bool(pt & {'Randomized Controlled Trial','Clinical Trial','Controlled Clinical Trial',
            'Clinical Trial, Phase I','Clinical Trial, Phase II','Clinical Trial, Phase III','Clinical Trial, Phase IV',
            'Observational Study','Case Reports','Multicenter Study','Pragmatic Clinical Trial','Equivalence Trial'})
        review_pt = bool(pt & {'Systematic Review','Meta-Analysis','Review'})
        sheet_human = ev=='Human study'
        r['pubtypes']=sorted(pt-{'Journal Article'})
        if human_pt and not sheet_human:
            issues['evid_human_pt_not_sheet'].append((pid,ev,sorted(pt-{'Journal Article'})))
            r['flags'].append('evidence_class')
        if sheet_human and not human_pt:
            issues['evid_sheet_human_no_pt'].append((pid,ev,sorted(pt-{'Journal Article'})))
        if review_pt and ev not in ('Review or synthesis',):
            issues['evid_review_pt'].append((pid,ev,sorted(pt&{'Systematic Review','Meta-Analysis','Review'})))
        # notice vs pubmed comments
        notice=str(p.get('Notice') or '')
        cc=rec.get('comments',[])
        cctypes={c[0] for c in cc if c[0]}
        has_corr = any('Erratum' in t or 'Correct' in t or 'Retract' in t or 'ExpressionOfConcern' in t for t in cctypes)
        r['cc']=sorted(cctypes)
        if has_corr and not notice: issues['notice_missing'].append((pid,sorted(cctypes)))
        if notice and not cc: issues['notice_unsupported'].append((pid,notice))
        if any('Retract' in t for t in cctypes): issues['RETRACTION'].append((pid,sorted(cctypes),rec.get('title','')[:60]))
    rows.append(r)

json.dump(rows,open(W+'verify_rows.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
json.dump({k:v for k,v in issues.items()},open(W+'verify_issues.json','w',encoding='utf-8'),ensure_ascii=False,indent=1,default=str)
print('=== VERIFICATION SUMMARY (%d rows) ==='%len(P))
for k in sorted(issues,key=lambda k:-len(issues[k])):
    print('  %-28s %5d'%(k,len(issues[k])))
clean=sum(1 for r in rows if not r['flags'])
print('\n  rows with NO flags: %d / %d (%.1f%%)'%(clean,len(rows),100*clean/len(rows)))
