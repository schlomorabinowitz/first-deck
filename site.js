const typeFrame=w=>{const f=w.querySelector('.frame'),W=w.clientWidth,H=w.clientHeight;if(!W||f.dataset.at===W+'x'+H)return;f.dataset.at=W+'x'+H;
 f.style.letterSpacing='0';f.textContent='#'.repeat(50);f.style.width='max-content';const cw=f.getBoundingClientRect().width/50,fs=parseFloat(getComputedStyle(f).fontSize);f.style.width='';
 const n=Math.floor(W/cw),m=Math.round(H/(fs*1.02)),k=(c,t)=>`<b class="f${c}">${t}</b>`,x=n-8,e=k(1,'#');
 const top=e+k(2,'.'+'-'.repeat(n-4)+'.')+e,dot=e+k(2,'|')+' '+k(3,'+'+'~'.repeat(x)+'+')+' '+k(2,'|')+e,mid=e+k(2,'|')+' '+k(3,':')+' '.repeat(x)+k(3,':')+' '+k(2,'|')+e,bot=e+k(2,"'"+'-'.repeat(n-4)+"'")+e,bar=k(1,'#'+'='.repeat(n-2)+'#');
 f.style.letterSpacing=W/n-cw+'px';f.style.lineHeight=H/m+'px';f.innerHTML=[bar,top,dot,...Array(m-6).fill(mid),dot,bot,bar].join('\n')};
const canopy=()=>{const c=document.querySelector('.dawn.up'),W=document.documentElement.clientWidth;if(!c.offsetParent&&getComputedStyle(c).display==='none')return;
 const m=document.createElement('span');m.textContent='#'.repeat(100);c.replaceChildren(m);const cw=m.getBoundingClientRect().width/100,top=c.getBoundingClientRect().top,small=W<=820,mid=W/2/cw,cols=Math.ceil(W/cw)+1,deep=small?11:19;
 const words=[...document.querySelectorAll('.task a')].filter(e=>e.offsetWidth).map(e=>{const r=document.createRange();r.selectNodeContents(e);const q=r.getBoundingClientRect();return [q.left/cw,q.right/cw,(q.top-top)/12,(q.bottom-top)/12]});
 for(let i=words.length-1;i>0;i--){const a=words[i-1],b=words[i];if(b[0]-a[1]<8){words.splice(i-1,2,[a[0],b[1],Math.min(a[2],b[2]),Math.max(a[3],b[3])])}}
 const depth=x=>{const d=Math.abs(x+.5-mid),e=d/mid,t=Math.max(0,(e-.42)/.58);return (small?6.5+3*e*e:6+Math.min(10,Math.max(3,(W-820)/48))*t*t*(3-2*t))+1.1*Math.sin(d/8.5+.6)+.7*Math.sin(d/3.7)};
 let out='';for(let y=0;y<deep;y++){let run='',col='';for(let x=0;x<=cols;x++){let ch=' ';if(x<cols){const D=depth(x);let v=(D-y)*Math.min(1,7/D);for(const [l,r,t,b] of words){const dx=Math.max(l-x-1,0,x-r)/2.1,dy=Math.max(t-y-1,0,y-b);v=Math.min(v,Math.hypot(dx,dy)*1.25-.35)}ch=v<=0?' ':'.:+*%#'[Math.min(5,Math.floor(v))]}
  const k=x===cols?null:ch===' '?'':'%#'.includes(ch)?'#ffb8a8':'#c480fa';if(k!==col){out+=col?`<b style="color:${col}">${run}</b>`:run;run='';col=k}run+=ch}out+='\n'}
 c.innerHTML=out};
addEventListener('resize',canopy);document.fonts.ready.then(canopy);canopy();
const frames=new ResizeObserver(l=>l.forEach(o=>typeFrame(o.target)));document.querySelectorAll('.win').forEach(w=>{typeFrame(w);frames.observe(w)});
