# CLAUDE.md — Master Brand & Design Operating System (Esteban Pineda)

Instrucciones permanentes. Léelas completas antes de diseñar CUALQUIER entregable (PDF, web, landing, presentación, dashboard, material comercial, redes).

## 1. Protocolo obligatorio
1. Lee `00-gobierno/decisiones.md`: solo lo marcado **APROBADO** es identidad oficial. Lo **PROPUESTO** no se usa como oficial hasta que Esteban lo apruebe.
2. Identifica el **código de estilo** pedido (sección 2). Si no lo dijo, pregúntalo: no lo adivines.
3. Lee la guía de esa identidad en `02-marca/<identidad>/guidelines.md`, los tokens en `03-tokens/` y el adaptador del formato en `05-formatos/`.
4. Reutiliza componentes de `04-componentes/`. No inventes una identidad nueva por entregable.
5. Antes de entregar, pasa `07-calidad/checklist.md` y di qué verificaste.
6. Si falta información esencial, pídela antes de avanzar. No modifiques diseños ni identidad aprobada sin autorización.

## 2. Códigos de estilo (el usuario dice p. ej. "hazlo en CLAN + DIOS")
| Código | Identidad | Señal | Titulares | Negro base |
|---|---|---|---|---|
| `CLAN` | Halo Clan (hermandad de poder, mafia italiana: calle y clase) | Rojo `#E3120B` | Cinzel | cálido `#060504` |
| `TECH` | Tecnológica (brokers, negociación, datos) | Azul `#1F5BFF` | Inter | frío `#05070C` |
| `DIOS` | Di.Os (Sistema Operativo nivel Dios) | Oro `#D4AF60` (degradado) | Cinzel | cálido `#060504` |
| `BRASA` | Reto 30 días / Fuego en los Ojos | Naranja `#FF5A1F` | Oswald | cálido `#060504` |
| `MASTER` | Marca paraguas "Esteban Pineda" (web personal) | Usa las señales con su significado | Cinzel | cálido |

**Combinar estilos:** una identidad **dominante** (≈70 % del diseño: fondo, titulares, composición) y como máximo **una de acento** (≈20 %: detalles, íconos, cifras destacadas). Nunca tres a la vez en la misma pantalla/página, salvo `MASTER`.

## 3. Reglas de oro
- **Oro solo en `DIOS`** (única excepción: el bronce del escudo oficial del Halo Clan, que se usa intacto), siempre como degradado metálico (`#F8E7B4 → #D4AF60 → #9A7433`), nunca amarillo plano. En `CLAN`/`TECH` el oro se omite o es un hilo mínimo.
- **Logo del Halo Clan:** escudo dorado oficial (`06-activos/logos/halo-clan/`): nunca recolorear, deformar ni redibujar. Escudo = emblema formal (portadas, certificados, PDFs, cierres); anillo rojo = sello de interfaz y comunidad (Slack, avatares, botones, separadores). Lema: PRINCIPIOS · EQUIPO · LEGADO. Aprobado (P8–P10). Pendiente: versión vectorial o PNG transparente del escudo.
- **Colores de señal** (rojo, azul, naranja) son para relleno/acento. Texto pequeño sobre negro usa los tintes: rojo `#FF6B5E`, azul `#7F9CFF`.
- **Texto sobre naranja `#FF5A1F`: oscuro (`#060504`)**. Blanco sobre ese naranja no cumple contraste.
- **Espaciado Fibonacci**: 8, 13, 21, 34, 55, 89 px. Rejilla/proporciones 1 : 1.618 en `DIOS`.
- **Tipografía**: titulares Cinzel (`CLAN`, `DIOS`, `MASTER`), Oswald (`BRASA`), Inter (`TECH`); texto siempre Inter; cifras en `TECH` con mono (JetBrains Mono). Prohibidas: Cormorant Garamond y fuentes del sistema.
- **Sin emoji** en títulos ni en piezas oficiales. Íconos de línea fina SVG.
- **Texto mínimo 12 px** (11 px solo en etiquetas en mayúsculas). Contraste mínimo 4.5:1 (3:1 desde 24 px).
- **Sin dependencias externas** para activos (nada de hotlinks a Wikimedia, etc.); todo en `06-activos/`.
- Sin lorem ipsum, cifras inventadas ni elementos genéricos sin justificación.
- Respuestas al usuario: **puntos específicos y estructurados**.

## 4. Estado por fase
- Aprobado hasta ahora: D0–D7 y P1–P22 (Fases 2 y 3 oficiales y formato PDF; componentes en `04-componentes/`, PDF en `05-formatos/pdf/`). En propuesta: presentaciones P23–P28 (`05-formatos/presentaciones/`, no son oficiales hasta aprobarse). Pendientes: logos en vector (A2) y Fase 4: web, landing, dashboards, comercial y redes.
- Fase 1 Auditoría: completa. Fase 2 Brand guidelines: **aprobada**. Fase 3: **aprobada**. Fase 4: PDF aprobado; resto de formatos pendiente. Fase 6: checklist activo.
- Cada decisión aprobada se registra en `00-gobierno/decisiones.md` y en `changelog.md`.
