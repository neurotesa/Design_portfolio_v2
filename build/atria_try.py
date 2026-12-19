"""atria-try.html for the portfolio = the public Atria build, with links back to the case on this site."""
import shutil, glob, os
SRC = '/home/claude/atria-public/'
OUT = '/home/claude/design_portfolio_v2/'
s = open(SRC + 'index.html', encoding='utf-8').read()
s = s.replace("'https://designportfoliov2-pink.vercel.app/ru/atria.html'", "'ru/atria.html'")
s = s.replace("'https://designportfoliov2-pink.vercel.app/atria.html'", "'atria.html'")
s = s.replace('href="https://designportfoliov2-pink.vercel.app/atria.html"', 'href="atria.html"')
s = s.replace('<link rel="icon" href="assets/logo-icon.svg" type="image/svg+xml">\n', '')
assert 'designportfoliov2-pink' not in s
open(OUT + 'atria-try.html', 'w', encoding='utf-8').write(s)
for f in glob.glob(SRC + 'assets/fonts/*'):
    shutil.copy(f, OUT + 'assets/fonts/' + os.path.basename(f))
print('atria-try', len(s) // 1024, 'KB')
