/* S32 stop-motion boil: every element in BOIL gets a tiny seeded jitter that changes 8 times per second (deterministic per frame).
   Uses the individual CSS properties rotate/translate, so it adds to GSAP's transform instead of fighting it.
   Call boil(t) inside render() (or the timeline's onUpdate) with the timeline time. */
const BOIL=Array.from(document.querySelectorAll('.pan,.ps,.rt b,.why,.wst,[id^=rx],#pill'));
function boil(t){const st=Math.floor(t*8);BOIL.forEach((el,i)=>{const a=Math.sin(st*12.9898+i*78.233)*43758.5453,f=a-Math.floor(a);
  const b=Math.sin(st*39.346+i*11.135)*24634.6345,g=b-Math.floor(b);el.style.rotate=((f-.5)*1.4).toFixed(2)+'deg';el.style.translate=((g-.5)*4).toFixed(1)+'px '+((f-.5)*4).toFixed(1)+'px';});}
