// Regenerate the project showcase from committed data (offline, no npm packages required).
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const out=path.join(root,'assets/projects/showcase');
const catalog=JSON.parse(fs.readFileSync(path.join(out,'catalog.json'),'utf8'));
const {icons:brands}=JSON.parse(fs.readFileSync(path.join(root,'assets/icons/tech-matrix/sources.json'),'utf8'));
const {icons:glyphs}=JSON.parse(fs.readFileSync(path.join(out,'project-icons.json'),'utf8'));
const w=366, pad=15;
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;').replace(/'/g,'&apos;');
// Conservative Arial-like character widths and word wrapping, avoiding external font dependencies.
function measure(str,size,bold=false){
  const units=[...str].reduce((n,c)=>n+('ilI.,:;!|\x27`'.includes(c)?.28:'mwMW@%&'.includes(c)?.88:c===' '?.29:/[A-Z0-9]/.test(c)?.66:/[-–—/()]/.test(c)?.39:.54),0);
  return units*size*(bold?1.06:1.01);
}
function wrap(str,size,max,bold=false){
  const lines=[]; let line='';
  for(const word of str.split(/\s+/)){
    if(line && measure(line+' '+word,size,bold)>max){lines.push(line);line=word;}
    else line+=(line?' ':'')+word;
    if(measure(line,size,bold)>max)throw new Error('Oversized word: '+line);
  }
  if(line)lines.push(line);
  return lines;
}
function glyph(name,x,y,size,color){
  const nodes=glyphs[name];
  if(!nodes)throw new Error('Unknown glyph '+name);
  return '<svg x="'+x+'" y="'+y+'" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="none" stroke="'+color+'" stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round">'+nodes.map(([tag,attrs])=>{
    if(!['path','line','polyline','polygon','rect','circle','ellipse'].includes(tag))throw new Error('Unexpected glyph tag');
    return '<'+tag+' '+Object.entries(attrs).map(([k,v])=>k+'="'+esc(v)+'"').join(' ')+'/>';
  }).join('')+'</svg>';
}
function brand(info,prefix,x,y,size){
  const outer=info.svg.match(/<svg\b([^>]*)>([\s\S]*)<\/svg>\s*$/i);
  if(!outer)throw new Error('Invalid SVG '+info.name);
  let attrs=outer[1].replace(/\s(?:width|height|x|y|style|xmlns(?::\w+)?|version|role)\s*=\s*(?:"[^"]*"|'[^']*')/g,'');
  let inner=outer[2];
  if(/<(?:script|foreignObject|image)\b|\bon[a-z]+\s*=/i.test(inner)||/(?:href|src)\s*=\s*["'](?:https?:|\/\/|data:|javascript:)/i.test(inner))throw new Error('Unexpected active/external artwork '+info.name);
  for(const id of [...inner.matchAll(/\bid=(["'])([^"']+)\1/g)].map(m=>m[2])){
    const next=prefix+'-'+id, safe=id.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');
    inner=inner.replace(new RegExp('(\\bid=["\x27])'+safe+'(["\x27])','g'),'$1'+next+'$2').replace(new RegExp('url\\(\\s*#'+safe+'\\s*\\)','g'),'url(#'+next+')').replace(new RegExp('(\\b(?:xlink:)?href=["\x27]#)'+safe+'(["\x27])','g'),'$1'+next+'$2');
  }
  attrs=attrs.replace(/currentColor/g,info.color||'#F8FAFC');
  inner=inner.replace(/currentColor/g,info.color||'#F8FAFC');
  if(info.color&&!/\bfill=/.test(attrs))attrs+=' fill="'+info.color+'"';
  if(!/\bviewBox=/.test(attrs))throw new Error('Missing viewBox '+info.name);
  return '<svg x="'+x+'" y="'+y+'" width="'+size+'" height="'+size+'" '+attrs.trim()+'>'+inner+'</svg>';
}
function layout(p){
  const title=wrap(p.name,15.2,w-77-pad-4,true);
  const categoryY=27+(title.length-1)*18+18;
  const bodyY=Math.max(80,categoryY+27);
  const body=wrap(p.description,12.6,w-pad*2-5);
  const bodyEnd=bodyY+(body.length-1)*17.5;
  let x=pad,y=bodyEnd+12;const chips=[];
  for(const chip of p.chips){
    if(!brands[chip.brand])throw new Error('Unknown brand '+chip.brand);
    const cw=Math.ceil(34+measure(chip.label,11,true));
    if(x+cw>w-pad){x=pad;y+=25;}
    chips.push({...chip,x,y,cw}); x+=cw+6;
  }
  const end=chips.length?y+21:bodyEnd;
  return {title,categoryY,bodyY,body,chips,minHeight:Math.max(179,Math.ceil(end+38))};
}
function render(p,l,h){
  const tint=p.accent, footerY=h-17;
  const text=(str,x,y,size,fill,weight=400)=>'<text x="'+x+'" y="'+y+'" font-size="'+size+'" fill="'+fill+'" font-weight="'+weight+'">'+esc(str)+'</text>';
  const chipSVG=l.chips.map((c,i)=>{
    const info=brands[c.brand];
    const logoX=c.x+8,logoY=c.y+3;
    return '<g><rect x="'+c.x+'" y="'+c.y+'" width="'+c.cw+'" height="21" rx="6" fill="#0D131D" stroke="#344255"/><rect x="'+(logoX-2)+'" y="'+(logoY-1)+'" width="19" height="17" rx="3" fill="'+(info.light?'#E8EDF4':'#152234')+'"/>'+brand(info,'logo-'+i,logoX,logoY,15)+text(c.label,c.x+29,c.y+14.4,11,'#D5DEE9',600)+'</g>';
  }).join('\n');
  const publicStatus=/^Public/.test(p.status);
  const statusIcon=publicStatus?'<circle cx="20" cy="'+(footerY-3)+'" r="3" fill="#3FB950"/>':glyph(/Private/.test(p.status)?'lock':p.status==='CV project'?'file-text':'workflow',15,footerY-10,12,'#9CAABA');
  const action=p.url?(p.status==='Public site'?'Visit website':'View repository'):'';
  const actionWidth=action?Math.ceil(measure(action,11,true)):0;
  const fullDesc=p.description+' | '+p.stack+' | '+p.status;
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}" font-family="Arial, Helvetica, sans-serif" role="img" aria-labelledby="title desc">
<title id="title">${esc(p.name)}</title><desc id="desc">${esc(fullDesc)}</desc>
<defs><radialGradient id="surface" cx="0" cy="0" r="1"><stop stop-color="${tint}" stop-opacity=".14"/><stop offset="1" stop-color="${tint}" stop-opacity="0"/></radialGradient><linearGradient id="edge"><stop stop-color="${tint}" stop-opacity="0"/><stop offset=".5" stop-color="${tint}"/><stop offset="1" stop-color="${tint}" stop-opacity="0"/></linearGradient><clipPath id="cardClip"><rect x="1" y="1" width="${w-2}" height="${h-2}" rx="12"/></clipPath></defs>
<style>.shimmer{animation:projectGlow 6s ease-in-out infinite}@keyframes projectGlow{0%,100%{transform:translateX(-80px);opacity:0}20%{opacity:.7}80%{opacity:.7}91%{transform:translateX(350px);opacity:0}}@media(prefers-reduced-motion:reduce){.shimmer{animation:none;opacity:0}}</style>
<rect x="1" y="1" width="${w-2}" height="${h-2}" rx="12" fill="#111923"/><rect x="1" y="1" width="${w-2}" height="${h-2}" rx="12" fill="url(#surface)" stroke="#354255"/>
<g clip-path="url(#cardClip)"><path d="M13 1.5H353" stroke="url(#edge)" opacity=".7" stroke-width="1.5"/><rect class="shimmer" x="0" y="1" width="61" height="2" fill="url(#edge)"/></g>
<rect x="15" y="14" width="43" height="43" rx="10" fill="${tint}" fill-opacity=".12" stroke="${tint}" stroke-opacity=".48"/>
${glyph(p.icon,25.5,24.5,22,tint)}
${l.title.map((line,i)=>text(line,70,27+i*18,15.2,'#E6EDF3',700)).join('\n')}
${text(p.category,70,l.categoryY,11,tint,600)}
${l.body.map((line,i)=>text(line,pad,l.bodyY+i*17.5,12.6,'#C3CBD5')).join('\n')}
${chipSVG}
<path d="M15 ${h-33}H351" stroke="#273443"/>
${statusIcon}${text(p.status,31,footerY,10.6,'#9CAABA')}
${action?text(action,w-pad-14-actionWidth,footerY,11,'#79C0FF',600)+glyph('arrow-up-right',w-pad-11,footerY-10.5,12,'#79C0FF'):''}
</svg>\n`;
}
let offset=0;
for(const group of catalog.groups){
  const cards=catalog.projects.slice(offset,offset+group.size);
  // Match height within each visible or expandable pair.
  for(const segment of [cards.slice(0,group.visible),cards.slice(group.visible)]){
    for(let i=0;i<segment.length;i+=2){
      const pair=segment.slice(i,i+2), layouts=pair.map(layout), h=Math.max(...layouts.map(l=>l.minHeight));
      pair.forEach((p,j)=>fs.writeFileSync(path.join(out,p.id+'.svg'),render(p,layouts[j],h)));
    }
  }
  offset+=group.size;
}
if(offset!==catalog.projects.length)throw new Error('Group count mismatch');
console.log('Generated '+offset+' project showcase cards.');
