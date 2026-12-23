const {JSDOM}=require('jsdom');const fs=require('fs');
exports.mk=function(file,test){
  let html=fs.readFileSync(file||require('path').join(__dirname,'../../index.html'),'utf8').replace(/<script src="config\.js[^>]*><\/script>/,()=>'<script>window.FD_CONFIG={test:true};</script>');
  const errs=[];
  const dom=new JSDOM(html,{runScripts:'dangerously',url:'https://x.test/',pretendToBeVisual:true,beforeParse(w){w.HTMLCanvasElement.prototype.getContext=()=>null;w.scrollTo=()=>{};w.Element.prototype.scrollIntoView=()=>{}}});
  const w=dom.window;w.addEventListener('error',e=>errs.push(e.message));w.ERRS=errs;
  w.C=s=>{const el=w.document.querySelector(s);if(!el)throw new Error('no '+s);el.dispatchEvent(new w.MouseEvent('click',{bubbles:true}))};
  return w};
