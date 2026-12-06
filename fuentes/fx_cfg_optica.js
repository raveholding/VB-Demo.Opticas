/* Textos del frente de la tienda e ilustraciones de los productos · Óptica Salta (anteojos recetados, de sol, cristales y contacto) */
window.FX={kicker:'Probador virtual · Salta',title:'Elegí tus anteojos<br><em>probándotelos online</em>',
 sub:'Probate los armazones con la cámara del celular o una foto, elegí el ancho del cristal (calibre) y los cristales de tu receta. Pagás online y te avisamos cuando están listos.',
 cta:'Probador virtual',cta2:'Los más elegidos',best:'Los más elegidos',bestSub:'Armazones recetados y de sol que más se llevan',
 shop:'Toda la óptica',shopSub:'Armazones, anteojos de sol, cristales, lentes de contacto y accesorios',
 about:'Óptica en Salta Capital: anteojos recetados, de sol, cristales a medida y lentes de contacto.',
 noAge:true,unico:'',hide:['.nl-me','.nl-gen'],tag:'10 % OFF con VISION10',
 pays:['Efectivo','Transferencia','Débito','Crédito','Mercado Pago','QR']};
/* Ilustraciones vectoriales (200×230, apoyadas en y≈174). F = relleno con el color elegido, S = trazo. */
window.FX_SHAPES=(function(){
 function stroke(F){return String(F).replace(/^fill=/,'');}
 function frame(fam){return function(F,S){var p=stroke(F).replace(/"/g,'');var dk=(/stroke="([^"]+)"/.exec(S)||[])[1]||'#333';
   var r=window.optFrame(fam,{paint:p,line:dk,temples:1});var s=Math.min(178/r.W,1.9);
   return{d:'<g transform="translate(100 112) scale('+s.toFixed(3)+')">'+r.d+'</g>',fo:''};};}
 function L(p,S,x){return '<path d="'+p+'" fill="none" '+S+(x||'')+'/>';}
 /* par de cristales tallados (vista de frente) */
 function blanks(F,S,tint,op,extra){var c=function(x){return '<circle cx="'+x+'" cy="104" r="44" fill="'+tint+'" fill-opacity="'+op+'" '+S+'/><path d="M'+(x-28)+' 84Q'+(x-12)+' 66 '+(x+10)+' 68" fill="none" stroke="#fff" stroke-opacity=".8" stroke-width="5" stroke-linecap="round"/>';};
   return{d:c(54)+c(146)+(extra||''),fo:''};}
 var O={};
 ['rec-rec','rec-red','rec-way','rec-cat','rec-hex','rec-air','rec-kid','sol-avi','sol-way','sol-ova','sol-dep'].forEach(function(k){O[k]=frame(k);});
 O['cri-mon']=function(F,S){return blanks(F,S,'#cfe6f5',.55,'<text x="100" y="172" text-anchor="middle" font-size="15" font-family="sans-serif" fill="#456">1.50</text>');};
 O['cri-pol']=function(F,S){return blanks(F,S,'#cfe6f5',.55,'<text x="100" y="172" text-anchor="middle" font-size="15" font-family="sans-serif" fill="#456">1.59</text>');};
 O['cri-hi']=function(F,S){return blanks(F,S,'#d8e4ff',.6,'<text x="100" y="172" text-anchor="middle" font-size="15" font-family="sans-serif" fill="#456">1.67 · más finos</text>');};
 O['cri-pro']=function(F,S){var z='<path d="M30 112Q54 124 78 112M122 112Q146 124 170 112" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="4 3"/><path d="M42 128Q54 140 66 128M134 128Q146 140 158 128" fill="none" stroke="#3a7bd5" stroke-width="2" stroke-dasharray="4 3"/>';
   return blanks(F,S,'#cfe6f5',.55,z+'<text x="100" y="172" text-anchor="middle" font-size="13" font-family="sans-serif" fill="#456">lejos · intermedia · cerca</text>');};
 O['cri-bif']=function(F,S){return blanks(F,S,'#cfe6f5',.55,'<path d="M34 120H74Q72 136 54 138Q36 136 34 120ZM126 120H166Q164 136 146 138Q128 136 126 120Z" fill="#fff" fill-opacity=".55" stroke="#3a7bd5" stroke-width="1.6"/>');};
 O['cri-ocu']=function(F,S){return blanks(F,S,'#cfe6f5',.55,'<rect x="74" y="150" width="52" height="30" rx="4" fill="#2b3440"/><rect x="78" y="154" width="44" height="22" rx="2" fill="#7fb3ff"/>');};
 O['cri-sol']=function(F,S){return blanks(F,S,stroke(F).replace(/"/g,''),.85);};
 O['cri-neu']=function(F,S){return blanks(F,S,'#eef6fb',.5,'<text x="100" y="172" text-anchor="middle" font-size="15" font-family="sans-serif" fill="#456">sin aumento</text>');};
 O['tra-ar']=function(F,S){return blanks(F,S,'#cfe6f5',.35,'<path d="M100 40L104 52L116 56L104 60L100 72L96 60L84 56L96 52Z" fill="#7cc4ff"/><path d="M24 104Q54 92 84 104M116 104Q146 92 176 104" fill="none" stroke="#7a5cff" stroke-opacity=".5" stroke-width="3"/>');};
 O['tra-blu']=function(F,S){return blanks(F,S,'#9cc8ff',.45,'<path d="M8 60L40 84M192 60L160 84" stroke="#2f6bff" stroke-width="4" stroke-linecap="round" stroke-dasharray="6 6"/>');};
 O['tra-fot']=function(F,S){var c=stroke(F).replace(/"/g,'');return{d:'<defs><linearGradient id="fotg" x1="0" y1="0" x2="1" y2="0"><stop offset=".45" stop-color="#e6f2fa"/><stop offset=".55" stop-color="'+c+'"/></linearGradient></defs><circle cx="54" cy="104" r="44" fill="url(#fotg)" '+S+'/><circle cx="146" cy="104" r="44" fill="url(#fotg)" '+S+'/><circle cx="100" cy="36" r="14" fill="#f6c343"/>'+L('M100 12V4M100 68V60M76 36H68M132 36H124M83 19L77 13M117 19L123 13',S,' stroke="#f6c343" stroke-width="3"'),fo:''};};
 O['con-men']=function(F,S){return{d:'<rect x="40" y="58" width="120" height="104" rx="8" fill="#eaf4fb" '+S+'/><rect x="40" y="58" width="120" height="26" rx="8" fill="#3a7bd5"/><text x="100" y="76" text-anchor="middle" font-size="13" font-weight="700" font-family="sans-serif" fill="#fff">MENSUALES x6</text><ellipse cx="78" cy="124" rx="22" ry="18" fill="#cfe6f5" stroke="#7fa7c8"/><ellipse cx="122" cy="124" rx="22" ry="18" fill="#cfe6f5" stroke="#7fa7c8"/>',fo:''};};
 O['con-dia']=function(F,S){return{d:'<rect x="36" y="64" width="128" height="98" rx="8" fill="#f2f8fc" '+S+'/><rect x="36" y="64" width="128" height="26" rx="8" fill="#18a999"/><text x="100" y="82" text-anchor="middle" font-size="13" font-weight="700" font-family="sans-serif" fill="#fff">DIARIAS x30</text><g fill="#cfe6f5" stroke="#7fa7c8">'+[56,84,112,140].map(function(x){return '<ellipse cx="'+x+'" cy="126" rx="11" ry="9"/>';}).join('')+'</g>',fo:''};};
 O['con-tor']=function(F,S){return{d:'<rect x="40" y="58" width="120" height="104" rx="8" fill="#f3f0fb" '+S+'/><rect x="40" y="58" width="120" height="26" rx="8" fill="#6a4fd6"/><text x="100" y="76" text-anchor="middle" font-size="13" font-weight="700" font-family="sans-serif" fill="#fff">TÓRICAS x6</text><ellipse cx="100" cy="124" rx="30" ry="22" fill="#cfe6f5" stroke="#7fa7c8"/><path d="M100 104V144" stroke="#6a4fd6" stroke-width="2"/>',fo:''};};
 O['con-col']=function(F,S){var c=stroke(F);return{d:'<ellipse cx="66" cy="112" rx="36" ry="30" fill="#fff" '+S+'/><circle cx="66" cy="112" r="20" fill='+c+'/><circle cx="66" cy="112" r="8" fill="#111"/><ellipse cx="134" cy="112" rx="36" ry="30" fill="#fff" '+S+'/><circle cx="134" cy="112" r="20" fill='+c+'/><circle cx="134" cy="112" r="8" fill="#111"/><circle cx="60" cy="104" r="3" fill="#fff"/><circle cx="128" cy="104" r="3" fill="#fff"/>',fo:''};};
 O['con-liq']=function(F,S){return{d:'<path d="M74 52H126V62Q140 70 140 88V164Q140 174 130 174H70Q60 174 60 164V88Q60 70 74 62Z" fill="#eaf4fb" '+S+'/><rect x="80" y="30" width="40" height="24" rx="5" fill="#3a7bd5" '+S+'/><rect x="66" y="100" width="68" height="44" rx="4" fill="#fff"/><text x="100" y="120" text-anchor="middle" font-size="11" font-weight="700" font-family="sans-serif" fill="#3a7bd5">SOLUCIÓN</text><text x="100" y="135" text-anchor="middle" font-size="10" font-family="sans-serif" fill="#456">360 ml</text>',fo:''};};
 O['acc-est']=function(F,S){return{d:'<path d="M24 104Q24 70 64 66H136Q176 70 176 104Q176 140 136 144H64Q24 140 24 104Z" '+F+' '+S+'/>'+L('M24 104H176',S,' stroke-opacity=".45"')+'<rect x="92" y="100" width="16" height="9" rx="2" fill="#d9c08a"/>',fo:''};};
 O['acc-kit']=function(F,S){return{d:'<rect x="44" y="44" width="40" height="120" rx="10" fill="#eaf4fb" '+S+'/><rect x="52" y="26" width="24" height="20" rx="4" fill="#3a7bd5"/><rect x="50" y="90" width="28" height="40" rx="3" fill="#fff"/><path d="M100 96H172V170H100Z" '+F+' '+S+'/>'+L('M100 120H172M100 146H172M124 96V170M148 96V170',S,' stroke-opacity=".25"'),fo:''};};
 O['acc-cor']=function(F,S){return{d:L('M30 70Q40 170 100 170Q160 170 170 70',S,' stroke-width="5"')+L('M30 70Q40 170 100 170Q160 170 170 70',F.replace('fill=','stroke='),' stroke-width="3"')+'<rect x="20" y="56" width="20" height="16" rx="6" fill="#222"/><rect x="160" y="56" width="20" height="16" rx="6" fill="#222"/>',fo:''};};
 return O;})();
