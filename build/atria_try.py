"""atria-try.html for the portfolio = the public Atria build, with links back to the case on this site."""
import shutil, glob, os
SRC = '/home/claude/atria-public/'
OUT = '/home/claude/design_portfolio_v2/'
s = open(SRC + 'index.html', encoding='utf-8').read()
s = s.replace("'https://volkova.website/ru/atria.html'", "'ru/atria.html'")
s = s.replace("'https://volkova.website/atria.html'", "'atria.html'")
s = s.replace('href="https://volkova.website/atria.html"', 'href="atria.html"')
import re
s = re.sub(r'<link rel="icon" href="assets/logo-icon\.svg"[^>]*>\s*', '', s)
assert 'volkova.website' not in s
open(OUT + 'atria-try.html', 'w', encoding='utf-8').write(s)
for f in glob.glob(SRC + 'assets/fonts/*'):
    shutil.copy(f, OUT + 'assets/fonts/' + os.path.basename(f))
print('atria-try', len(s) // 1024, 'KB')
