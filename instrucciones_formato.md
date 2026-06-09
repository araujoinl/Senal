# Señal — Formato del email (v4 final, jun 2026)

Referencias de estilo: **"AI en español"** (aplicacionesai@substack.com) y **"Digital Brain"** (hello@digitalbrain.email).
Principio: directo, conversacional y **autosuficiente** — el lector entiende todo SIN abrir ningún enlace.

## Reglas de formato
- Email en **HTML** (enlaces cortos, lectura limpia). Máx. ~600 palabras. **Una sola edición por día.**
- **Asunto:** emoji + titular potente del día (la noticia #1).
- **Primera línea "Lo más importante hoy":** 2-3 frases con lo imperdible, ya explicado.

### Sección 1 — 📰 Noticias
- **5 a 7 ítems**, ordenados de mayor a menor relevancia (#1 = lo más importante). Mínimo 5 en un día normal; si de verdad no hay, incluye solo los que sí.
- Cada ítem:
  - Titular en negrita (con emoji).
  - 2-3 frases: **QUÉ pasó** y **POR QUÉ importa** (lo esencial dentro).
  - **Fecha de publicación** (ej. "9 jun"). Si no se confirma: "fecha no confirmada".
  - Fiabilidad — SÉ ESTRICTO: 🟢 Tier A (oficial/primaria), 🟡 Tier B (periodismo sólido confirmado), 🟠 Tier C (opinión de figura conocida), 🔴 Tier D (rumor o **filtración interna no confirmada**). Una filtración NO es Tier B.
  - Enlace corto **"Ver fuente →"** (texto enlazado; NUNCA la URL larga).
  - **"Cómo aprovecharlo:"** (1 frase práctica) SOLO cuando el ítem sea accionable o toque los sectores foco. No forzarlo en todos.

### Foco extra (sectores de Carlos) — marcar con 🎯
Prioriza y marca con **🎯 Para ti** lo relevante a: (a) **software / desarrollo con IA** (Claude Code, agentes, repos, herramientas dev), (b) **atención al cliente / WhatsApp** (soporte, chatbots, ventas conversacionales), (c) **e-commerce / retail / perfumería** (tiendas online, catálogos, marketing, recomendación). Si un ítem aplica, súbelo en relevancia y ponle el 🎯.

### Sección 2 — 🛠️ Herramientas nuevas
- **2-3 herramientas / repos / librerías** recientes (última semana) para programar o crear con IA.
- Cada una: nombre en negrita + 1-2 frases (qué hace y por qué útil) + **fecha** + enlace **"Ver →"**. Si encaja con un sector foco, márcala 🎯.

### Cierre
- "Cambios en fuentes hoy: ..." solo si hubo.

## Antirepetición (MUY IMPORTANTE)
- Leer `archivo/historial_enviados.md` antes de elegir. **Excluir cualquier noticia/herramienta cuyo titular o URL ya esté ahí**, aunque siga siendo relevante.
- Noticias de las **últimas ~24-48 h**; herramientas de la **última semana**.
- Al terminar, **añadir** lo enviado hoy al historial.

## Envío
- `python send_email.py "<asunto>" /tmp/senal_{fecha}.html` (API Resend, RESEND_API_KEY). Confirmar "Enviado a ...".
