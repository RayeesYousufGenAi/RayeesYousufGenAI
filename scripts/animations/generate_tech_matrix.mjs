// Rebuild the self-hosted technology cards; no network access required.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const output = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../assets/icons/tech-matrix');
const data = JSON.parse(fs.readFileSync(path.join(output, 'sources.json'), 'utf8'));
function renderCard(group, icons) {
  const escape=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;");
  const width=366,top=72,pitch=91,rows=Math.ceil(group.icons.length/3),height=top+rows*pitch+10;
  const brandLogo=(info,prefix,cx,y)=>{
    let raw=info.svg;
    const outer=raw.match(/<svg\b([^>]*)>([\s\S]*)<\/svg>\s*$/i);
    if(!outer)throw new Error("Invalid SVG: "+info.name);
    let attrs=outer[1].replace(/\s(?:width|height|x|y|style|xmlns(?::\w+)?|version|role)\s*=\s*(?:"[^"]*"|'[^']*')/g,"");
    let inner=outer[2];
    if(/<(?:script|foreignObject|image)\b|\bon[a-z]+\s*=/i.test(inner)||/(?:href|src)\s*=\s*["'](?:https?:|\/\/|data:|javascript:)/i.test(inner))throw new Error("Unexpected active/external artwork in "+info.name);
    const ids=[...inner.matchAll(/\bid=(["'])([^"']+)\1/g)].map(m=>m[2]);
    for(const id of ids){
      const next=prefix+"-"+id;
      const idEsc=id.replace(/[.*+?^${}()|[\]\\]/g,"\\$&");
      const re=new RegExp(`(\\bid=["'])${idEsc}(["'])`,"g");
      inner=inner.replace(re,`$1${next}$2`).replace(new RegExp(`url\\(\\s*#${idEsc}\\s*\\)`,"g"),`url(#${next})`).replace(new RegExp(`(\\b(?:xlink:)?href=["']#)${idEsc}(["'])`,"g"),`$1${next}$2`);
    }
    const col=info.color||"#F8FAFC";
    attrs=attrs.replace(/currentColor/g,col);
    inner=inner.replace(/currentColor/g,col);
    if(info.color&&!/\bfill=/.test(attrs))attrs+=` fill="${info.color}"`;
    if(!/\bviewBox=/.test(attrs))throw new Error("Missing viewBox for "+info.name);
    return `<svg x="${cx-24.5}" y="${y}" width="49" height="49" ${attrs.trim()}>${inner}</svg>`;
  };
  const tiles=group.icons.map((name,i)=>{
    const info=icons[name],row=Math.floor(i/3),n=Math.min(3,group.icons.length-row*3),offset=i%3;
    const cx=width/2+(offset-(n-1)/2)*114,y=top+row*pitch,accent=info.accent;
    const title=info.label;
    return `<g><title>${escape(title)}</title><rect x="${cx-34}" y="${y-3}" width="68" height="68" rx="15" fill="${accent}" opacity=".11"/><rect x="${cx-32}" y="${y-1}" width="64" height="64" rx="13" fill="${info.light?"#E8EDF4":"#172436"}" stroke="${accent}" stroke-opacity="${info.light?".85":".58"}" stroke-width="1.1"/><path d="M${cx-20} ${y+1}H${cx+20}" stroke="${accent}" stroke-width="1.7" stroke-linecap="round" opacity=".85"/>${brandLogo(info,group.key+"-"+i,cx,y+6.5)}<text x="${cx}" y="${y+80}" text-anchor="middle" font-size="11.8" font-weight="600" fill="#D7E2F2">${escape(title)}</text></g>`;
  }).join("\n");
  return `<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="${width}" height="${height}" viewBox="0 0 ${width} ${height}" role="img" aria-labelledby="cardTitle cardDesc" font-family="Arial, Helvetica, sans-serif">
<title id="cardTitle">${escape(group.title)}</title><desc id="cardDesc">${escape(group.icons.map(n=>icons[n].label).join(", "))}</desc>
<defs><linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#142236"/><stop offset="1" stop-color="#0D1420"/></linearGradient><linearGradient id="line"><stop stop-color="${group.accent}" stop-opacity="0"/><stop offset=".5" stop-color="${group.accent}"/><stop offset="1" stop-color="${group.accent}" stop-opacity="0"/></linearGradient><clipPath id="clip"><rect x="1" y="1" width="${width-2}" height="${height-2}" rx="15"/></clipPath></defs>
<style>.shimmer{animation:slide 6s ease-in-out infinite}@keyframes slide{0%,100%{transform:translateX(-190px);opacity:.4}50%{transform:translateX(190px);opacity:1}}@media(prefers-reduced-motion:reduce){.shimmer{animation:none}}</style>
<rect x="1" y="1" width="${width-2}" height="${height-2}" rx="15" fill="url(#surface)" stroke="${group.accent}" stroke-opacity=".58"/>
<g clip-path="url(#clip)"><rect x="0" y="0" width="${width}" height="3" fill="${group.accent}" opacity=".55"/><rect class="shimmer" x="70" y="0" width="226" height="3" fill="url(#line)"/></g>
<text x="16" y="28" fill="#F1F5F9" font-size="16.4" font-weight="700">${escape(group.title)}</text><text x="16" y="48" fill="#A2B3C9" font-size="10.8">${escape(group.subtitle)}</text><path d="M16 59H350" stroke="#31445D"/>
${tiles}
</svg>\n`;
}
for (const group of data.groups) { fs.writeFileSync(path.join(output, group.key + '.svg'), renderCard(group, data.icons)); }
console.log('Generated ' + data.groups.length + ' Tech Matrix cards.');
