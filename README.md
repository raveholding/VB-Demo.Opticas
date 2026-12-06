# Óptica Salta · Demo Sistema VB (óptica con probador virtual)

Demo para ópticas sobre el **Sistema VB V27.49** (misma base y estética que Accesorios para Ellos y Bazar Salta). Archivo único `index.html` (HTML5/PWA, datos en el navegador).

- **Tienda online:** `#menu`
- **Panel del equipo:** `#acceso` — ADMIN 1234 · Supervisor 1111 · Mostrador 0000 · **Técnico de laboratorio 5555** · Repartidor 3333
- Publicada en GitHub Pages: https://raveholding.github.io/VB-Demo.Opticas/

## Lo nuevo para la óptica

### Probador virtual (tienda)
- El paciente se prueba los armazones con la **cámara del celular**, **subiendo una foto** o con **dos modelos de ejemplo** (ilustraciones, sin personas reales).
- **Escala real:** ubica sus pupilas y carga su **distancia pupilar (DP)**, o la mide sosteniendo una **tarjeta** (85,6 mm). Con eso el armazón se dibuja en milímetros sobre la cara: al cambiar el **calibre** (ancho de cada cristal: 50 / 52 / 54) se ve más ancho o más angosto.
- Indicador de ajuste por calibre (ideal / grande / chico según DP + puente), calibre recomendado y stock por calibre.
- Dibujo con las medidas **calibre □ puente – varilla** y explicación de dónde leerlas en los anteojos actuales.
- **Cristales:** monofocales (orgánico 1.50, policarbonato 1.59, alto índice 1.67), progresivos, bifocales, ocupacionales, sin aumento, solares graduados. **Tratamientos:** antirreflejo, filtro de luz azul, fotocromático. Recomienda alto índice con graduaciones altas y bloquea orgánico en armazones al aire.
- **Receta:** escribir OD/OI (esfera, cilindro, eje, adición, con validación), subir foto de la receta o «no tengo receta» (coordina control).
- «Guardar para comparar» hasta 4 fotos con distintos armazones. Seguimiento automático de la cara donde el navegador lo permite (Shape Detection API); si no, los ojos se ubican a mano.
- **Agregar al carrito:** suma armazón + cristales + tratamientos al carrito (checkout con Mercado Pago simulado, transferencia o en el local) y crea la **orden de laboratorio** (OPT-10xx) con la foto del probador.
- Entradas: botón «Probador virtual» en la portada, banda «Probate los anteojos antes de comprar», ícono de anteojos en el encabezado y botón «Probátelos con la cámara» en cada armazón.

### Laboratorio y taller (panel → Pedidos y reparto)
- Tablero por etapas: **Pedido online → En cola → Tallado → Montaje → Control de calidad → Listo para retirar → Entregado**, con fecha prometida, atrasos, filtros y búsqueda.
- **Ficha de taller** para el técnico: paciente, armazón (calibre □ puente – varilla con dibujo acotado), cristal y tratamientos, receta OD/OI, foto de la receta y del probador, y cálculos: **descentrado por lado**, **diámetro mínimo del cristal** (orientativo), **altura de montaje**, **equivalente esférico** y **transposición**. Avisos: graduación alta, progresivos en armazón bajo, armazón al aire, receta pendiente.
- **Control de calidad** obligatorio (5 puntos) antes de pasar a «Listo», notas del técnico, historial, **orden de taller imprimible (A5)** y **aviso por WhatsApp** «tus anteojos están listos».
- **Nueva orden en el mostrador** (también con armazón propio del paciente).
- **Pacientes y recetas:** historial de recetas, DP, órdenes, aviso de **control vencido** (más de un año) y recordatorio por WhatsApp.
- El checkout de la tienda vincula la orden de laboratorio con el pedido online (nombre, celular y estado del pago).
- Rol **Técnico de laboratorio** (PIN 5555): entra directo al taller.

### Catálogo de ejemplo
Armazones recetados (rectangular, redondo, clásico, ojo de gato, hexagonal, al aire, infantil) con calibres; anteojos de sol (aviador, clásico, oversize, deportivo); cristales y tratamientos; lentes de contacto y solución; estuches y accesorios. Promos: **armazón + cristales −15 %**, 3 cajas de lentes de contacto −15 %, 2x1 en solución, cupón **VISION10**.

## Armado
`./build.sh` toma el `index.html` armado de Accesorios para Ellos (`APE=/ruta/a/Accesoriosparaellos`) y aplica `fuentes/patch_optica.py`:
- `fuentes/opt_frames.js` — dibujo de armazones a escala (mm), compartido por tienda y panel
- `fuentes/fx_cfg_optica.js` — textos del frente e ilustraciones de productos
- `fuentes/opt_store.js/.css` — probador virtual (dentro de la tienda)
- `fuentes/opt_panel.js/.css` — laboratorio y taller, pacientes y recetas
- `fuentes/mk_logo.py`, `fuentes/pwa_optica.py` — logos, íconos y app instalable

## Límites
Todo dato es de ejemplo (precios, stock, pacientes, recetas). La medida de DP con tarjeta y los cálculos del taller son **orientativos**: el óptico confirma DP y altura con el paciente. El pago con Mercado Pago, WhatsApp y los envíos son simulados. Probado en Chrome (compu y celular emulado, cámara simulada); no se probó en Safari ni en celulares físicos. Finanzas y Contabilidad no se muestran (como en todas las demos).

Desarrollado por VINCULAR BUSINESS · (387) 4484132 · vincularbusiness@gmail.com

## V27.64 · estética final de Vincular Business (06/12/2026)
- Negro y naranja como el resto de las demos; Configuración por secciones con **Funciones** que se prenden y apagan. Plan VB Pro (sistema personalizado al rubro). No cambia ninguna función.
- Se aplica con `python3 <AlmacenRAVE>/tools/demos/vb_final.py pro index.html` (idempotente).
