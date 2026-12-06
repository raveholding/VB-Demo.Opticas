#!/usr/bin/env python3
"""Convierte la demo armada de Accesorios para Ellos (Sistema VB V27 + tienda) en «Óptica Salta»:
armazones recetados con calibres, anteojos de sol, cristales y tratamientos, lentes de contacto y accesorios;
probador virtual (cámara / foto) en la tienda; laboratorio y taller de lentes + pacientes y recetas en el panel.
Uso: python3 fuentes/patch_optica.py <index.html>"""
import re,sys,os,base64
here=os.path.dirname(os.path.abspath(__file__))
path=sys.argv[1]
s=open(path,encoding='utf-8').read()
def rd(f):return open(os.path.join(here,f),encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c>=1,('no encontrado',a[:90])
    if n and c!=n: print('AVISO',c,'ocurrencias (esperaba',n,')',a[:60])
    s=s.replace(a,b)
def block(a,end,new):
    global s
    i=s.index(a);j=s.index(end,i)+len(end);s=s[:i]+new+s[j:]
def jsq(t):return t.replace('\\','\\\\').replace('"','\\"').replace('\r','').replace('\n','\\n').replace('</','<\\/')
# ---- 1) categorías y catálogo ----
C=[('nl-rec','Armazones recetados','#10284A','Armazones'),('nl-sol','Anteojos de sol','#1C3F6E','Anteojos de sol'),('nl-cri','Cristales y tratamientos','#2A4A75','Cristales'),
   ('nl-con','Lentes de contacto','#3D6497','Contacto'),('nl-acc','Estuches y accesorios','#5B7FAE','Accesorios')]
block('function nlCats(){return[',"alcohol:false}];}","function nlCats(){return["+",\n ".join("{id:'%s',name:'%s',color:'%s',mNom:'%s',mTitle:'%s',layout:'grid',alcohol:false}"%(a,b,c,d,b) for a,b,c,d in C)+"];}")
# [id, nombre, categoría, precio $, costo, tabla (calibres), colores, mayorista, género]
FAM=[('rec-rec','Armazón rectangular de acetato','nl-rec',89900,.40,'cal',['negro','carey','azul'],0,'u'),
 ('rec-red','Armazón redondo de metal','nl-rec',94900,.40,'cal',['dorado','plata','negro'],0,'u'),
 ('rec-way','Armazón clásico de acetato','nl-rec',84900,.40,'cal',['negro','carey','bordo'],0,'u'),
 ('rec-cat','Armazón ojo de gato','nl-rec',99900,.40,'cal',['carey','negro','rosa'],0,'m'),
 ('rec-hex','Armazón hexagonal de metal','nl-rec',104900,.42,'cal',['dorado','plata'],0,'u'),
 ('rec-air','Armazón al aire de titanio','nl-rec',139900,.45,'cal',['plata','plomo'],0,'u'),
 ('rec-kid','Armazón infantil flexible','nl-rec',64900,.38,'calk',['azul','rosa','verde'],0,'u'),
 ('sol-avi','Anteojos de sol aviador polarizados','nl-sol',119900,.42,'cals',['dorado','plata','negro'],0,'u'),
 ('sol-way','Anteojos de sol clásicos polarizados','nl-sol',109900,.42,'cals',['negro','carey'],0,'u'),
 ('sol-ova','Anteojos de sol oversize','nl-sol',99900,.40,'cals',['negro','carey','rosa'],0,'m'),
 ('sol-dep','Anteojos de sol deportivos','nl-sol',89900,.40,'u',['negro','azul'],0,'u'),
 ('cri-mon','Cristales monofocales orgánicos 1.50 (par)','nl-cri',38000,.35,'u',['incoloro'],0,'u'),
 ('cri-pol','Cristales monofocales policarbonato 1.59 (par)','nl-cri',58000,.35,'u',['incoloro'],0,'u'),
 ('cri-hi','Cristales monofocales alto índice 1.67 (par)','nl-cri',96000,.38,'u',['incoloro'],0,'u'),
 ('cri-pro','Cristales multifocales progresivos (par)','nl-cri',189000,.40,'u',['incoloro'],0,'u'),
 ('cri-bif','Cristales bifocales (par)','nl-cri',72000,.36,'u',['incoloro'],0,'u'),
 ('cri-ocu','Cristales ocupacionales para computadora (par)','nl-cri',112000,.38,'u',['incoloro'],0,'u'),
 ('cri-sol','Cristales de sol graduados (par)','nl-cri',85000,.38,'u',['gris','marron','verde'],0,'u'),
 ('cri-neu','Cristales sin aumento (par)','nl-cri',18000,.30,'u',['incoloro'],0,'u'),
 ('tra-ar','Tratamiento antirreflejo premium','nl-cri',32000,.30,'u',['incoloro'],0,'u'),
 ('tra-blu','Filtro de luz azul','nl-cri',28000,.30,'u',['incoloro'],0,'u'),
 ('tra-fot','Fotocromático (se oscurece al sol)','nl-cri',65000,.35,'u',['fotogris','marron'],0,'u'),
 ('con-men','Lentes de contacto mensuales (caja x6)','nl-con',42000,.45,'u',['incoloro'],1,'u'),
 ('con-dia','Lentes de contacto diarias (caja x30)','nl-con',36000,.45,'u',['incoloro'],1,'u'),
 ('con-tor','Lentes de contacto tóricas para astigmatismo (x6)','nl-con',69000,.46,'u',['incoloro'],1,'u'),
 ('con-col','Lentes de contacto de color (par)','nl-con',29000,.40,'u',['azul','verde','miel'],1,'u'),
 ('con-liq','Solución multipropósito 360 ml','nl-con',14500,.40,'u',['incoloro'],1,'u'),
 ('acc-est','Estuche rígido para anteojos','nl-acc',9500,.30,'u',['negro','azul','carey'],1,'u'),
 ('acc-kit','Kit de limpieza (spray + paño)','nl-acc',7900,.30,'u',['azul'],1,'u'),
 ('acc-cor','Cordón sujetador','nl-acc',5500,.30,'u',['negro','dorado'],1,'u')]
block('function nlFams(){return[',']];}',"function nlFams(){return[\n"+",\n".join(" ['%s','%s','%s',%d,%.2f,'%s',[],0,0,0,[%s],%d,'%s']"%(a,b.replace("'","\\'"),c,d,e,ch,",".join("'%s'"%x for x in f),g,gg) for a,b,c,d,e,ch,f,g,gg in FAM)+"];}")
rep("marron:['Marrón','#6b4a2f']}","marron:['Marrón','#6b4a2f'],carey:['Carey','#7a4a26'],bordo:['Bordó','#6d1f2f'],plomo:['Gris plomo','#4b4f56'],incoloro:['Incoloro','#e4eef5'],fotogris:['Gris (se oscurece)','#5d646c'],miel:['Miel','#b07a2a']}")
# calibres (ancho de cada cristal, en mm): son los «talles» de los armazones
rep("ani:['14','16','18','20','22'],u:['U']};","ani:['14','16','18','20','22'],cal:['50','52','54'],calk:['44','46','48'],cals:['55','58','61'],u:['U']};")
rep(" u:{U:{}}};"," cal:{50:{},52:{},54:{}},calk:{44:{},46:{},48:{}},cals:{55:{},58:{},61:{}},\n u:{U:{}}};")
block('function nlTikTok(){return[','];}',"""function nlTikTok(){return[
 {code:'OP-101',title:'¿Qué armazón va con tu cara? Probalo en 10 segundos',fam:'rec-rec',views:512000},
 {code:'OP-102',title:'Calibre 50, 52 o 54: cómo elegir el ancho del cristal',fam:'rec-red',views:388000},
 {code:'OP-103',title:'Aviador polarizado: la diferencia al manejar',fam:'sol-avi',views:701000},
 {code:'OP-104',title:'Progresivos: ver de lejos y de cerca con un solo anteojo',fam:'cri-pro',views:244000},
 {code:'OP-105',title:'Filtro de luz azul: ¿sirve para la compu?',fam:'tra-blu',views:633000},
 {code:'OP-106',title:'Ojo de gato: el armazón que más nos piden',fam:'rec-cat',views:295000},
 {code:'OP-107',title:'Cómo medir tu distancia pupilar con una tarjeta',fam:'rec-way',views:458000},
 {code:'OP-108',title:'Fotocromáticos: claros adentro, oscuros al sol',fam:'tra-fot',views:187000}];}""")
# ---- 2) promociones del rubro ----
rep("{id:'pr-2x1',name:'2x1 en gorras',type:'2x1',fam:['gor-bei','gor-tru'],on:true,note:'Llevás 2 gorras de estos modelos y la de menor precio va sin cargo (ejemplo).'}",
    "{id:'pr-2x1',name:'2x1 en solución para lentes de contacto',type:'2x1',fam:['con-liq'],on:true,note:'Llevás 2 soluciones y la de menor precio va sin cargo (ejemplo).'}")
rep("cats:['nl-gor','nl-rel','nl-ani','nl-len','nl-acc'],on:true,note:'Desde 3 productos de estas categorías, 15 % de descuento (ejemplo).'}",
    "cats:['nl-con'],on:true,note:'Desde 3 cajas de lentes de contacto, 15 % de descuento (ejemplo).'}")
s=s.replace("name:'Volumen: 3 productos o más −15 %'","name:'Lentes de contacto: 3 cajas o más −15 %'")
rep("{id:'pr-combo',name:'Combo reloj + accesorio −10 %',type:'combo',catsA:['nl-rel'],catsB:['nl-gor','nl-ani','nl-len','nl-acc'],pct:10,on:true,note:'Llevando un reloj y una gorra, joya, lentes o accesorio, 10 % de descuento sobre los dos (ejemplo).'}",
    "{id:'pr-combo',name:'Armazón + cristales −15 %',type:'combo',catsA:['nl-rec','nl-sol'],catsB:['nl-cri'],famB:'cri-',pct:15,on:true,note:'Llevando un armazón y sus cristales, 15 % de descuento sobre los dos (ejemplo).'}")
rep("why='combo reloj + accesorio';","why='armazón + cristales';")
# el combo descuenta el armazón y el par de cristales (no los tratamientos, que están en la misma categoría)
rep("b=el.filter(x=>(r.catsB||[]).includes(x.p.rubro));if(a.length&&b.length){const mn=q=>Math.min(...q.map(x=>x.l.price));","b=el.filter(x=>(r.catsB||[]).includes(x.p.rubro)&&(!r.famB||String(x.p.fam||'').indexOf(r.famB)===0));if(a.length&&b.length){const mn=q=>Math.min(...q.map(x=>x.l.price));")
# sin venta por mayor en la óptica
s=re.sub(r"(\{id:'pr-may[12]',name:'[^']*',type:'amt',min:\d+,pct:\d+,on:)true",r"\1false",s)
s=s.replace('**2x1 en gorras**, **−15 % llevando 3 productos** y **precio mayorista desde $ 150.000** (ejemplo).','**Armazón + cristales −15 %** y **3 cajas de lentes de contacto −15 %** (ejemplo).')
s=s.replace('**2x1 on caps**','**Frame + lenses 15 % off**')
# cupón de bienvenida
s=s.replace("code:'TIKTOK10'","code:'VISION10'").replace("note:'Bienvenida: 10 % en el primer pedido para quien llega desde el link de la bio de TikTok (ejemplo)'","note:'Bienvenida: 10 % en tu primer pedido online (ejemplo)'")
s=s.replace("/TIKTOK/i.test(x.code)","/VISION/i.test(x.code)")
s=s.replace("reward:'Un alfajor de regalo cada 10 compras (ejemplo)'","reward:'Un kit de limpieza de regalo cada 10 compras (ejemplo)'")
# ---- 3) datos de ejemplo: ventas, pedidos online, proveedores, mensajes ----
block("const famW={","};","const famW={'rec-rec':6,'rec-red':5,'rec-way':5,'rec-cat':4,'rec-hex':2,'rec-air':2,'rec-kid':2,'sol-avi':5,'sol-way':4,'sol-ova':3,'sol-dep':2,'cri-mon':6,'cri-pol':3,'cri-hi':2,'cri-pro':3,'cri-bif':1,'cri-ocu':1,'cri-sol':2,'cri-neu':1,'tra-ar':5,'tra-blu':4,'tra-fot':2,'con-men':4,'con-dia':3,'con-tor':1,'con-col':2,'con-liq':5,'acc-est':4,'acc-kit':4,'acc-cor':2};")
for a,b in [("[[find('rel-bri','dorado','U'),1],[find('col-dij','dorado','U'),1]]","[[find('sol-avi','dorado','58'),1],[find('acc-est','negro','U'),1]]"),
 ("[[find('gor-pla','negro','U'),2]]","[[find('con-men','incoloro','U'),2]]"),
 ("[[find('rel-cro','plata','U'),1],[find('pul-ace','plata','U'),1]]","[[find('rec-red','dorado','52'),1],[find('cri-pol','incoloro','U'),1],[find('tra-ar','incoloro','U'),1]]"),
 ("[[find('gor-bei','azul','U'),1],[find('len-avi','negro','U'),1]]","[[find('sol-way','negro','55'),1],[find('acc-kit','azul','U'),1]]"),
 ("[[find('col-cad','plata','U'),1]]","[[find('con-liq','incoloro','U'),1]]"),
 ("[[find('rel-cla','dorado','U'),1]]","[[find('rec-rec','carey','52'),1],[find('cri-mon','incoloro','U'),1]]")]:
    rep(a,b)
rep("const rel=S.products.filter(p=>p.fam==='rel-bri'||p.fam==='rel-cro').slice(0,4);","const rel=S.products.filter(p=>p.fam==='rec-rec'||p.fam==='rec-red').slice(0,4);")
rep("observaciones:'Compra de relojes (ejemplo)'","observaciones:'Compra de armazones (ejemplo)'")
rep("const bij=S.products.filter(p=>p.fam==='col-dij'||p.fam==='pul-ace').slice(0,4);","const bij=S.products.filter(p=>p.fam==='con-men'||p.fam==='con-liq').slice(0,4);")
rep("observaciones:'Compra de cadenas y pulseras (ejemplo) · a cuenta corriente'","observaciones:'Compra de lentes de contacto y soluciones (ejemplo) · a cuenta corriente'")
rep("'Distribuidora de Relojes Norte S.A. (ejemplo)'","'Distribuidora de Armazones del Norte S.A. (ejemplo)'")
s=s.replace("'Importadora Accesorios S.R.L. (ejemplo)'","'Laboratorio Óptico Central S.R.L. (ejemplo)'")
rep("'Bijouterie Mayorista del Norte (ejemplo)'","'Contactología Mayorista Salta (ejemplo)'")
for a,b in [('¡Hola! ¿El reloj con brillos dorado lo tienen en el local?','¡Hola! ¿El armazón redondo dorado lo tienen en calibre 52?'),
 ('¿Tienen guía de talles para los anillos?','¿Cuánto tardan los cristales progresivos?'),
 ('Entraron relojes y gorras nuevas. ¿Te mando la lista?','Entraron armazones nuevos. ¿Te mando el catálogo?'),
 ("'Bijou Norte, revendedora (ejemplo)'","'Óptica del Valle, cliente con cuenta (ejemplo)'"),
 ('Ordenar vitrinas y reponer exhibidores','Ordenar exhibidores de armazones y limpiar los probadores'),
 ("reward:'Un accesorio de regalo (hasta $ 12.000) — ejemplo'","reward:'Un estuche rígido de regalo (hasta $ 12.000) — ejemplo'"),
 ("{id:'e1',name:'Vendedor de mostrador (ejemplo)'","{id:'e1',name:'Óptico de mostrador (ejemplo)'"),
 ("{id:'pu_sal',name:'Mostrador y ventas'","{id:'pu_sal',name:'Mostrador y probadores'")]:
    if a in s: s=s.replace(a,b)
    else: print('AVISO no encontrado',a[:50])
rep("S.products.filter(p=>p.fam==='acc-cin'||p.fam==='acc-buf'||p.fam==='acc-car').slice(0,5)","S.products.filter(p=>p.fam==='acc-est'||p.fam==='acc-kit'||p.fam==='acc-cor').slice(0,5)")
rep("hours:pk.hours?'Lunes a sábados · '+pk.hours.replace(/^Lunes a sábados de /,'de '):''","hours:pk.hours||''")
# ---- 4) tienda (iframe): textos, más vendidos, banners y fichas ----
rep("var AP_DESC={","var AP_DESC0={")
rep("var AP_ACC=['nl-gor','nl-rel','nl-ani','nl-len','nl-acc'];",
    "var AP_DESC={'nl-rec':'Armazón para anteojos recetados. Probátelo con la cámara en el probador virtual, elegí el calibre (ancho del cristal) y sumale los cristales de tu receta.','nl-sol':'Anteojos de sol con protección UV400. También se pueden hacer con tu graduación.','nl-cri':'Cristales tallados en nuestro laboratorio a la medida de tu receta y de tu armazón (ejemplo).','nl-con':'Lentes de contacto originales con vencimiento a la vista. Necesitás tu receta de contactología (ejemplo).','nl-acc':'Para cuidar y llevar tus anteojos todos los días.'};\\nvar AP_ACC=['nl-rec','nl-sol','nl-cri','nl-con','nl-acc'];")
rep("'Producto de temporada, elegido para combinar con todo. Mirá la guía de medidas para elegir tu talle.'","'Producto de óptica. Consultá por WhatsApp con un óptico.'")
rep("var AP_BEST=['rel-bri','gor-bei','col-dij','rel-cro','gor-pla','len-avi'];","var AP_BEST=['rec-rec','sol-avi','rec-cat','rec-red','sol-way','rec-way'];")
rep("t:'Relojes, gorras, cadenas y más',s:'Lo que viste en TikTok, a un toque.',b:'Comprar ahora',a:'best',art:['gor-bei','#E8DFCC','rel-cla','#C9A24A']","t:'Probate los anteojos online',s:'Con la cámara o una foto, a escala real.',b:'Ver armazones',a:'best',art:['rec-rec','#E3ECF5','sol-avi','#5BB8E8']")
rep("art:['ani-sel','#C9A24A','col-cad','#C4C6CC']","art:['rec-cat','#5BB8E8','tra-blu','#E3ECF5']")
rep("art:['abr-hbo','#D8CDB5','len-avi','#C9A24A']","art:['con-men','#E3ECF5','rec-red','#5BB8E8']")
rep("Estilo para todos los días","Anteojos, cristales y contacto")
rep("talle o stock por WhatsApp","stock y receta por WhatsApp")
s=s.replace("['swap','Cambios por talle']","['swap','Garantía de adaptación']").replace('Cambios por talle según la política del local','Garantía de adaptación de 30 días según la política de la óptica')
rep("KGC={'nl-rem':.3,","KGC={'nl-rec':.3,'nl-sol':.3,'nl-cri':.2,'nl-con':.3,'nl-rem':.3,")
s=s.replace("var wide=['nl-acc','nl-cal','nl-gor','nl-rel','nl-ani','nl-len'].indexOf(cat)>=0","var wide=['nl-acc','nl-cal','nl-gor','nl-rel','nl-ani','nl-len','nl-rec','nl-sol','nl-cri','nl-con'].indexOf(cat)>=0")
# en la óptica los «talles» de los armazones son calibres (ancho de cada cristal, en mm)
for a,b in [("'Talle único'","'Medida única'"),("Talle '+esc(s)+' <","Calibre '+esc(s)+' <"),('>Talle<','>Calibre<'),
            ("Talle <button type=\\\"button\\\" class=\\\"nl-link\\\" id=\\\"nl-gol\\\">Ver tabla de medidas<\\/button>","Calibre · ancho del cristal (mm) <button type=\\\"button\\\" class=\\\"nl-link\\\" id=\\\"nl-gol\\\">¿Cómo elijo?<\\/button>"),
            ("'Elegí tu talle'","'Elegí el calibre'"),("'Elegí un talle para continuar'","'Elegí el calibre para continuar'"),("esc('Talle '+s+","esc('Calibre '+s+"),
            ("', talle '+ST.size","', calibre '+ST.size"),("'Llegaste al stock disponible de este talle'","'Llegaste al stock disponible de este calibre'"),
            ("l:'Espalda',t:garment(","l:'Otra vista',t:garment(")]:
    if a in s: s=s.replace(a,b)
    else: print('AVISO tienda no encontrado',a[:60])
# ---- 5) frente de la tienda: textos e ilustraciones (reemplaza la configuración FX dentro del iframe) ----
i=s.index('window.FX={kicker:');j=s.index(']};',s.index('pays:[',i))+3
s=s[:i]+jsq(rd('opt_frames.js')+'\n'+rd('fx_cfg_optica.js'))+s[j:]
# ---- 6) probador virtual dentro de la tienda (iframe) ----
endp='\\n<\\/body><\\/html>";'
assert s.count(endp)==1
B='<style id=\\"op-css\\">'
if B in s:
    i=s.index(B);s=s[:i]+s[s.index(endp):]
s=s.replace(endp,B+jsq(rd('opt_store.css'))+'<\\/style><script>'+jsq(rd('opt_store.js'))+'<\\/script>'+endp)
# ---- 7) panel: laboratorio y taller de lentes, pacientes y recetas ----
P0,P1='/*OPT-BEGIN*/','/*OPT-END*/'
pblock=P0+'\n'+rd('opt_frames.js')+'\n'+rd('opt_panel.js')+'\n'+P1+'\n'
if P0 in s:
    i=s.index(P0);j=s.index(P1)+len(P1)+1;s=s[:i]+pblock+s[j:]
else:
    a='/*UR-END*/\n';assert s.count(a)==1;s=s.replace(a,a+pblock)
css=rd('opt_panel.css')
if 'id="op-panel-css"' in s: s=re.sub(r'<style id="op-panel-css">.*?</style>',lambda m:'<style id="op-panel-css">'+css+'</style>',s,flags=re.S)
else: s=s.replace('</head>','<style id="op-panel-css">'+css+'</style></head>',1)
# ---- 7b) rol «Técnico de laboratorio» (PIN 5555) con permiso «lab»; supervisor y mostrador también ven el taller ----
rep("{id:'u3',name:'Mostrador',role:'mostrador',pin:'0000'}]","{id:'u3',name:'Mostrador',role:'mostrador',pin:'0000'},{id:'u6',name:'Técnico de laboratorio',role:'tecnico',pin:'5555'}]")
rep("repartidor:['reparto_drive'],","repartidor:['reparto_drive'],tecnico:['lab'],")
rep("mostrador:['sell','cash_mov','tasks','customers','crm','security','reparto','reparto_rend']","mostrador:['sell','cash_mov','tasks','customers','crm','security','reparto','reparto_rend','lab']")
rep("'reparto','reparto_rend'].concat(IS_CLIENT?[]:['transfer_funds'","'reparto','reparto_rend','lab'].concat(IS_CLIENT?[]:['transfer_funds'")
rep("repartidor:'Repartidor',contador:","repartidor:'Repartidor',tecnico:'Técnico de laboratorio',contador:")
rep("Mostrador · 0000 / Repartidor · 3333","Mostrador · 0000 / Técnico de laboratorio · 5555 / Repartidor · 3333")
# ---- 8) marca, contacto y datos del local (de ejemplo) ----
rep('<title>Accesorios para Ellos · Moda Salta Capital — Demo</title>','<title>Óptica Salta · Anteojos, cristales y probador virtual — Demo Sistema VB</title>')
TX=[('Relojes, gorras y accesorios · Salta · Argentina','Óptica · anteojos, cristales y contacto · Salta · Argentina'),
 ('Relojes, gorras y accesorios · Salta','Óptica · anteojos y contacto · Salta'),
 ('Watches, caps & accessories · Salta','Optician · glasses & contact lenses · Salta'),('Fashion store · Salta','Optician · Salta'),
 ('Caseros 1036, Salta, Argentina','Salta Capital, Argentina'),('Caseros+1036+Salta+Argentina','Salta+Capital+Argentina'),
 ('Caseros 1036, Salta Capital','Salta Capital (dirección de ejemplo)'),('Caseros 1036','Salta Capital (dirección de ejemplo)'),
 ("phone:'(387) 474-7135',wa:'5493874747135',ig:'accesorios_para_ellos'","phone:'(387) 448-4132',wa:'5493874484132',ig:''"),
 ("social:[{k:'instagram',label:'Instagram',handle:'@accesorios_para_ellos',url:'https://www.instagram.com/accesorios_para_ellos/'}]","social:[]"),
 ('Lunes a sábados de 10 a 14 y de 17 a 22','Lunes a viernes de 9 a 13 y de 17 a 21 · sábados de 9 a 13 (ejemplo)'),
 ('vincularbusiness.github.io/accesorios-para-ellos-vb','raveholding.github.io/VB-Demo.Opticas'),('accesorios-para-ellos-vb','VB-Demo.Opticas'),
 ('svb-accesorios-demo-v4','svb-optica-demo-v1'),
 ('Vi%20la%20demo%20de%20Accesorios%20para%20Ellos','Vi%20la%20demo%20de%20%C3%93ptica%20Salta'),
 ('ACCESORIOS PARA ELLOS','ÓPTICA SALTA'),('Accesorios para Ellos','Óptica Salta'),('accesorios_para_ellos','opticasalta'),
 ('Clientes VIP','Pacientes VIP')]
parts=re.split(r'(data:[a-z/+-]+;base64,[A-Za-z0-9+/=]+)',s)
for k in range(0,len(parts),2):
    for a,b in TX: parts[k]=parts[k].replace(a,b)
s=''.join(parts)
# ---- 9) colores: azul noche, celeste y gris perla (óptica) sobre la paleta verde petróleo / arena / oro ----
HEX=[('#14302C','#10284A'),('#1F4A42','#1C3F6E'),('#25403B','#1A3560'),('#2F4D47','#2A4A75'),('#0E1A18','#0A1628'),('#15262A','#0F1E35'),('#17211F','#121E30'),
 ('#44504B','#475569'),('#66706B','#64748B'),('#8A938E','#8C99AB'),('#B8924A','#5BB8E8'),('#8F6F34','#1F7FBF'),('#8A6D1F','#1F7FBF'),('#D9BC82','#A9DBF5'),('#E9D3A2','#CBEAFB'),
 ('#F6F4EF','#F4F7FA'),('#E8E3D8','#E2E8F0'),('#E6E1D6','#E1E7EF'),('#ECE7DC','#E8EDF3'),('#F0EDE6','#EEF2F7'),('#EFECE4','#ECF0F5'),('#D9D3C5','#CDD6E1'),('#CFC8B9','#C3CDDA'),
 ('#F3F0E8','#F1F5F9'),('#F1EEE6','#F1F5F9'),('#F3EFE6','#F1F5F9'),('#F5F2EB','#F1F5F9'),('#F3F0E9','#F1F5F9'),('#DDD7CA','#D3DBE5'),('#E8DFCC','#E3ECF5'),('#C9A24A','#5BB8E8'),('rgba\\(20,48,44,','rgba(16,40,74,')]
parts=re.split(r'(data:[a-z/+-]+;base64,[A-Za-z0-9+/=]+)',s)
for k in range(0,len(parts),2):
    for a,b in HEX: parts[k]=re.sub(a+(r'(?![0-9a-fA-F])' if a.startswith('#') else ''),b,parts[k],flags=re.I)
s=''.join(parts)
# los colores de producto (dorado, carey) no son de marca: se restituyen
s=s.replace("dorado:['Dorado','#5BB8E8']","dorado:['Dorado','#c9a24a']")
# ---- 10) logos ----
def b64(f):return 'data:image/png;base64,'+base64.b64encode(open(os.path.join(here,f),'rb').read()).decode()
m=re.search(r'const LOGO_MENU="(data:[^"]+)"',s);s=s.replace(m.group(1),b64('logo_menu.png'))
m=re.search(r'const LOGO_TICKET="(data:[^"]+)"',s);s=s.replace(m.group(1),b64('logo_ticket.png'))
open(path,'w',encoding='utf-8').write(s)
print('óptica ok',len(s))
