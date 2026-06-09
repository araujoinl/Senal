# Señal — Formato del email (v3, jun 2026)

Referencias de estilo del usuario: **"AI en español"** (aplicacionesai@substack.com) y **"Digital Brain"** (hello@digitalbrain.email).
Principio: directo, conversacional y **autosuficiente** — el lector entiende todo SIN abrir ningún enlace.

## Reglas de formato
- Email en **HTML** (enlaces cortos, lectura limpia). Máx. ~600 palabras.
- **Asunto:** emoji + titular potente del día (la noticia #1).
- **Primera línea "Lo más importante hoy":** 2-3 frases con lo imperdible, ya explicado.

### Sección 1 — 📰 Noticias
- Hasta **10 ítems**, **ordenados de mayor a menor relevancia** (#1 = lo más importante). Si no hay 10 que importen, incluye solo los que sí.
- Cada ítem:
  - Titular en negrita (puede llevar emoji).
  - 2-3 frases con **QUÉ pasó** y **POR QUÉ importa** (lo esencial dentro).
  - **Fecha de publicación del artículo** (ej. "9 jun"). Si no se puede confirmar, decir "fecha no confirmada".
  - Etiqueta de fiabilidad: 🟢 Tier A / 🟡 Tier B / 🟠 Tier C / 🔴 Tier D + 2-3 palabras de fuente.
  - Enlace corto **"Ver fuente →"** (texto enlazado; NUNCA la URL larga visible).

### Sección 2 — 🛠️ Herramientas nuevas
- **3-5 herramientas / repos / librerías** recientes que faciliten programar o crear con IA (lanzamientos, GitHub trending, Product Hunt, etc.).
- Cada una:
  - Nombre en negrita.
  - 1-2 frases: **qué hace** y **por qué es útil**.
  - **Fecha** (de lanzamiento o cuando se hizo notar).
  - Enlace corto **"Ver →"**.

### Cierre
- "Cambios en fuentes hoy: ..." solo si hubo cambios.

## Antirepetición (MUY IMPORTANTE)
- Antes de elegir, leer `archivo/historial_enviados.md`.
- **Excluir cualquier noticia o herramienta cuyo titular o URL ya aparezca ahí.** Nunca repetir algo ya enviado, aunque siga siendo relevante.
- Solo incluir novedades de las **últimas ~24-48 h** (noticias) o de la **última semana** (herramientas).
- Al terminar, **añadir** lo enviado hoy a `archivo/historial_enviados.md`.

## Envío
- Enviar con `python send_email.py "<asunto>" /tmp/senal_{fecha}.html` (usa la API de Resend, variable RESEND_API_KEY). Confirmar "Enviado a ...".
