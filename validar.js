/* validador comum a todos os idiomas */
global.window={};
const base='/home/claude/curso/';
require(base+'cursos.js');
const ids=window.CURSOS.map(c=>c.id);
ids.forEach(i=>require(base+i+'.js'));
const R={ja:/[\u3040-\u30FF\u4E00-\u9FFF]/, zh:/[\u4E00-\u9FFF]/, ru:/[\u0400-\u04FF]/, tr:/[A-Za-zçğışöüÇĞİŞÖÜ]/};
const foreign=/[\u3040-\u30FF\u4E00-\u9FFF\u0400-\u04FF]/;
const semPar=s=>String(s).replace(/\([^)]*\)/g,'').replace(/←.*/,'');
let bad=[],tot=0,vocTot=0;
window.CURSOS.forEach(c=>{
 const L=window.LICOES[c.id]||[];
 const ns=L.map(l=>l.n);
 if(new Set(ns).size!==ns.length) bad.push(['n repetido',c.id]);
 ns.forEach((n,i)=>{if(n!==i+1)bad.push(['numeração',c.id,n,'esperado',i+1]);});
 L.forEach(l=>{
  if(!l.nivel)bad.push(['sem nível',c.id,l.n]);
  if(!l.quem||l.quem.length!==2)bad.push(['sem quem',c.id,l.n]);
  if(['ja','zh','ru'].includes(c.id)&&!l.tr)bad.push(['sem título latinizado',c.id,l.n]);
  const CJK=/[\u3040-\u30FF\u4E00-\u9FFF]/;
  if(['ja','zh'].includes(c.id)){
    const solta=s=>{const t=String(s).replace(/[^\s(]*\s\([^)]*\)/g,'');return CJK.test(t);};
    if(solta(l.objetivo))bad.push(['caractere sem leitura no objetivo',c.id,l.n,l.objetivo]);
    l.gram.forEach(g=>{if(solta(g.t))bad.push(['caractere sem leitura na gramática',c.id,l.n,g.t]);});
  }
  const rows=[...l.dialogo,...l.vocab,...l.falar,...l.gram.flatMap(g=>g.ex||[]),
              ...(l.texto?l.texto.linhas:[])];
  rows.forEach(x=>{tot++;
   if(x.j===undefined)return bad.push(['sem j',c.id,l.n]);
   if(!R[c.id].test(x.j))bad.push(['alfabeto errado',c.id,l.n,x.j]);
   ['p','pt'].forEach(f=>{if(x[f]&&foreign.test(semPar(x[f])))bad.push(['vazou',c.id,l.n,f,x[f]]);});
   if(x.t&&foreign.test(semPar(x.t)))bad.push(['vazou t',c.id,l.n,x.t]);
   if(x.pt===undefined&&(!x.p||!x.r)&&!(l.texto&&l.texto.linhas.includes(x)))bad.push(['som/romaji faltando',c.id,l.n,x.j]);
  });
  vocTot+=l.vocab.length;
  const min={A1:[12,8,5],A2:[16,8,5],B1:[22,10,5],B2:[28,10,5],C1:[30,10,5]}[l.nivel]||[12,8,4];
  if(l.vocab.length<min[0]||l.falar.length<min[1]||l.gram.length<min[2])
    bad.push(['abaixo do nível',c.id,l.n,l.nivel,'voc'+l.vocab.length,'fal'+l.falar.length,'gram'+l.gram.length]);
 });
 const meta=Object.values(c.meta).reduce((a,b)=>a+b,0);
 const porNivel={};L.forEach(l=>porNivel[l.nivel]=(porNivel[l.nivel]||0)+1);
 console.log((c.nome+'          ').slice(0,11), String(L.length).padStart(3),'/',meta,
   ' ', Object.entries(porNivel).map(([k,v])=>k+':'+v+'/'+c.meta[k]).join(' '));
});
console.log('— linhas',tot,'| palavras ensinadas',vocTot);
console.log('problemas',bad.length);bad.slice(0,200).forEach(b=>console.log('  ',JSON.stringify(b)));
