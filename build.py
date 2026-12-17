#!/usr/bin/env python3
"""Deixa — gera as duas saídas.

  dist/      documento completo + um arquivo por idioma  -> GitHub Pages / PWA
  artifact/  um único arquivo com tudo embutido          -> artefato claude.ai
"""
import os, re, shutil, pathlib

AQUI = pathlib.Path(__file__).parent
IDIOMAS = ['ja', 'ru', 'tr', 'zh']
SOLTOS = ['cursos.js'] + [i + '.js' for i in IDIOMAS] + \
         ['manifest.webmanifest', 'sw.js', 'icon-180.png', 'icon-192.png', 'icon-512.png']

src_html = (AQUI / 'index.html').read_text(encoding='utf-8')
js = {f: (AQUI / f).read_text(encoding='utf-8') for f in ['cursos.js'] + [i + '.js' for i in IDIOMAS]}

# ---------- artifact: fragmento, sem <head>, com todo o JS embutido ----------
frag = src_html
for pat in [r'<meta[^>]*>\s*', r'<title>.*?</title>\s*', r'<link[^>]*>\s*']:
    frag = re.sub(pat, '', frag, flags=re.S)
tudo = js['cursos.js'] + '\n' + '\n'.join(js[i + '.js'] for i in IDIOMAS)
frag = frag.replace('<script src="cursos.js"></script>', '<script>\n' + tudo + '\n</script>')
frag = re.sub(r"if\('serviceWorker'.*?\n", '', frag)
os.makedirs(AQUI / 'artifact', exist_ok=True)
(AQUI / 'artifact' / 'index.html').write_text(frag, encoding='utf-8')

# ---------- dist: documento completo, arquivos separados ----------
head = re.search(r'^(.*?)<style>', src_html, re.S).group(1)
resto = src_html[len(head):]
doc = ('<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n' + head.strip() +
       '\n</head>\n<body>\n' + resto.strip() + '\n</body>\n</html>\n')
dist = AQUI / 'dist'
os.makedirs(dist, exist_ok=True)
(dist / 'index.html').write_text(doc, encoding='utf-8')
for f in SOLTOS:
    shutil.copy(AQUI / f, dist / f)
(dist / '.nojekyll').write_text('', encoding='utf-8')

n = sum(open(AQUI / (i + '.js'), encoding='utf-8').read().count("nivel:'") for i in IDIOMAS)
print('lições escritas: %d' % n)
print('artifact/index.html %7d bytes' % len(frag))
print('dist/               %s' % ', '.join(sorted(p.name for p in dist.iterdir())))
