# -*- coding: utf-8 -*-
"""Apply the 2026-12-15 literature set to the plant database.

Two edits only, both additive:
  1. append 2315 @article entries to bibliography.bibtex (sorted block at EOF)
  2. merge each new REF id into its plant's `references[]` bucket (textual patch)

Deliberately NOT done: no indication/action/contraindication wiring, so no
evidence score moves. See integration report for why.
"""
import json,re,sys,io,os,collections
sys.stdout=io.TextIOWrapper(sys.stdout.buffer,encoding='utf-8',errors='replace')
W='C:/Users/rsera/AppData/Local/Temp/claude/s/320224073612/scratchpad/work/'
DB='C:/Users/rsera/Desktop/Omnia Sana/plant-database/'
DRY='--apply' not in sys.argv

newbib=open(W+'new_entries.bibtex',encoding='utf-8').read().rstrip('\n')
wiring=json.load(open(W+'wiring.json',encoding='utf-8'))
man=json.load(open(W+'integration_manifest.json',encoding='utf-8'))

# ---- 1. bibliography ---------------------------------------------------------
BIB=DB+'bibliography.bibtex'
cur=open(BIB,encoding='utf-8').read()
new_refs={re.search(r'REF-\d+',m).group(0) for m in re.findall(r'note\s+=\s+\{REF-\d+\}',newbib)}
cur_refs=set(re.findall(r'REF-\d+',cur))
clash=new_refs&cur_refs
new_keys=set(re.findall(r'^@article\{([^,]+),',newbib,re.M))
cur_keys=set(re.findall(r'^@\w+\{([^,]+),',cur,re.M))
kclash=new_keys&cur_keys
print('bibliography  : %d entries now, +%d new'%(len(cur_keys),len(new_keys)))
print('  REF id clashes with existing :',len(clash))
print('  citation key clashes         :',len(kclash))
assert not clash and not kclash, 'REFUSING: id/key collision'
out=cur.rstrip('\n')+'\n\n'+newbib+'\n'

# ---- 2. plant references[] ---------------------------------------------------
BLOCK=re.compile(r'^(references:[ \t]*\n)((?:- REF-\d+[ \t]*\n)*)',re.M)
def refkey(r): return int(r.split('-')[1])
touched=0; added_total=0; plantedits={}
for pid,refs in sorted(wiring.items()):
    f=DB+'plants/'+pid.replace('-','_')+'.yaml'
    if not os.path.exists(f):
        # id -> filename is scientific_name based; resolve via scan
        import glob,yaml
        cand=[g for g in glob.glob(DB+'plants/*.yaml')
              if yaml.safe_load(open(g,encoding='utf-8')).get('id')==pid]
        assert cand, 'no file for plant id '+pid
        f=cand[0]
    txt=open(f,encoding='utf-8').read()
    m=BLOCK.search(txt)
    assert m, 'no references block in '+f
    have=re.findall(r'- (REF-\d+)',m.group(2))
    merged=sorted(set(have)|set(refs),key=refkey)
    added=len(merged)-len(have)
    body=''.join('- %s\n'%r for r in merged)
    newtxt=txt[:m.start()]+m.group(1)+body+txt[m.end():]
    plantedits[f]=newtxt
    touched+=1; added_total+=added
print('plants        : %d files, +%d ref ids into references[]'%(touched,added_total))

if DRY:
    print('\nDRY RUN - nothing written. Re-run with --apply')
else:
    open(BIB,'w',encoding='utf-8',newline='\n').write(out)
    for f,t in plantedits.items():
        open(f,'w',encoding='utf-8',newline='\n').write(t)
    print('\nWRITTEN: bibliography.bibtex + %d plant files'%len(plantedits))
