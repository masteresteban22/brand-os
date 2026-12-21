# Formato PDF — especificación (Fase 4 · PROPUESTO P17–P22)
Archivos: `pdf.css` (estilos), `generar_muestras.py` (plantilla y muestras), `render.js` (HTML → PDF), `check.js` (control de calidad), `muestras/` (4 identidades + Tech en modo claro).
Regenerar: `python3 generar_muestras.py && node render.js && node check.js` (requiere Node con Playwright/Chromium).

## P17 Formato y márgenes
- A4 vertical (Letter solo si se pide). Márgenes Fibonacci en mm: **21 laterales, 34 arriba y abajo**. Cabecera a 13 mm del borde superior; pie a 13 mm del inferior.
- Zona de contenido: 168 × 229 mm. Para impresión profesional se añade sangrado de 3 mm solo en las portadas.
- Estructura base: portada · páginas de contenido · cierre. Una página de contenido = etiqueta de sección + título H1 + bloques; los bloques se separan con 8 mm (6 mm en páginas de datos).
- Páginas de texto: columna lateral de 48 mm (contenido o notas) + columna principal de ~107 mm (≈ 68 caracteres de ancho).

## P18 Tipografía en pt
| Nivel | Tamaño | Uso |
|---|---|---|
| Portada | 30–64 pt (según identidad) | Título del documento |
| H1 | 34 pt | Título de página |
| H2 | 21 pt | Subsecciones |
| H3 / lead | 13 pt | Entradas y sub-subtítulos |
| Cuerpo | 10.5 pt, interlineado 1.6 | Texto corrido |
| Pie de gráfico / nota | 9 pt | Notas y fuentes |
| Etiqueta | 8 pt MAYÚS, tracking 0.24 em | Kickers; es el mínimo permitido |
Fuentes de `06-activos/fuentes/` (autoalojadas, incrustadas en el PDF): Cinzel, Oswald, Inter, JetBrains Mono. Nada de fuentes del sistema.

## P19 Portadas (siempre oscuras)
- **Clan:** marco doble de libro de cuentas, **escudo oficial** centrado, trazo rojo de 34 mm, título en Cinzel.
- **Tech:** rejilla de 21 mm muy tenue, barra azul, título Inter 700, bloque mono con REF / PARA / ESTADO.
- **Di.Os:** cuatro esquinas en L doradas, rombo de oro, espiral áurea al 20 %, título centrado en Cinzel.
- **Brasa:** título Oswald de 64 pt y tira de 30 casillas (las cumplidas en naranja).
- Pie de portada: versión y fecha a la izquierda, clasificación a la derecha. Sin cabecera ni número de página.

## P20 Cabecera y pie corridos
- Cabecera: anillo (color de señal) + wordmark (`HALO CLAN` en Clan; `ESTEBAN PINEDA` en el resto) a la izquierda; título del documento a la derecha.
- Pie: filete fino, nombre de la identidad + «Muestra de formato» (en documentos reales: tipo de documento) y numeración `02 / 04` en la fuente numérica de la identidad.

## P21 Modos
- **Oscuro (por defecto, para pantalla y envío por mensaje):** fondo de la identidad.
- **Claro (impresión):** fondo marfil `#F4EFE6` (Tech: blanco), texto `#060504`. Texto de señal oscurecido: rojo `#B80D07`, azul `#1F5BFF`, naranja `#B83A0A`; en Di.Os el texto va en tinta y el oro queda en filetes. Semánticos oscurecidos: correcto `#1E7A4B`, atención `#8A5A00`, crítico `#B80D07`. La portada se mantiene oscura.

## P22 Control de calidad del PDF
1. Todo el contenido por encima de 263 mm de la página (no invade el pie): lo comprueba `check.js`.
2. Contraste ≥ 4.5:1 en texto; sin texto por debajo de 8 pt.
3. Fuentes incrustadas (`pdffonts`), 4 páginas A4 exactas (`pdfinfo`), sin páginas en blanco.
4. Todo componente sale de `04-componentes/`; nada de elementos sueltos.
5. Revisión visual de cada página antes de entregar.

## Notas
- El escudo del Clan usado en las muestras (`halo-clan-escudo-provisional.png`) es una versión **provisional**: la imagen de referencia con el fondo oscuro de madera recortado por transparencia, sin recolorear ni deformar. Se sustituye cuando haya PNG transparente o vector (A2).
- Las cifras de tablas y gráficos de las muestras son de ejemplo.
