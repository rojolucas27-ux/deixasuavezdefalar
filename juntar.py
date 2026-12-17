#!/usr/bin/env python3
"""junta _p.part no fim do array de um idioma:  python3 juntar.py ru"""
import sys, pathlib
idd=sys.argv[1]; f=pathlib.Path(idd+'.js')
s=f.read_text(encoding='utf-8'); add=pathlib.Path('_p.part').read_text(encoding='utf-8').rstrip()
i=s.rstrip().rfind('\n];')
f.write_text(s[:i]+add+'\n];\n',encoding='utf-8')
pathlib.Path('_p.part').unlink()
print(idd,'ok')
