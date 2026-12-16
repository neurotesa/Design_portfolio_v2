import re,json,subprocess,html,sys
def vals(f,props):
    return json.loads(subprocess.check_output(['node','/home/claude/deploy/vals.js',f,json.dumps(props)]))
TAG=re.compile(r'<(/?)(sc-for|sc-if)\b([^>]*)>')
def parse(s):
    # returns list of nodes: str or (tag,attrs,children)
    pos=0;stack=[[]];meta=[]
    for m in TAG.finditer(s):
        stack[-1].append(s[pos:m.start()]);pos=m.end()
        if m.group(1): ch=stack.pop();t,a=meta.pop();stack[-1].append((t,a,ch))
        else: stack.append([]);meta.append((m.group(2),m.group(3)))
    stack[-1].append(s[pos:]);assert len(stack)==1;return stack[0]
def get(expr,sc):
    expr=expr.strip()
    if expr=='true':return True
    if expr=='false':return False
    cur=None;parts=expr.split('.')
    for scope in reversed(sc):
        if parts[0] in scope: cur=scope[parts[0]];break
    else: return None
    for p in parts[1:]:
        cur=cur.get(p) if isinstance(cur,dict) else None
    return cur
def attr(a,n): m=re.search(n+r'="([^"]*)"',a);return m and m.group(1)
def sub(text,sc):
    def r(m):
        v=get(m.group(1),sc)
        if v is None or v is False: return ''
        if v is True: return 'true'
        return html.escape(str(v),quote=True) if not isinstance(v,(int,float)) else str(v)
    return re.sub(r'\{\{([^}]*)\}\}',r,text)
def render(nodes,sc):
    out=[]
    for n in nodes:
        if isinstance(n,str): out.append(sub(n,sc));continue
        t,a,ch=n
        e=re.match(r'\{\{(.*)\}\}',attr(a,'value' if t=='sc-if' else 'list')).group(1)
        v=get(e,sc)
        if t=='sc-if':
            if v: out.append(render(ch,sc))
        else:
            name=attr(a,'as')
            for i,item in enumerate(v or []): out.append(render(ch,sc+[{name:item,'$index':i}]))
    return ''.join(out)
def page(f,props):
    s=open(f,encoding='utf-8').read()
    body=s[s.find('<x-dc>')+6:s.find('</x-dc>')]
    hm=re.search(r'<helmet>([\s\S]*?)</helmet>',body);helmet=hm.group(1);body=body.replace(hm.group(0),'')
    title=re.search(r'<title>(.*?)</title>',s).group(1)
    v=vals(f,props)
    out=render(parse(body),[v])
    assert '{{' not in out, re.findall(r'.{40}\{\{.{30}',out)[:3]
    return title,helmet,out
