const {mk}=require('./h.js');let F=0;const ok=(c,m)=>{if(!c){F++;console.log('FAIL',m)}};
for(const n of [2,3,4,5,6,7]){const w=mk(),d=w.document,q=s=>d.querySelectorAll(s);
 w.C(`[data-a=setN][data-v="${n}"]`);w.C('[data-a=jump][data-v="sim"]');w.C('[data-a=simRun]');w.C('[data-a=simAll]');if(w.document.querySelector('[data-a=simEnd],[data-a=simDec]')){w.C('[data-a=simEnd],[data-a=simDec]');if(w.document.querySelector('[data-a=simEnd]'))w.C('[data-a=simEnd]')};ok(d.querySelector('.champ'),'8x8');
 w.C('[data-a=simTab][data-v="11"]');ok(q('.f11').length===n,'schemes first');ok(!q('[data-a=extraOpen]').length,'no cards yet');ok(q('.mp circle[stroke-dasharray]').length===3*n,'holes '+q('.mp circle[stroke-dasharray]').length);
 w.C('[data-a=setF11][data-t="0"][data-v="4-4-2"]');ok(w.S.form11[0]==='4-4-2','set');
 w.C('[data-a=extraOn]');ok(q('[data-a=extraOpen]').length===3*n&&q('.needl').length===3*n,'cards');
 w.C('[data-a=extraBack]');ok(q('.f11').length===n,'back');w.C('[data-a=setF11][data-t="0"][data-v="4-3-3"]');w.C('[data-a=extraOn]');
 const want=w.slotLabel(w.needSlot(0,0));ok(d.querySelector('[data-a=extraOpen]').textContent.includes(want),'label');
 w.C('[data-a=extraOpen]');let g=0;while(w.FX&&g++<20)w.C('[data-a=fxClose]');ok(!q('[data-a=extraBack]:not([disabled])').length,'no back after open');
 ok(w.PLAYERS[w.S.extra[0][0]].r!=='GK','gk');
 if(n===3){// перезагрузка посреди открытия
  const w2=w;const saved=JSON.stringify(w.S);w2.S=w2.migrate(JSON.parse(saved));w2.render()}
 w.C('[data-a=extraAll]');g=0;while(w.FX&&g++<60)w.C('[data-a=fxClose]');
 ok(q('.f11').length===n&&w.S.form11[0]==='4-3-3','after');ok(!q('.mp circle[stroke-dasharray]').length,'no holes after');
 w.C('[data-a=simRun]');w.C('[data-a=simAll]');if(w.document.querySelector('[data-a=simEnd],[data-a=simDec]')){w.C('[data-a=simEnd],[data-a=simDec]');if(w.document.querySelector('[data-a=simEnd]'))w.C('[data-a=simEnd]')};ok(d.querySelector('.champ'),'11');ok(w.LB.records.length===2,'rec');
 w.C('[data-a=cerOpen]');w.C('.sheet.cer [data-a=closeSheet]');w.C('[data-a=simAgainAsk]');w.C('[data-a=simAgainDo]');w.C('[data-a=setF11][data-t="0"][data-v="4-4-2"]');w.C('[data-a=simRun]');w.C('[data-a=simAll]');if(w.document.querySelector('[data-a=simEnd],[data-a=simDec]')){w.C('[data-a=simEnd],[data-a=simDec]');if(w.document.querySelector('[data-a=simEnd]'))w.C('[data-a=simEnd]')};
 ok(w.LB.records.length===2,'rerun rec');console.log('n',n,'errs',w.ERRS);F+=w.ERRS.length;w.close()}
// сохранения v3.0: +3 включены, открыто 0 / 2 / 4 / все карточки; need11 нет
for(const open of [0,2,4,9]){const o=mk('/tmp/fd/v30.html');o.C('[data-a=setN][data-v="3"]');o.C('[data-a=jump][data-v="sim"]');o.C('[data-a=simTab][data-v="11"]');o.S.extraOn=true;let c=0;o.S.extra.forEach(a=>a.forEach((x,k)=>{if(c++<open)a[k]=o.drawReserve()}));const sv=JSON.stringify(o.S);o.close();
 const w=mk();w.S=w.migrate(JSON.parse(sv));w.view='game';w.render();const q=s=>w.document.querySelectorAll(s);if(open<9){ok(q('[data-a=extraOpen]').length===9-open,'old cards '+open);w.C('[data-a=extraAll]');let g=0;while(w.FX&&g++<60)w.C('[data-a=fxClose]')}
 ok(w.S.extra.flat().every(x=>x!==null)&&new Set(w.S.extra.flat()).size===9,'old filled');w.C('[data-a=simRun]');w.C('[data-a=simAll]');if(w.document.querySelector('[data-a=simEnd],[data-a=simDec]')){w.C('[data-a=simEnd],[data-a=simDec]');if(w.document.querySelector('[data-a=simEnd]'))w.C('[data-a=simEnd]')};ok(w.document.querySelector('.champ'),'old champ');F+=w.ERRS.length;console.log('old save open',open,w.ERRS);w.close()}
console.log('FAILS',F);process.exit()
