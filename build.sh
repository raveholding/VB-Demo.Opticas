#!/bin/sh
# Arma index.html de Óptica Salta sobre la demo armada de Accesorios para Ellos (Sistema VB V27.49: base AlmacenRAVE →
# build_newlook.py → patch_ur.py + patch_ape.py + vb_comercio.py) y encima fuentes/patch_optica.py:
# catálogo de óptica con calibres, probador virtual en la tienda, laboratorio/taller y pacientes en el panel, colores y logos.
# APE = repositorio Accesorios para Ellos (raveholding/Accesoriosparaellos)
set -e
cd "$(dirname "$0")"
APE=${APE:-/home/claude/raveholding/accesoriosparaellos}
cp "$APE/index.html" index.html
python3 fuentes/patch_optica.py index.html
VER=$(grep -o '"ver": "[^"]*"' index.html | head -1 | cut -d'"' -f4)
APE="$APE" python3 fuentes/pwa_optica.py . "optica $VER · armado $(date -u +%Y%m%d%H%M)"
touch .nojekyll
