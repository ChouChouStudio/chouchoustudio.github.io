'use strict';
// Everything here runs in the browser. Nothing is stored or sent.
const slip=document.querySelector('.slip');
if(slip){
 const pay=document.getElementById('pay'),min=document.getElementById('min'),mins=document.getElementById('mins'),loot=document.getElementById('loot');
 const money=new Intl.NumberFormat(slip.dataset.lang,{style:'currency',currency:slip.dataset.cur,currencyDisplay:'narrowSymbol'});
 const draw=()=>{const rate=Math.min(9999999,Math.max(0,Number(pay.value)||0));loot.textContent=(slip.dataset.cur==='TWD'?'NT':'')+money.format(rate*min.value/60);mins.textContent=min.value+' '+loot.dataset.unit};
 slip.addEventListener('input',draw);slip.addEventListener('submit',e=>e.preventDefault());draw()
}
const langs=document.querySelector('.langs');
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&langs.open){langs.open=false;langs.querySelector('summary').focus()}});
document.addEventListener('click',e=>{if(!langs.contains(e.target))langs.open=false});
