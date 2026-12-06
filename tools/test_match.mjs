import fs from 'fs';
const RVRE=/^(.*?[аеиоуыэюя])(.*)$/;
const PG=/([ая](в|вши|вшись)|(ив|ивши|ившись|ыв|ывши|ывшись))$/;
const REFL=/(с[яь])$/;
const ADJ=/(ее|ие|ые|ое|ими|ыми|ей|ий|ый|ой|ем|им|ым|ом|его|ого|ему|ому|их|ых|ую|юю|ая|яя|ою|ею)$/;
const PART=/((ивш|ывш|ующ)|([ая](ем|нн|вш|ющ|щ)))$/;
const VERB=/((ила|ыла|ена|ейте|уйте|ите|или|ыли|ей|уй|ил|ыл|им|ым|ен|ило|ыло|ено|ят|ует|уют|ит|ыт|ены|ить|ыть|ишь|ую|ю)|([ая](ла|на|ете|йте|ли|й|л|ем|н|ло|но|ет|ют|ны|ть|ешь|нно)))$/;
const NOUN=/(а|ев|ов|ие|ье|е|иями|ями|ами|еи|ии|и|ией|ей|ой|ий|й|иям|ям|ием|ем|ам|ом|о|у|ах|иях|ях|ы|ь|ию|ью|ю|ия|ья|я)$/;
const DERIV=/[^аеиоуыэюя][аеиоуыэюя]+[^аеиоуыэюя]+[аеиоуыэюя].*(сть?)$/;
const DER=/ость?$/; const SUP=/(ейше|ейш)$/; const RI=/и$/; const RP=/ь$/; const NN=/нн$/;
function stem(w){w=(w||'').toLowerCase().replace(/ё/g,'е');const m=RVRE.exec(w);if(!m)return w;const pre=m[1];let rv=m[2];let t=rv.replace(PG,'');if(t===rv){rv=rv.replace(REFL,'');t=rv.replace(ADJ,'');if(t!==rv){rv=t.replace(PART,'');}else{t=rv.replace(VERB,'');rv=(t===rv)?rv.replace(NOUN,''):t;}}else rv=t;rv=rv.replace(RI,'');if(DERIV.test(rv))rv=rv.replace(DER,'');t=rv.replace(RP,'');if(t===rv){rv=rv.replace(SUP,'').replace(NN,'н').replace(RP,'');}else rv=t;return pre+rv;}
const STOP=new Set('и в во на с со о об от до из за по для как что это тот так уже или над под при про без у к ко но да не ни же бы ли их его ее её им ею они оно она он мы вы ты я все весь был была было были есть'.split(/\s+/));
const tok=s=>(s.toLowerCase().match(/[а-яё]+/g)||[]);
const DICT=JSON.parse(fs.readFileSync(new URL('../src/sonnik.json',import.meta.url)));
const NEWS=JSON.parse(fs.readFileSync(new URL('../src/news_fallback.json',import.meta.url)));
const INDEX=new Map();
DICT.forEach((e,idx)=>{const words=tok(e.w).filter(x=>x.length>=3&&!STOP.has(x));const stems=[...new Set(words.map(stem))].filter(s=>s.length>=3);e._stems=stems;stems.forEach(s=>{if(!INDEX.has(s))INDEX.set(s,[]);INDEX.get(s).push(idx);});});
function match(item){const toks=tok(item.title+' '+item.text).filter(x=>x.length>=3&&!STOP.has(x));const ns=new Set(toks.map(stem));const cand=new Map();ns.forEach(s=>{const a=INDEX.get(s);if(a)a.forEach(i=>cand.set(i,(cand.get(i)||0)+1));});let best=null,bs=-1;cand.forEach((cnt,idx)=>{const e=DICT[idx];const need=e._stems.length;const full=cnt>=need;if(need>1&&!full)return;let sc=(full?1000:0)+(need>1?400:0)+e.w.length*3;if(sc>bs){bs=sc;best=e;}});return best;}
let ok=0;
for(const it of NEWS){const m=match(it);if(m)ok++;console.log((m?'✓ '+m.w:'✗ —').padEnd(32),'|',it.title.slice(0,46));}
console.log(`\n${ok}/${NEWS.length} новостей дали совпадение`);
