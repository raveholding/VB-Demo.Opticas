/* ===== Óptica · dibujo de armazones a escala (en milímetros) =====
   Lo usan la tienda (ilustraciones, probador virtual) y el panel (orden de taller).
   optFrame(fam,{cal,br,paint,line,sun,tint,temples}) → {d,W,H,w,h,br}: el centro del armazón queda en (0,0),
   cada cristal mide «cal» mm de ancho (calibre) y el puente «br» mm. */
(function(G){
var FR={
 'rec-rec':{st:'rect',br:18,hr:.74,tl:140,rim:2.6,n:'Rectangular'},
 'rec-red':{st:'round',br:20,hr:.92,tl:140,rim:1.1,metal:1,n:'Redondo'},
 'rec-way':{st:'way',br:18,hr:.78,tl:145,rim:2.8,n:'Clásico (wayfarer)'},
 'rec-cat':{st:'cat',br:17,hr:.76,tl:140,rim:2.6,n:'Ojo de gato'},
 'rec-hex':{st:'hex',br:19,hr:.86,tl:145,rim:1.1,metal:1,n:'Hexagonal'},
 'rec-air':{st:'air',br:18,hr:.62,tl:140,rim:.6,metal:1,n:'Al aire'},
 'rec-kid':{st:'round2',br:15,hr:.84,tl:125,rim:2.4,n:'Infantil'},
 'sol-avi':{st:'avi',br:16,hr:.86,tl:140,rim:1.1,metal:1,sun:1,n:'Aviador'},
 'sol-way':{st:'way',br:18,hr:.8,tl:145,rim:2.8,sun:1,n:'Wayfarer'},
 'sol-ova':{st:'ova',br:17,hr:.9,tl:140,rim:2.8,sun:1,n:'Oversize'},
 'sol-dep':{st:'dep',br:14,hr:.62,tl:130,rim:2.6,sun:1,cal:64,n:'Deportivo'}};
function f1(n){return Math.round(n*10)/10;}
/* polígono con esquinas redondeadas */
function rpoly(P,r){var n=P.length,d='';
  for(var i=0;i<n;i++){var p=P[i],a=P[(i+n-1)%n],b=P[(i+1)%n];
    var la=Math.hypot(a[0]-p[0],a[1]-p[1]),lb=Math.hypot(b[0]-p[0],b[1]-p[1]);var ra=Math.min(r,la/2),rb=Math.min(r,lb/2);
    var s=[p[0]+(a[0]-p[0])*ra/la,p[1]+(a[1]-p[1])*ra/la],e=[p[0]+(b[0]-p[0])*rb/lb,p[1]+(b[1]-p[1])*rb/lb];
    d+=(i?'L':'M')+f1(s[0])+' '+f1(s[1])+'Q'+f1(p[0])+' '+f1(p[1])+' '+f1(e[0])+' '+f1(e[1]);}
  return d+'Z';}
function ell(w,h){return 'M'+f1(-w/2)+' 0A'+f1(w/2)+' '+f1(h/2)+' 0 1 0 '+f1(w/2)+' 0A'+f1(w/2)+' '+f1(h/2)+' 0 1 0 '+f1(-w/2)+' 0Z';}
/* cristal del lado izquierdo del dibujo: la nariz queda hacia +x */
function lens(st,w,h){var W=w/2,H=h/2;
  switch(st){
   case 'round':return ell(w,h);
   case 'round2':return rpoly([[-W,-H],[W,-H],[W,H],[-W,H]],h*.46);
   case 'way':return rpoly([[-W-1,-H],[W,-H],[w*.41,H],[-w*.36,H]],h*.22);
   case 'cat':return rpoly([[-W-2,-h*.64],[W,-h*.46],[w*.44,H],[-w*.36,H],[-W,-h*.02]],h*.26);
   case 'hex':return rpoly([[-W,0],[-w*.26,-H],[w*.26,-H],[W,0],[w*.26,H],[-w*.26,H]],2.2);
   case 'air':return rpoly([[-W,-H],[W,-H],[W,H],[-W,H]],h*.36);
   case 'avi':return rpoly([[-W,-h*.36],[-w*.3,-H],[w*.44,-H],[W,-h*.28],[w*.2,h*.52],[-w*.34,h*.44]],h*.34);
   case 'ova':return rpoly([[-W,-H],[W,-H],[W,H],[-W,H]],h*.42);
   case 'dep':return rpoly([[-W,-h*.44],[W,-H],[w*.46,h*.16],[w*.08,H],[-w*.42,h*.44]],h*.26);
   default:return rpoly([[-W,-H],[W,-H],[W,H],[-W,H]],h*.26);}}
function optFrame(fam,o){o=o||{};var f=FR[fam]||FR['rec-rec'];var w=+o.cal||f.cal||52,h=w*f.hr,br=+o.br||f.br,cx=br/2+w/2;
  var paint=o.paint||'#222',line=o.line||'rgba(0,0,0,.55)',sun=o.sun!=null?o.sun:!!f.sun,rim=f.rim;
  var L=lens(f.st,w,h);
  var tint=o.tint||(sun?'#1d242b':'#cfe6f5'),lo=sun?.8:.16;
  var hl='<path d="M'+f1(-w*.32)+' '+f1(-h*.22)+'Q'+f1(-w*.1)+' '+f1(-h*.4)+' '+f1(w*.18)+' '+f1(-h*.34)+'" fill="none" stroke="#fff" stroke-opacity="'+(sun?.35:.55)+'" stroke-width="'+f1(Math.max(1,w*.035))+'" stroke-linecap="round"/>';
  function one(tr){return '<g transform="'+tr+'"><path d="'+L+'" fill="'+tint+'" fill-opacity="'+lo+'"/>'+hl+
     (f.st==='air'?'<path d="'+L+'" fill="none" stroke="#9aa6b0" stroke-width="0.7"/><circle cx="'+f1(w*.44)+'" cy="'+f1(-h*.3)+'" r="1.2" fill="#9aa6b0"/><circle cx="'+f1(-w*.47)+'" cy="'+f1(-h*.3)+'" r="1.2" fill="#9aa6b0"/>':
      '<path d="'+L+'" fill="none" stroke="'+line+'" stroke-width="'+f1(rim+.9)+'"/><path d="'+L+'" fill="none" stroke="'+paint+'" stroke-width="'+f1(rim)+'"/>')+'</g>';}
  var out='';
  /* varillas plegadas detrás de los cristales (sólo en la ilustración del catálogo) */
  if(o.temples){var y0=-h*.05,xe=cx+w/2+3;
    out+='<path d="M'+f1(-xe)+' '+f1(y0)+'Q'+f1(-cx*.2)+' '+f1(y0+h*.12)+' '+f1(br*.9)+' '+f1(y0+h*.05)+'" fill="none" stroke="'+line+'" stroke-width="'+f1(rim*.9+.9)+'" stroke-linecap="round" opacity=".25"/>'+
         '<path d="M'+f1(xe)+' '+f1(y0+1.5)+'Q'+f1(cx*.2)+' '+f1(y0+h*.16)+' '+f1(-br*.9)+' '+f1(y0+h*.08)+'" fill="none" stroke="'+paint+'" stroke-width="'+f1(Math.max(1,rim*.8))+'" stroke-linecap="round" opacity=".45"/>';}
  out+=one('translate('+f1(-cx)+' 0)')+one('translate('+f1(cx)+' 0) scale(-1 1)');
  /* puente */
  if(f.metal){var yb=-h*.16;
    out+='<path d="M'+f1(-br/2-.5)+' '+f1(yb)+'Q0 '+f1(yb-h*.16)+' '+f1(br/2+.5)+' '+f1(yb)+'" fill="none" stroke="'+paint+'" stroke-width="1.5"/>';
    if(f.st==='avi')out+='<path d="M'+f1(-br/2-w*.22)+' '+f1(-h*.5)+'L'+f1(br/2+w*.22)+' '+f1(-h*.5)+'" stroke="'+paint+'" stroke-width="1.4"/>';
    if(f.st!=='air')out+='<ellipse cx="'+f1(-br*.42)+'" cy="'+f1(h*.1)+'" rx="1.6" ry="2.6" fill="#fff" fill-opacity=".6" stroke="#9aa6b0" stroke-width=".4"/><ellipse cx="'+f1(br*.42)+'" cy="'+f1(h*.1)+'" rx="1.6" ry="2.6" fill="#fff" fill-opacity=".6" stroke="#9aa6b0" stroke-width=".4"/>';
    else out+='<path d="M'+f1(-br/2-1)+' '+f1(-h*.3)+'Q0 '+f1(-h*.42)+' '+f1(br/2+1)+' '+f1(-h*.3)+'" fill="none" stroke="'+paint+'" stroke-width="1.4"/>';}
  else{var yt=f.st==='way'||f.st==='cat'?-h*.42:-h*.3;
    out+='<path d="M'+f1(-br/2-1)+' '+f1(yt)+'Q0 '+f1(yt-h*.12)+' '+f1(br/2+1)+' '+f1(yt)+'" fill="none" stroke="'+line+'" stroke-width="'+f1(rim*1.5+.9)+'"/><path d="M'+f1(-br/2-1)+' '+f1(yt)+'Q0 '+f1(yt-h*.12)+' '+f1(br/2+1)+' '+f1(yt)+'" fill="none" stroke="'+paint+'" stroke-width="'+f1(rim*1.5)+'"/>';}
  /* bisagras */
  var ye=f.st==='cat'?-h*.42:-h*.28,xo=cx+w/2;
  out+='<rect x="'+f1(-xo-4)+'" y="'+f1(ye-1.8)+'" width="5" height="3.6" rx="1" fill="'+paint+'" stroke="'+line+'" stroke-width=".4"/><rect x="'+f1(xo-1)+'" y="'+f1(ye-1.8)+'" width="5" height="3.6" rx="1" fill="'+paint+'" stroke="'+line+'" stroke-width=".4"/>';
  return{d:out,W:2*xo+8,H:h+6,w:w,h:h,br:br};}
G.OPT_FR=FR;G.optFrame=optFrame;
})(window);
