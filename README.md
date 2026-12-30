# limonada.com.mx

Limonada: sastrería ejecutiva en la Ciudad de México desde 1997. **Trajes a la medida para caballero y dama** y
uniformes ejecutivos para empresas y organizaciones.

**Variante B** de `../ARQUITECTURA-WEB-ETAPAS.md`: **portafolio editorial estático** (HTML + CSS + JS vanilla, sin build),
con reglas de servidor en `_headers` y señales de derechos (`robots.txt`, `.well-known/tdmrep.json`).

Estilo: gaceta de sastrería retro. Fondos solo crema `#ede2cd` (acentos amarillo `#f3c12c` y verde `#7a7229`) o blanco (acentos azul `#133951` y `#6a95b1`), alternados por sección con `.scheme-warm` / `.scheme-blue`; DM Serif Display + DM Sans +
DM Mono. Las láminas I–VIII usan fotografías del catálogo de limonada.com.mx (caballeros y colecciones dama). Logotipo: solo tipografía «limonada.com.mx».

**Estado: v1.2.3 · fase interna** (numeración en `_interno/README.md`; la base «3.0.0» equivale a v1.0.0). Publicado en <https://eliav-mejia.github.io/limonada.com.mx/> (GitHub Pages, rama `main`, raíz).

## Probar en local

```
python3 -m http.server 8126   # desde esta carpeta → http://localhost:8126   (Windows: py -m http.server 8126)
```

Todas las rutas son relativas: funciona en la raíz del dominio y en la subcarpeta de github.io. Excepción: `404.html`
calcula la raíz del sitio con un script porque GitHub Pages lo sirve en cualquier URL.

## Estructura

```
index.html                  inicio: banner (video en bucle + botón «Descubre» para bajar), héroe + lámina I, cinta, adelanto del portafolio, manifiesto, garantías, tecnología,
                            oficio, servicios (etiqueta personalizada), contacto (formulario → correo a ventas@)
portafolio/index.html       índice sin scroll: dos columnas animadas que llevan a caballero/ y dama/
portafolio/caballero/       láminas I–IV con ficha (piezas, tela, corte, ocasión)
portafolio/dama/            láminas V–VIII con ficha
privacidad/index.html       aviso de privacidad (texto base: revisar con asesoría legal)
vestidos/index.html         redirige a portafolio/dama/ (URL del sitio anterior)
distribuidores-new/         mapa de México (SVG en línea, Natural Earth) con la CDMX en verde
404.html                    redirige al inicio toda URL inexistente (ver «Decisión» abajo; se edita a mano)
img/favicon.svg             cuello de camisa verde; favicon.ico (raíz) es la copia 16/32/48 px para navegadores y buscadores
css/site.css                capa 1: tokens y base
css/layout.css              capa 2: estructura (contenedor, cabecera, rejillas, pie)
css/brand.css               capa 3: componentes de marca (láminas, sello, cinta, garantías, etiqueta…)
css/moderno.css             estilo alterno «Moderno» (sans, esquinas redondeadas, sombras suaves) bajo [data-style="moderno"];
                            el botón Editorial/Moderno del menú lo activa y se guarda en localStorage (limonada-estilo)
css/colores.css             v1.2.2: las tres variantes de COLOR (Limonada · Terracota · Blanco) como tokens bajo [data-color];
                            fotos con mix-blend-multiply (el blanco toma el color de cada paleta); muestras del selector
css/premium.css             estilo «Premium» (botones y tipografía de lujo) bajo [data-style="premium"], sin colores propios.
                            COMPILADO con Tailwind CSS v4 desde tools/estilo-premium/premium.src.css (no editar a mano);
                            muestra .solo-premium (lookbook «Dama Premium» con las cuatro láminas dama)
js/main.js                  menú, selectores Estilo (Retro / Moderno / Premium) × Color (Limonada / Terracota / Blanco) = 9
                            combinaciones (localStorage limonada-estilo y limonada-color; ?estilo=premium&color=blanco las fija),
                            aparición al desplazar, filtro del portafolio, formulario por mailto
js/whatsapp.js              v1.2.0: botón flotante + pop-up de dos pasos → n8n (opcional) → wa.me/5215614800424 con «Ref LIM-XXXX»;
                            eventos GA4 (whatsapp_click, lead_filter_view, lead_filter_step2, generate_lead, lead_filter_skip,
                            whatsapp_open) si hay gtag/dataLayer. Webhook: data-webhook en la etiqueta <script> (vacío = no envía)
tools/wpcode.py             empaqueta el mismo CSS + JS como fragmento de WPCode → tools/wordpress/whatsapp-wpcode.html
img/banner/                 v1.2.3: banner del inicio. banner.webm (0.96 MB) + banner.mp4 (1.2 MB) + banner-poster.jpg, sin sonido,
                            recortados de img/gifs/Diseno-sin-titulo-1.gif (32 MB, original FUERA de Git por .gitignore):
                            ffmpeg -i <gif> -vf "crop=1152:520:0:64" (quita las franjas negras) → libx264 crf 26 / vp9 crf 38
img/fotos/*.jpg             SOLO fotos de fondo blanco (v1.2.2): 02-consejo, 03-tres-piezas (caballero) y 05–08 (dama).
                            Retiradas: 01-ejecutivo (degradado lila), 04-gala (muro de piedra), 09-terraza y 10-rosa (exteriores)
tools/estilo-premium/       fuente Tailwind del estilo Premium: cd tools/estilo-premium && npm install && npm run build
tools/catalogo.py           v1.2.8: catálogo completo → img/catalogo/{caballero,dama}/ y bloque #catalogo de portafolio/caballero y dama
                            (python3 tools/catalogo.py <carpeta limonada_imagenes>; necesita ffmpeg)
tools/laminas.py            generaba los figurines SVG anteriores (ya no se usan)
tools/paginas.py            genera portafolio/ y privacidad/ con la cabecera y el pie de index.html
_headers                    cabeceras y CSP (Cloudflare Pages / Netlify; GitHub Pages lo ignora)
robots.txt · sitemap.xml · .well-known/tdmrep.json
```

**Flujo de edición:** cabecera, pie o `<head>` se cambian en `index.html` y luego `python3 tools/paginas.py`. Los textos
del portafolio viven en `LOOKS` dentro de `tools/paginas.py`.

## Decisión: las URL inexistentes llevan al inicio
**Fecha:** 2026-12-30 · **Estado:** vigente

**Contexto.** El sitio cambió de servidor (WordPress → sitio estático en GitHub Pages tras Cloudflare) sin migrar contenido
ni mapear las URL anteriores. Google conserva resultados posicionados que apuntan a páginas que ya no existen y quien hacía
clic veía un error 404.

**Decisión.** `404.html` envía de inmediato al inicio cualquier URL inexistente. Conserva los parámetros (`utm_…`, `gclid`)
y reemplaza la entrada del historial, de modo que «Atrás» regresa a Google.

**Estrategia.** Concentrar en la página de inicio el tráfico que aún llega por los enlaces antiguos, para no perder esas
visitas y para que el inicio sea la página principal a posicionar.

**Límites.**
- GitHub Pages no permite redirecciones 301: la respuesta sigue siendo HTTP 404 y el salto ocurre en el navegador. Resuelve
  la experiencia del visitante, pero **no garantiza transferir posicionamiento**; Google irá retirando las URL antiguas.
- Un 301 masivo al inicio tampoco lo garantiza: Google suele tratarlo como «soft 404» si el destino no equivale a la página
  original.
- El inicio llevó `noindex` (regla S1) hasta la v1.4.0; Google necesita volver a rastrearlo para mostrarlo.
- Un enlace interno roto también acaba en el inicio sin error visible: revisar enlaces antes de publicar.

**Excepciones con destino propio.** `/vestidos/` → `/portafolio/dama/` (página con redirección inmediata, que Google sí
interpreta como permanente). `/distribuidores-new/` conserva su URL anterior con una página nueva.

**Siguientes pasos.**
1. ~~Retirar `noindex` y declarar el sitemap (reglas S1 y S3).~~ Hecho en la v1.4.0; falta enviar el sitemap en Search Console.
2. En Search Console, exportar las URL antiguas con clics y enlaces externos.
3. Crear en Cloudflare (Redirect Rules) un 301 de cada una a su equivalente (p. ej. trajes de dama → `/portafolio/dama/`);
   el resto sigue con esta regla general.

## Pendiente con el cliente
- Fotografías propias en alta resolución (las de caballero del catálogo son 400×500 con marca de agua).
- Teléfono: se publica como `+55 9012 7903` (enlace `tel:+525590127903`); confirmar si es WhatsApp.
- Nombres y fichas de las láminas son propuesta editorial: validar telas reales.
- Formulario: hoy abre el correo del visitante. Etapa 2: endpoint (Worker o Apps Script) que reciba la solicitud.

## Versiones

### v1.4.0 — 2026-12-30 · Abierto a buscadores, distribuidores y vestidos
- Se retira `noindex` de inicio, portafolio y privacidad (regla S1) y `robots.txt` vuelve a declarar el sitemap (regla S3).
- `/vestidos/` redirige a `/portafolio/dama/`; página nueva `/distribuidores-new/` con mapa de México y CDMX en verde.
- Portafolio de dama: los títulos pasan a Conjunto, Saco y falda, Vestido y Saco.

### v1.3.1 — 2026-12-30 · 404 al inicio y nuevo favicon
- Las URL inexistentes redirigen al inicio (ver «Decisión: las URL inexistentes llevan al inicio»).
- Favicon: cuello de camisa verde en `img/favicon.svg` y `favicon.ico`; `?v=2` evita la copia en caché del anterior.

### v1.3.0 — 2026-12-10 · Paleta única «Acero» y sin video de YouTube
- Color: se queda solo la primera opción del selector, **Acero** (gris acero frío verdiazul), como paleta fija en `:root`
  de `css/colores.css`. Se retiran las otras ocho paletas, el selector de color del menú en todas las páginas, su lógica en
  `js/main.js` (se borra `limonada-color` de localStorage; `?color=` ya no hace nada) y sus estilos en `css/layout.css`.
  `theme-color` #101A19.
- Tecnología: se retira el iframe de YouTube y el enlace «Ver en YouTube»; quedan título y texto. CSP `frame-src 'none'`;
  CSS `.video` eliminado.

### v1.2.8 — 2026-12-10 · Catálogo completo
- Sección «Catálogo completo» (`#catalogo`) bajo las láminas, con botón en la cabecera de cada página:
  **dama** 38 modelos (31 conjuntos, 4 sacos casuales, 3 vestidos) en 101 fotos 600×900; **caballero** 11 modelos en 11
  fotos 400×500. Cada modelo desliza entre sus vistas (scroll-snap, sin JS) y lleva «Cotizar».
- Fuente: fotos del catálogo de limonada.com.mx (WordPress, `wp-content/uploads`) descargadas el 3 dic 2026.
- Las fotos de caballero incluyen fondos no blancos (regla de v1.2.2 solo para láminas): confirmar con la clienta.

### v1.2.3 — 2026-11-06 · Banner principal animado
- Arriba del inicio, bajo la cabecera: la animación del taller (`Diseno-sin-titulo-1.gif`) como video en bucle, sin sonido y a
  pantalla completa (`100svh` menos cabecera), con el botón «Descubre ↓» en la capa superior que baja al héroe (`#inicio`).
- 32 MB de GIF → ~1 MB de video (WebM + MP4) y cartel JPG; se recortan las franjas negras de 64 px. Con «reducir movimiento»
  el video se detiene y queda el cartel.
- El botón sigue el estilo activo: Retro (cuadro y mono), Moderno (círculo esmerilado), Premium (círculo fino y cursiva).

### v1.2.2 — 2026-11-06 · 3 estilos × 3 colores = 9 combinaciones, solo fotos de fondo blanco
- Dos selectores en el menú de todas las páginas: **Estilo** (botones y tipografía: Retro · Moderno · Premium; «Editorial»
  pasa a llamarse Retro) y **Color** (Limonada · Terracota · Blanco). Se combinan libremente y se recuerdan por separado;
  `?estilo=…&color=…` abre una combinación concreta.
- `css/colores.css`: las paletas solo reasignan los tokens base (--cream, --white, --gold, --olive, --navy, --sky, --lujo);
  Premium se recompiló sin colores propios para combinar con las tres. Contraste AA revisado en las tres paletas.
- Solo fotos de fondo blanco: se retiran 01, 04, 09 y 10. El portafolio queda en seis láminas (Caballero I–II, Dama III–VI);
  héroe = Tres Piezas; adelanto del inicio = Consejo, Directora, Funda, Junta; lookbook Premium = cuatro láminas dama.

### v1.2.1 — 2026-11-06 · Tercer estilo «Premium» (lujo)
- Selector de estilo de tres opciones en todas las páginas: Editorial · Moderno · Premium. `?estilo=premium` abre el sitio en
  ese estilo (para enviar a la clienta).
- Premium: paleta y tipografía de Limonada Premium (crema, arena, terracota, taupe, lana + tinta; Cormorant Garamond y Plus
  Jakarta Sans), arcos en lugar de marcos con sombra desplazada, sin grano de papel, botones redondos, pie oscuro, WhatsApp
  con la misma paleta. CSS compilado con Tailwind CSS 4.3.3 solo con `@apply` (sin preflight): Editorial y Moderno no cambian.
- Solo en Premium: héroe de estilo de vida (09-terraza) y lookbook «Dama Premium» (10-rosa + láminas V–VIII) en el inicio.
- Pendiente: confirmar con la clienta el uso de 09 y 10 (parecen generadas con IA); `tools/paginas.py` sigue desfasado
  (no regenerar páginas con él: perdería el selector de tres opciones).

### v1.2.0 — 2026-11-02 · WhatsApp con filtro y reglas S1–S3
- Botón de WhatsApp propio (sin scripts externos) al +52 1 56 1480 0424, con pop-up de dos pasos: interés (empresa, caballero,
  dama, arreglos, distribuidor, otro) y calificación (personas, ocasión, lugar, plazo, estado). «Prefiero ir directo a WhatsApp»
  siempre visible; el mensaje prellenado lleva la referencia `LIM-XXXX`. Registro a n8n por `sendBeacon` (form-urlencoded, sin
  preflight) cuando se configure el webhook. Estilos en `css/brand.css` (bloque autocontenido) y `css/moderno.css`.
- Fragmento para WordPress con `python3 tools/wpcode.py <URL_WEBHOOK>`; instalar el mismo día que se retira GetButton.io.
- S1: `noindex, follow` en todas las páginas · S2: sin canónicas hacia limonada.com.mx · S3: `robots.txt` sin `Sitemap`.
- Aviso de privacidad: respuestas del filtro (12 meses) y medición.
- Pendiente: URL del webhook de n8n (y `connect-src` en `_headers`), ID de GA4 «desarrollo».

### 3.0.0 — 2026-10-22 · Variante B, portafolio editorial
- Marca retro y corporativa (gaceta de sastrería); portafolio de 8 láminas caballero y dama; garantías, oficio y servicios.
- La tienda con configurador 2.0.0 (Variante C) se conserva en la rama `variante-c-tienda`.

### 2.0.0 — 2026-10-11 · Tienda de trajes a la medida (Variante C) — rama `variante-c-tienda`
### 1.0.0 — 2026-10-07 · Uniformes ejecutivos, cotización por WhatsApp
