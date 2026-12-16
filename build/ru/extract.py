import re,json,sys
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(s): super().__init__(convert_charrefs=False); s.skip=0; s.out=[]
    def handle_starttag(s,t,a):
        if t in('script','style'): s.skip+=1
    def handle_endtag(s,t):
        if t in('script','style'): s.skip-=1
    def handle_data(s,d):
        if not s.skip and re.search('[A-Za-z]{2}',d): s.out.append(d.strip())
D='/home/claude/design_portfolio_v2/'
allm={}
for f in ['index','about','bitlime','atria','lenovo','uula','akiva']:
    p=P(); p.feed(open(D+f+'.html').read())
    u=[]
    for x in p.out:
        if x not in u: u.append(x)
    allm[f]=u; print(f,len(u),sum(len(x) for x in u))
json.dump(allm,open('src.json','w'),ensure_ascii=False,indent=0)
