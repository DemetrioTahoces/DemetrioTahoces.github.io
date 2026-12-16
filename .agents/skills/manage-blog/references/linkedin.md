# Borradores de LinkedIn

- Crear siempre borradores en `blog/linkedin-drafts/<slug>.txt`, no `.md`, para cada artículo publicado.
- El archivo debe contener el texto final del post de LinkedIn, en texto plano y listo para copiar y pegar sin edición manual.
- No usar Markdown: evitar `[texto](url)`, `**negrita**`, encabezados Markdown, tablas, listas Markdown o `![imagen](url)`.
- Usar URL visible del artículo cuando exista publicación pública, por ejemplo `https://demetriotahoces.github.io/blog/posts/<slug>.html`.
- Estructura recomendada del borrador: gancho inicial, idea aprendida, 2-4 puntos breves en texto plano, cierre con pregunta o reflexión y hashtags moderados.
- Emojis: entre 3 y 5 (lo normal, 4), repartidos, para dar un tono más personal y cercano. Dónde encajan y cuáles usar: `references/emojis.md`.
- Si hay imagen sugerida para LinkedIn, no mezclar notas editoriales dentro del `.txt`; el archivo debe seguir siendo copiable completo.
- La imagen sugerida para LinkedIn es `blog/assets/<slug>.png` (la misma que `og:image`); no duplicarla en `blog/linkedin-drafts/`.
- No generar automatizaciones ni publicar en LinkedIn.

## Envío por Gmail

Cada artículo nuevo termina enviando su draft a Gmail. Es parte del flujo, no hay que pedirlo.

- Cuándo: tras el push a `main`, para que el enlace público de la imagen ya resuelva (GitHub Pages tarda ~10 minutos; si aún no responde, el adjunto es la vía principal).
- Destinatario: `tonitahoces@gmail.com`.
- Herramienta según entorno:
  - **Claude Code (MCP)**: `mcp__Gmail__send_message` (cargarla con `ToolSearch` si está diferida), con `subject`, `body` y `htmlBody` tal cual los imprime `python3 .agents/skills/manage-blog/scripts/linkedin_email.py <slug>`, adjuntando `blog/assets/<slug>.png` en `attachments` (referencia `sha256:<hash>:<ruta absoluta>` o base64, `mimeType: image/png`, `filename: <slug>.png`, no inline).
  - **Antigravity (plugin `gmail` CLI)**: usar la skill `gmail`. Guardar el `body` de `linkedin_email.py <slug>` en un fichero temporal y ejecutar `gmail mutate send-with-attachment --to "tonitahoces@gmail.com" --subject "Draft LinkedIn: <título del post>" --body-file <tmp_body> --file blog/assets/<slug>.png`. Si `AGY_UNATTENDED` está activo (envío bloqueado por el CLI), crear un borrador con `gmail mutate create-draft` con los mismos argumentos e indicarlo en el resumen final. Confirmar destinatario, asunto y cuerpo si el usuario no aprobó explícitamente el envío en la sesión. Si el CLI no admite cuerpo HTML, el correo sale con autoenlace: avisarlo en el resumen final (copiar el texto del cuerpo, no la dirección del enlace).
- Asunto: `Draft LinkedIn: <título del post>`.
- Cuerpo: el contenido íntegro de `blog/linkedin-drafts/<slug>.txt`, tal cual, listo para copiar, y al final, tras una línea en blanco, `Imagen: https://demetriotahoces.github.io/blog/assets/<slug>.png`. Lo compone `linkedin_email.py`; no se redacta a mano.
- Sin autoenlace: Gmail convierte las URL en enlaces que, al pulsarlos, pasan por `google.com/url?q=...`, y si se copia de ahí a LinkedIn llega la URL de Google (vista previa rota). Por eso `htmlBody` trocea cada URL y cada dominio suelto en varios nodos de texto (`.` y `://` en su propio `<span>`): Gmail no los reconoce como enlace y, al seleccionar y copiar el texto, la URL sale entera y limpia. `body` queda como alternativa en texto plano. Nunca enviar solo `body` por MCP.
- Si no se puede adjuntar la imagen (herramienta sin adjuntos, error o más de 25 MB), enviar solo con el enlace público de arriba e indicarlo en el informe final.
- Si Gmail no está disponible, no bloquear la publicación: dejarlo dicho en el resumen final para que el usuario lo reenvíe.
- Solo para artículos nuevos; las ediciones de posts publicados no reenvían el draft salvo petición.
- No se publica nada en LinkedIn (regla anterior).
