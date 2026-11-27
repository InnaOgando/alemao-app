import re,sys,json
sys.path.insert(0,'/home/claude/course')
from days_a import D as A
from days_b import D as B
D={**A,**B}
LEX={}
for line in open('/home/claude/course/lex.txt',encoding='utf8'):
    line=line.rstrip('\n')
    if not line: continue
    k,v=line.split(':',1); pt,en=v.split('|'); LEX[k]=(pt,en)
missing=set()
def gloss(t,li):
    g={}
    for m in re.findall(r"[A-Za-zÄÖÜäöüß']+",t):
        k=m.lower()
        if k in LEX: g[k]=LEX[k][li]
        else: missing.add(k)
    return g
def build(lang):
    li=0 if lang=='pt' else 1
    out={}
    for day in sorted(D):
        v=D[day]; L={'day':day,'tip':v['tip'][li]}
        if 'review' in v:
            fr=[]
            for rd in v['review']:
                fs=D[rd].get('frases',[])
                if fs: fr+= [fs[0], fs[min(3,len(fs)-1)]] if day!=30 else [fs[(day+rd)%len(fs)]]
            L['review']=True
            L['frases']=[{'de':f[0],'pt':f[1+li],'ch':f[3],'gloss':gloss(f[0],li)} for f in fr]
        else:
            ws=[]
            for w in v['words']:
                (word,art,kind,pt,en,prp,pre,ex,exp,exe,conj,ch,chEx,chConj)=w
                d={'word':word,'art':art,'kind':kind,'pt':[pt,en][li],'pron':[prp,pre][li],'ex':ex,'exPt':[exp,exe][li],'gloss':gloss(ex,li),'ch':ch,'chEx':chEx,'chPron':''}
                if conj: d['conj']=conj
                if day==18: d['tense']='past'
                if chConj: d['chConj']=chConj
                ws.append(d)
            L['words']=ws
            L['frases']=[{'de':f[0],'pt':f[1+li],'ch':f[3],'gloss':gloss(f[0],li)} for f in v['frases']]
            L['practice']=[{'de':p[0],'pt':p[1+li],'verb':p[3],'form':p[4],'gloss':gloss(p[0],li)} for p in v['practice']]
            L['cards']=[{'de':c[0],'pt':c[1+li],'gloss':gloss(c[0],li)} for c in v['cards']]
        L['dialogo']=[{'who':x[0],'de':x[1],'pt':x[2+li],'gloss':gloss(x[1],li)} for x in v['dialog']]
        out[day]=L
    return out
pt=build('pt'); en=build('en')
# sanity: practice form appears in sentence
for day,L in pt.items():
    for p in L.get('practice',[]):
        if not re.search(r'(^|[^\wäöüÄÖÜ])'+re.escape(p['form'])+r'([^\wäöüÄÖÜ]|$)',p['de']): print('FORM?',day,p['de'],p['form'])
print('missing',sorted(missing))
json.dump({'de-pt':pt,'de-en':en},open('/home/claude/course/lessons.json','w'),ensure_ascii=False)
print(len(pt),len(en))
