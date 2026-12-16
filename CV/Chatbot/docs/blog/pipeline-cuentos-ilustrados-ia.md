---
type: blog_post
title: "Un cuento ilustrado son quince peticiones, no una"
route: "/blog/posts/pipeline-cuentos-ilustrados-ia.html"
date: "2026-12-16"
tags: ["IA", "Arquitectura", "Backend", "Talepip", "Generación de imágenes", "Orquestación", "Reintentos", "Consistencia visual"]
summary: "Cómo genera Talepip, la app propia de Demetrio, un cuento ilustrado con IA: guion en una petición, una ilustración por página en paralelo, fallos contenidos por página y tres anclas de consistencia visual"
---

# Un cuento ilustrado son quince peticiones, no una

## Idea central {#un-plan-de-trabajos}

Talepip (talepip.com) es una app de cuentos ilustrados con IA para familias con niños, hecha por Demetrio en solitario (idea, backend, app e infraestructura) y disponible en Google Play y en web desde diciembre de 2026. Un cuento de 8 a 12 páginas no es una petición larga a un modelo, sino un plan de trabajos: guion, biblia visual y una petición por lámina (portada y contraportada incluidas), del orden de quince.

## El guion va primero, y de una vez {#guion-primero}

El guion completo (título, sinopsis, texto y escena de cada página, 8-12 páginas según el tramo de edad) sale en una sola petición estructurada a Claude Sonnet 5.5: da arco narrativo frente a escenas inconexas y la familia tiene algo que leer en segundos, con un estado explícito de "esperando dibujos" mientras llegan las ilustraciones. Una segunda petición, más pequeña, a Claude Haiku 5.5 escribe la biblia visual: fichas del reparto secundario y motivos recurrentes. Las fichas se validan una a una; si una falla, se corrige solo esa y, si sigue mal, ese personaje usa un respaldo. Si la biblia falla entera, el cuento se ilustra igual.

## Una petición por página {#una-peticion-por-pagina}

Cada ilustración es una petición independiente a gpt-image (OpenAI), en paralelo con límite de concurrencia, orquestada con Inngest (reintento por paso) desde un backend NestJS en Vercel. Las imágenes van a Supabase Storage y aparecen en la app en tiempo real con Supabase Realtime. Ventajas: si una falla se reintenta solo esa, las páginas aparecen una a una y regenerar una página es la misma operación. Cada trabajo de generación es una fila con estado, intentos y error, auditable. El plan es fijo y determinista: no hay bucle agéntico en el camino normal.

## Fallar por página, no por cuento {#fallar-por-pagina}

La recuperación de cada página depende de la causa del fallo. Fallar significa que la llamada a OpenAI devuelve un error; no hay ningún juicio de calidad sobre la imagen. Un fallo técnico (servicio caído o 5xx, 429 por cuota, sin conexión) es pasajero: se repite la misma petición hasta 6 veces con espera creciente. Un rechazo de contenido (la moderación de OpenAI bloquea la petición, a veces por una escena inocente) no se arregla repitiendo: va directo a la única reescritura, en la que Sonnet recibe el prompt y el motivo, cambia solo la escena sin tocar las anclas y se prueba una vez más. Si cualquiera de las dos vías sigue fallando, la página queda fallida: su hueco muestra un marcador con botón de reintentar y el resto del cuento se lee igual. Estados finales del cuento: listo, listo_con_incidencias (resultado válido) o error. Reintentar una página fallida es gratis porque el cuento ya se pagó y el fallo es del sistema. Si la moderación rechaza el tema o el guion, se aborta antes de ilustrar y se devuelve todo. Limitación actual reconocida en el artículo: la generación directa de Talepip todavía no separa las dos causas; un rechazo pasa también por los seis reintentos antes de la reescritura y un fallo técnico agotado acaba reescribiendo un prompt que no tenía nada mal. Separarlas es el siguiente cambio. Lección: la unidad de reintento depende de la causa. Los reintentos son idempotentes: las anclas salen de una copia congelada del personaje dentro del cuento, no del personaje vivo.

## Tres anclas en cada petición {#tres-anclas}

Consistencia visual con tres anclas en cada petición: el retrato de referencia del personaje como imagen de entrada, el prompt base del estilo idéntico en cada página y la descripción canónica del personaje repetida literalmente. Caso real: una criatura que salía en 9 de 14 láminas se dibujó como cuatro animales distintos porque el guion la nombraba con una anáfora ("la criatura"), y una ardilla con nombre propio salió como gato, como dos perros distintos y solo una vez como ardilla. Regla: cada miembro del reparto viaja con su nombre y qué es ("Pelusa, una ardilla roja"). La biblia da consistencia más débil (vocabulario común), no identidad.

## Conclusión {#conclusion}

En cualquier generación multimedia larga, conviene decidir la unidad de fallo y la unidad de reintento antes que el prompt, y dar la consistencia en cada petición con las mismas anclas en lugar de esperarla del modelo.

## Fuentes {#fuentes}

- Inngest, "Primitives and steps": cada paso se reintenta por separado y los pasos completados no se repiten.
- OpenAI, "Image generation": generación de imágenes a partir de imágenes de referencia.
