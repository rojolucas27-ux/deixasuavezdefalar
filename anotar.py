#!/usr/bin/env python3
"""acrescenta a leitura a marcadores em japonês/chinês fora do campo j
   uso: python3 anotar.py ja|zh"""
import re, sys, json, pathlib
idd=sys.argv[1]
LEX=json.loads(pathlib.Path('lexico_'+idd+'.json').read_text(encoding='utf-8'))
CJK=re.compile(r'[\u3040-\u30FF\u4E00-\u9FFF]')
def anota(txt):
    g=[]
    for tok,rom in sorted(LEX.items(),key=lambda x:-len(x[0])):
        pos=0
        while True:
            i=txt.find(tok,pos)
            if i<0: break
            fim=i+len(tok); a=txt[i-1] if i>0 else ''; d=txt[fim] if fim<len(txt) else ''
            if ('\x00' in txt[i:fim] or CJK.match(a or ' ') or CJK.match(d or ' ')
                or txt[fim:fim+2]==' ('): pos=i+1; continue
            m='\x00%d\x00'%len(g); g.append('%s (%s)'%(tok,rom)); txt=txt[:i]+m+txt[fim:]; break
    for k,v in enumerate(g): txt=txt.replace('\x00%d\x00'%k,v)
    return txt
p=pathlib.Path(idd+'.js'); s=p.read_text(encoding='utf-8')
s=re.sub(r"objetivo:'([^']*)'",lambda m:"objetivo:'"+anota(m.group(1))+"'",s)
s=re.sub(r"\{t:'([^']*)', b:",lambda m:"{t:'"+anota(m.group(1))+"', b:",s)
def bold(m):
    d=m.group(1)
    if not CJK.search(d): return m.group(0)
    return '<b>%s</b> (%s)'%(d,LEX[d]) if d in LEX else m.group(0)
s=re.sub(r'<b>([^<]{1,18})</b>(?! \()',bold,s)
p.write_text(s,encoding='utf-8'); print('anotado:',idd)
