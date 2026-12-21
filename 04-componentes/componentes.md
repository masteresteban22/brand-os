# Especificación de componentes (Fase 3 — APROBADO P11–P16)
Clases con prefijo `bo-`. Todo sale de `03-tokens/`. Sin valores sueltos: si falta un token, se propone, no se improvisa.

## P11 Fundamentos
- **Espaciado:** 8 · 13 · 21 · 34 · 55 · 89 px. **Márgenes de página:** 21 móvil · 34 tableta · 55 escritorio · 89 ancho.
- **Bordes:** 1 px (fino), 2 px (énfasis: foco, pestaña activa). Línea de acento = color de señal al 60 %.
- **Sombras:** una sola de tarjeta (`0 21px 34px -21px`) + brillo de señal solo en hover (`--glow`).
- **Movimiento:** 89 ms (foco, color) · 144 ms (botones, filas, pestañas) · 233 ms (tarjetas) · 377 ms (progreso). Curva `cubic-bezier(.2,.7,.2,1)`. Con `prefers-reduced-motion` no hay animaciones ni transiciones.
- **Semánticos:** correcto `#4CAF7D`, atención `#E8B04A`, crítico `#FF6B5E`. Siempre con texto o punto, nunca solo color.

## P12 Botones (`bo-btn`)
- Variantes: `--primary` (relleno de señal), `--secondary` (contorno), `--ghost` (texto con subrayado al hover).
- Estados: normal, hover (sube 2 px + brillo), foco (anillo 2 px, offset 3), activo, desactivado (40 %).
- Reglas: un solo primario por vista · altura ≥ 44 px · texto del primario: blanco sobre rojo/azul, `#060504` sobre naranja y oro.

## P13 Tarjetas y KPI (`bo-card`, `bo-kpi__value`)
- Anatomía: kicker (11 px, mayúsculas) · título · texto (≤ 68 caracteres de ancho) · pie con acción o insignia.
- Decoración por identidad: **Clan** marco doble + trazo rojo superior + número romano · **Tech** filete azul superior, cifras en mono · **Di.Os** esquinas en L doradas · **Brasa** barra de brasa inferior (`--p` = avance).
- KPI: valor 34 px; cifras tabulares; el cambio va en insignia con texto.

## P14 Tablas (`bo-table`)
- Encabezado 11 px en mayúsculas; filas con línea fina, sin cebra; hover tiñe la fila al 8 % de la señal.
- Columnas numéricas (`.num`) alineadas a la derecha, tabulares. El estado va en insignia.
- Contenedor `bo-tablewrap` con scroll horizontal en móvil.

## P15 Gráficos (`bo-chart`, SVG)
- Una señal por gráfico: serie principal en color de señal, referencia gris punteada; barras previas al 38 %, la actual al 100 % (en Di.Os con degradado de oro).
- Cuadrícula tenue, línea base, punto final destacado y rotulado. Texto 11.5 px mínimo. `aria-label` obligatorio.

## P16 Formularios y controles
- Campo: etiqueta visible (11 px, mayúsculas) arriba; altura 44 px; foco con anillo de señal; error con borde crítico + mensaje que dice qué pasó y cómo arreglarlo.
- Pestañas: línea de 2 px en la activa. Insignias: punto + texto. Progreso: 8 px, entra en 377 ms. Divisor: sello de cada identidad al centro (anillo Clan, cuadro Tech, rombo Di.Os, punto Brasa).
- En Di.Os la insignia de señal es marfil con punto de oro para no confundirse con «Atención».

## Riesgos conocidos (aceptados al aprobar)
1. En **Clan** y **Brasa** el color crítico `#FF6B5E` y la señal (rojo/naranja) son parecidos: la diferencia la hace el texto y el punto, no el tono.
2. El naranja de Brasa y el ámbar de «Atención» también se acercan; mismo criterio.
3. Los datos de tablas y gráficos del muestrario son de ejemplo.
