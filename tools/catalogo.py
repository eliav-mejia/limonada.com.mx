#!/usr/bin/env python3
"""Catálogo completo (v1.2.8): copia y reduce las fotos del catálogo de limonada.com.mx (WordPress)
a img/catalogo/{caballero,dama}/ y reescribe el bloque <!-- catalogo:inicio --> … <!-- catalogo:fin -->
de portafolio/caballero/ y portafolio/dama/.

    python3 tools/catalogo.py <carpeta limonada_imagenes>   # con subcarpetas caballeros/ y dama/

Necesita ffmpeg. Dama: 1080×1620 → 600×900. Caballero: 400×500 (se recomprime sin cambiar tamaño).
"""
import re, subprocess, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ROMAN = {"Conjunto": "Conjunto", "Saco-Casual": "Saco casual", "vestido": "Vestido"}


def ffmpeg(src, dst, escala):
    dst.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", escala, "-q:v", "5", str(dst)], check=True)


def dama(origen):
    looks = {}
    for f in origen.glob("Limonada-*.jpg"):
        m = re.match(r"Limonada-(\d+)-(Conjunto|Saco-Casual|vestido)-(\d+)\.jpg$", f.name)
        if m:
            looks.setdefault((m[2], int(m[3])), []).append((int(m[1]), f))
    orden = {"Conjunto": 0, "Saco-Casual": 1, "vestido": 2}
    out = []
    for (tipo, n), fotos in sorted(looks.items(), key=lambda k: (orden[k[0][0]], k[0][1])):
        nombre = f"{ROMAN[tipo]} {n}"
        slug = f"{tipo.lower()}-{n:02d}"
        vistas = []
        for i, (_, f) in enumerate(sorted(fotos), 1):
            rel = f"img/catalogo/dama/{slug}-{i}.jpg"
            ffmpeg(f, RAIZ / rel, "scale=600:900")
            vistas.append(rel)
        out.append((slug, nombre, vistas, "600", "900"))
    return out


def caballero(origen):
    out = []
    fotos = sorted((f for f in origen.glob("*.jpg") if f.stem[0].isdigit()), key=lambda f: int(re.match(r"\d+", f.stem)[0]))
    for i, f in enumerate(fotos, 1):
        rel = f"img/catalogo/caballero/modelo-{i:02d}.jpg"
        ffmpeg(f, RAIZ / rel, "scale=400:500")
        out.append((f"modelo-{i:02d}", f"Modelo {i}", [rel], "400", "500"))
    return out


def bloque(linea, items):
    total = sum(len(v) for _, _, v, _, _ in items)
    h = [f'<!-- catalogo:inicio (generado por tools/catalogo.py) -->',
         f'    <section class="catalogo scheme-blue" id="catalogo" aria-labelledby="catalogo-titulo">',
         f'      <div class="container">',
         f'        <div class="section-head" style="margin-bottom:40px">',
         f'          <div><p class="eyebrow">Catálogo completo · {linea}</p><h2 class="h2" id="catalogo-titulo">Todos los modelos<em>.</em></h2></div>',
         f'          <p class="lede">{len(items)} modelos, {total} fotografías. Cada uno se corta a la medida en la tela y el color de tu empresa.</p>',
         f'        </div>',
         f'        <ul class="catalogo__grid" role="list">']
    for slug, nombre, vistas, w, hgt in items:
        n = len(vistas)
        imgs = "".join(
            f'<img src="../../{v}" alt="{nombre}, {linea.lower()}{f", vista {i} de {n}" if n > 1 else ""}" width="{w}" height="{hgt}" loading="lazy">'
            for i, v in enumerate(vistas, 1))
        nota = f"{n} vistas · desliza" if n > 1 else "1 vista"
        h.append(f'          <li class="cat-item" id="{slug}"><figure><div class="cat-item__vistas" tabindex="0" aria-label="{nombre}: {nota}">{imgs}</div>'
                 f'<figcaption><h3>{nombre}</h3><span>{nota}</span></figcaption></figure>'
                 f'<a class="cat-item__cta" href="../../#contacto">Cotizar <span aria-hidden="true">→</span></a></li>')
    h += ['        </ul>', '      </div>', '    </section>', '    <!-- catalogo:fin -->']
    return "\n".join(h)


def escribir(pagina, html):
    p = RAIZ / pagina
    t = p.read_text(encoding="utf-8")
    if "<!-- catalogo:inicio" in t:
        t = re.sub(r"<!-- catalogo:inicio.*?<!-- catalogo:fin -->", lambda _: html, t, flags=re.S)
    else:
        t = t.replace("  </main>", "    " + html + "\n  </main>", 1)
    p.write_text(t, encoding="utf-8")


if __name__ == "__main__":
    origen = Path(sys.argv[1])
    escribir("portafolio/dama/index.html", bloque("Dama", dama(origen / "dama")))
    escribir("portafolio/caballero/index.html", bloque("Caballero", caballero(origen / "caballeros")))
    print("ok")
