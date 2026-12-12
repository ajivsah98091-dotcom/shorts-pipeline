"""S18 (Ajiv 2026-11-12): no double pop. A caption chunk is hidden while big on-screen text shows the same words
(>= 50% of the chunk's words are visible in a big title/number/teaser). Patches a HyperFrames tpl.txt in place."""
import sys
p=sys.argv[1]; s=open(p).read()
if 'S18 DEDUPE' in s: print('already patched',p); sys.exit(0)
old="  CAPS.forEach(d=>{const on=t>=d._a&&t<d._b;"
assert old in s, 'caption loop not found'
fn='''// S18 DEDUPE: hide a caption chunk while big on-screen text already shows the same words
const TOK=x=>(x.toLowerCase().match(/[a-z0-9]+/g)||[]).filter(w=>w.length>1||/[0-9]/.test(w));
const BIGT=qa('.big,.tp,#tm,.ttl,.lab,.row,.cval,.clab,.slam,.pt,.h').filter(e=>!e.closest('#caps'));
function shown(e){if(e.getBoundingClientRect().width===0)return false;const r=e.getBoundingClientRect();if(r.right<0||r.left>1080)return false;
  for(let n=e;n&&n.id!=='root';n=n.parentElement){if(parseFloat(getComputedStyle(n).opacity)<0.35)return false;}return true;}
function dup(d){if(!d._w)d._w=TOK(Array.from(d.children).map(s=>s.textContent).join(' '));if(!d._w.length)return false;
  const vis=new Set();BIGT.forEach(e=>{if(shown(e))TOK(e.textContent).forEach(w=>vis.add(w));});
  return d._w.filter(w=>vis.has(w)).length/d._w.length>=0.5;}
'''
s=s.replace(old,fn+"  CAPS.forEach(d=>{const on=t>=d._a&&t<d._b&&!dup(d);",1)
open(p,'w').write(s); print('patched',p)
