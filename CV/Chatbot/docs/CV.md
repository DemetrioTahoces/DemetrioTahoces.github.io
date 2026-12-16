---
type: cv
title: "CV completo"
route: "/"
tags: ["cv", "perfil profesional"]
summary: "Currículum completo: resumen, experiencia, formación, competencias técnicas, idiomas y contacto"
order: 1
---

# Demetrio Antonio Tahoces Sánchez
**Software Engineer** · tonitahoces@gmail.com · LinkedIn: https://www.linkedin.com/in/demetrio-tahoces/

## Contacto y disponibilidad {#contacto}
- Abierto a proyectos freelance (trabajo autónomo) de backend, IoT e IA aplicada.
- Por ahora no busca cambiar de empleo: no está abierto a ofertas de empleo por cuenta ajena.
- Ubicación: Asturias (España). Modalidad: remoto o híbrido.
- Contacto: tonitahoces@gmail.com o LinkedIn (https://www.linkedin.com/in/demetrio-tahoces/).
- CV descargable: completo (https://demetriotahoces.github.io/assets/CV-Demetrio-Tahoces.pdf) y de una página (https://demetriotahoces.github.io/assets/CV-Demetrio-Tahoces-Profesional.pdf).

## Resumen {#resumen}
Soy Ingeniero de Telecomunicación y Software Engineer. Llevo más de 7 años diseñando y desarrollando software en entornos backend e IoT, trabajando con sistemas distribuidos y flujos de datos en tiempo real. Me gusta escribir código limpio, fácil de mantener y con una arquitectura bien definida. Ahora estoy aplicando esta experiencia al desarrollo con modelos de lenguaje y agentes: en Fermax lidero el diseño de los workflows de agentes con los que el equipo desarrolla software, y por mi cuenta construyo agentes con RAG y LangGraph, como el asistente de este CV (Python, FastAPI y LangChain/LangGraph, desplegado en Vercel). Me interesa especialmente llevar este tipo de agentes a casos de uso reales en producción.

## Experiencia Profesional {#experiencia}

### Software Engineer — Fermax (01/2025 — Presente) {#exp-fermax}
Ecosistema IoT y apps móviles. Subrogación técnica desde Opendit.
- Uso de Domain Events en DDD para desacoplar microservicios.
- Participación en la migración técnica de Opendit a Fermax.
- Integración de herramientas de IA en los flujos de desarrollo.
- Liderazgo del desarrollo agéntico con Claude Code (equipo de 10 personas, modelo cercano a una software factory con agentes locales, +80% de PRs exitosas a la primera): workflows con 6–7 agentes (diseño de tareas, implementación, revisión de funcionalidad/seguridad/mantenibilidad, pruebas en entorno de desarrollo y documentación) en bucle implementación ↔ verificación, distribuidos mediante plugins privados de Claude Code y apoyados en skills propias sobre arquitectura hexagonal, mensajería, REST, logging, testing y documentación.
- Despliegue/mantenimiento microservicios en Kubernetes, RabbitMQ, Redis.
- Stack: Spring Boot, NestJS, Hexagonal, DDD, Testing.
- Infra: Kubernetes, GitHub Actions, OpenAPI, MongoDB, PostgreSQL, Redis, RabbitMQ.

### Backend Engineer — Opendit (09/2022 — 12/2024) {#exp-opendit}
Backend IoT para telefonillos/videoporteros. Startup, equipo multidisciplinar.
- Uso de DAPR para la abstracción de infraestructura (mensajería, secrets).
- Uso del patrón BFF para estructurar la comunicación microservicios-apps móviles.
- Ingesta de datos de telemetría IoT basada en CQRS.
- Cloud Azure: Azure Container Apps, Service Bus, CI/CD Azure DevOps.
- Mentoría técnica a perfiles junior.
- Stack: Spring Boot, NestJS, Event-Driven, Hexagonal, CQRS, DDD.
- Infra: OAuth2, GraphQL/OpenAPI, Azure Service Bus, RabbitMQ, PostgreSQL, MongoDB, Redis, DAPR, Azure DevOps.

### Ingeniero de Datos — Nunegal Consulting → Inditex (11/2021 — 09/2022, La Coruña) {#exp-inditex}
Software alta disponibilidad para QA de datos en tiempo real.
- Pipelines Kafka + Spring Boot, monitoreo Grafana, almacenamiento Snowflake.
- Stack: Java 11, Spring Boot. Infra: Kafka, Grafana, OpenShift, Snowflake.

### Desarrollador de Software — Vector ITC → Securitas Direct (03/2021 — 11/2021) {#exp-securitas-direct}
Procesado señales dispositivos seguridad físicos.
- Operadores automáticos para interpretar señalización dispositivos.
- Stack: Java, Spring Boot. Infra: Jenkins, Kubernetes, Kafka, Docker.

### Especialista en Robótica e IA — Alisys S.L.U (01/2020 — 03/2021) {#exp-alisys}
- API REST Java para plataforma robótica. Integración IA (Reconocimiento Facial, STT, NLU).
- Apps Android para robots (VoIP, WebRTC).

### Ingeniero de Software — Alisys S.L.U (09/2019 — 01/2020) {#exp-alisys}
- App Android mensajería con adjuntos, Push y Firebase.

### Desarrollador Android — Imagine800 S.L (02/2019 — 09/2019) {#exp-imagine800}
- Apps Android VoIP y transcripción de voz. Asterisk en Docker.

## Proyecto propio: asistente IA del CV {#proyecto}
- Agente en producción que responde sobre la experiencia de Demetrio solo con lo publicado en su web y en su blog, y enlaza la sección que respalda cada dato.
- Stack: Python, FastAPI y LangChain/LangGraph con modelos Claude, desplegado en Vercel como API sin estado con límites de uso.
- Servidor MCP público de solo lectura para conectar el CV a cualquier agente (Claude, ChatGPT o un IDE).
- Código abierto: https://github.com/DemetrioTahoces/DemetrioTahoces.github.io/tree/main/CV/Chatbot

## Proyecto propio: Talepip {#proyecto-talepip}
- App de cuentos ilustrados con IA para familias con niños pequeños, construida por Demetrio en solitario: idea, producto, backend, app e infraestructura.
- En producción: publicada en Google Play (diciembre de 2026) y en web, https://talepip.com
- Pipeline de generación asíncrono: el guion completo sale en una petición a Claude, cada página se ilustra en paralelo con su propia petición y un fallo se contiene por página (reintentos, una reparación acotada del prompt y estado final listo o listo con incidencias), con reintento gratuito para el usuario.
- Consistencia visual del personaje entre páginas con tres anclas en cada petición: retrato de referencia como imagen de entrada, prompt base del estilo y descripción canónica literal.
- Stack: backend TypeScript con NestJS (arquitectura hexagonal por módulos) en Vercel; Supabase (Postgres, Auth, Storage, tiempo real); Inngest para orquestar los trabajos; app Flutter para iOS, Android y web con contrato OpenAPI generado; Claude para texto y moderación, OpenAI para imagen y voz.
- Servidor MCP propio para que un asistente de IA externo cree cuentos con la cuenta de la familia, con el coste validado en servidor antes de gastar saldo.
- Artículo técnico sobre el pipeline: /blog/posts/pipeline-cuentos-ilustrados-ia.html

## Formación Académica {#formacion}

### Máster en IA Aplicada y Optimización de Procesos — Utamed (04/2026-10/2026, finalizado) {#master-ia-aplicada}
- IA Agéntica, Arquitecturas RAG, despliegue soluciones IA empresariales.

### Máster en Ingeniería de Telecomunicación — Universidad de Oviedo (2017-2019) {#master-telecomunicacion}
- TFM: Desarrollo Apps Android con Tecnologías VoIP y Transcripción de Voz.

### Grado en Ing. Tecnologías y Servicios de Telecomunicación — Universidad de Oviedo (2012-2017) {#grado-telecomunicacion}
- Mención: Sistemas de Telecomunicación.
- TFG: Redes neuronales para procesado de arrays de antenas.

## Formación Complementaria {#formacion-complementaria}
- Apache Kafka (S. Mareek), Masterclass Snowflake (N. Schuler).
- Big Data e IA con Deep Learning (Colegio Oficial Ingenieros de Minas, 2019).
- Flutter y Dart (F. Herrera).

## Competencias Técnicas {#competencias}
- Backend: Java (Spring Boot), TypeScript/Node.js (NestJS), Python, Hexagonal, DDD, CQRS, BFF.
- Data/Event-Driven: Kafka, RabbitMQ, PostgreSQL, MongoDB, Redis, Snowflake.
- Cloud/Infra: Kubernetes, Docker, DAPR, Azure Service Bus, Azure DevOps, GitHub.
- IA profesional (Fermax): desarrollo agéntico con Claude Code (workflows multiagente, skills propias).
- IA (desarrollo personal): RAG, LangChain/LangGraph, Agentes Autónomos, Prompting.
- Comunicaciones: OpenAPI, GraphQL, gRPC, OAuth2, WebRTC, VoIP (Asterisk), Dart (Flutter).

## Idiomas {#idiomas}
- Inglés: B2 (Cambridge First Certificate)
- Español: Nativo
