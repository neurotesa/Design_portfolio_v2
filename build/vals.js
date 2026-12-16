const fs=require('fs');const [f,propsJson]=process.argv.slice(2);
const s=fs.readFileSync(f,'utf8');
const m=s.match(/<script type="text\/x-dc"[^>]*data-props='([^']*)'>([\s\S]*?)<\/script>/);
const dp=JSON.parse(m[1]);const props={};for(const k in dp) if(dp[k]&&'default' in dp[k]) props[k]=dp[k].default;
Object.assign(props,JSON.parse(propsJson||'{}'));
class DCLogic{constructor(p){this.props=p;this.state={}}}
const C=new Function('DCLogic',m[2]+'\nreturn Component;')(DCLogic);
const c=new C(props);process.stdout.write(JSON.stringify(c.renderVals()));
