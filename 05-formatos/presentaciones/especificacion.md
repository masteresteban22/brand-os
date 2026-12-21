# Formato Presentación — especificación (PROPUESTO P23–P28)
Estado: **propuesto**, pendiente de aprobación. Requiere `03-tokens/tokens.css`, `04-componentes/components.css` y `06-activos/fuentes/`.
Archivos: `slides.css`, `generar_muestras.py` (genera los 4 mazos), `render.js` (HTML → PDF), `check.js` (control de calidad), `muestras/`.

## P23 · Lienzo y rejilla
- 16:9, 1920 × 1080 px (PDF de 1440 × 810 pt). Márgenes de 89 px. Rejilla de 12 columnas con canalón de 34 px.
- Pie a 34 px del borde inferior. Portadas sin pie.
- Los componentes aprobados (botón, tabla, gráfico) se reutilizan ampliados ×2 con `zoom:2`; no se rediseñan.

## P24 · Tipografía (Fibonacci, px)
| Rol | Tamaño |
|---|---|
| Etiqueta, nota, pie (mínimo absoluto) | 21 |
| Cuerpo | 34 |
| Entradilla / subtítulo | 55 |
| Título de diapositiva | 89 |
| Título de sección y portada | 144 |
| Cifra grande | 377 |
Familias y mayúsculas según cada identidad (D6 y P2). Ningún texto por debajo de 21 px efectivos.

## P25 · Nueve tipos de diapositiva
1. Portada · 2. Sección · 3. Contenido (título, entradilla, hasta 5 ítems) · 4. Dos columnas · 5. Cifra grande · 6. Tabla · 7. Gráfico · 8. Cita · 9. Cierre con llamada a la acción.
- Cada identidad conserva su portada de PDF (P19): Clan con marco doble y escudo; Tech con rejilla y barra azul; Di.Os con esquinas en L, rombo y espiral; Brasa con la tira de 30 casillas.

## P26 · Reglas de contenido
- Una idea por diapositiva. Máximo 45 palabras (portadas exentas) y 5 ítems por lista.
- Títulos de 8 palabras o menos. Un solo color de señal por gráfico; toda cifra de ejemplo se rotula "ejemplo".
- Campos pendientes entre corchetes: `[Nombre y apellido]`, `[Cargo]`, `[Correo · WhatsApp]`.

## P27 · Movimiento
- En PDF no hay movimiento. Si más adelante se entrega una versión editable o web: solo fundido de 233 ms entre diapositivas, con `prefers-reduced-motion` respetado.

## P28 · Pie, numeración y escudo
- Pie: anillo de la identidad + nombre a la izquierda; numeración `03 / 09` a la derecha.
- El Clan usa el escudo en portada y cierre (provisional hasta tener el PNG limpio o vector, A2); el resto de sus diapositivas solo lleva el anillo rojo.

## Control de calidad (`check.js`)
Para cada diapositiva verifica: contenido dentro del área segura de 89 px, texto efectivo ≥ 21 px, ≤ 45 palabras y ≤ 5 ítems de lista. Resultado actual: las 36 diapositivas de muestra (4 mazos × 9) cumplen.
Pendiente de probar: proyección real en sala, versión editable (PPTX o Google Slides) y envío por WhatsApp.
