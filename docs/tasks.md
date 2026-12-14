# Tareas

## Iteración 1: agente de voz con herramientas

- [x] T01 Estructura del repo, constitución, especificación, plan y lenguaje ubicuo
- [x] T02 Dominio: modelos, bienestar (GDS-15 y soledad), juegos de memoria, política de alertas (HU-03, HU-04, HU-06)
- [x] T03 Repositorio SQLite con pruebas
- [x] T04 Instrucciones del sistema construidas con perfil, recuerdos, recordatorios, mensajes y preguntas del día (HU-01, HU-02, HU-05)
- [x] T05 Herramientas del agente con pruebas (HU-02 a HU-06)
- [x] T06 Bot de voz con Gemini Live o Nova Sonic, canales WebRTC y Twilio, registro de llamadas (HU-01)
- [x] T07 Prueba real en navegador con Nova Sonic (voz lupe); Gemini Live verificado con llave gratuita
- [ ] T08 Comparar Gemini Live y Nova Sonic con la misma conversación (naturalidad, comprensión, latencia)
- [ ] T09 Llamada telefónica real con Twilio (bloqueada: la cuenta de prueba no permite `<Stream>`)
- [x] T09b Llamada por app: Asterisk + Linphone (funciona con la app abierta; iOS no suena en segundo plano sin notificaciones push)
- [x] T09c Llamada por WhatsApp con puente baileys-caller: suena con el celular bloqueado y la asistente conversa (probado el 2026-11-02)

## Iteración 2: familia y voz familiar

- [x] T10 Panel familiar web: llamadas, señal de bienestar, recordatorios, recuerdos compartidos, alertas (HU-07)
- [x] T11 Alta de recordatorios y mensajes desde el panel (HU-05)
- [ ] T12 Mensaje con audio de voz familiar consentida y reproducción dentro de la llamada (HU-05.3)
- [ ] T13 Ajuste de ritmo, silencios y vocabulario con pruebas con la persona real

## Revisión pendiente

- [x] Se revisó la rama `mejoras-prioritarias` (T18 versión 1, T21, T22, T23) en llamadas reales el 2026-11-03 y se unió a `main`. Se corrigió "recuérdame en 5 minutos" (se guardaba en hora UTC). La versión estable anterior queda en la etiqueta `v0.1-estable`.
- [x] Se revisó la rama `ideas` (T19, T17, T16 y T16b) en llamadas reales el 2026-11-04 y se unió a `main`.
- [ ] Investigar llamadas que se cuelgan solas a los 5 segundos de contestar (evento 44 sin audio de la persona): ¿red o motor de voz?

## Iteración 3: notificaciones y despliegue

- [x] T14 Grupo de WhatsApp de la familia: resumen al terminar cada llamada, alertas de atención y crisis al momento, notas de voz y textos ("Abue, ...") que se entregan en la llamada, respuesta de la persona al grupo (probado el 2026-11-02: notas de voz, respuestas y resumen llegan al grupo)
- [x] T17 Respuesta de la persona como nota de voz con su propia voz (grabar lo que dicta en la llamada y mandarlo al grupo como audio, en lugar de texto) (pendiente) (probado en llamada real el 2026-11-04)
- [~] T18 Puente con la familia (versión 1 probada en llamada real el 2026-11-03; falta versión 2): tras platicar de alguien (por ejemplo, su hija Elena), la asistente ofrece comunicarle con esa persona. Versión 1: avisa al grupo que la abue quiere platicar y le pide a esa persona que le marque. Versión 2: revisa la disponibilidad (agenda) y conecta la llamada. En la siguiente llamada pregunta cómo le fue. Responde al hallazgo de que la asistente debe ser puente y no sustituto (pendiente)
- [x] T19 La familia programa llamadas desde el grupo: "Abue, salgo a las 5, a esa hora te marco" queda como pendiente; Rous se lo dice a la persona y a esa hora le recuerda a quien prometió llamar, o le propone conectarlos (se relaciona con T18) (pendiente) (probado en llamada real el 2026-11-04)
- [ ] T20 Canal sin internet: llamada al teléfono fijo o celular básico por la red telefónica (proveedor de voz con número local) y número local al que la persona puede marcar; ya existe el código con Twilio, falta cuenta de pago (pendiente) (est: 6h, sin contar el alta de la cuenta)
  - Bloqueo: la cuenta de Twilio sigue en modo de prueba (revisado el 2026-12-10), que no permite `<Stream>`. Hace falta decidir proveedor y cuenta de pago.
  - Criterio de aceptación:
    - Rous llama a un teléfono fijo de México y conversa con la misma memoria, herramientas y consentimiento que por WhatsApp.
    - En el servidor, el webhook y el audio de Twilio entran por HTTPS con Caddy, sin túneles como ngrok.
    - Cada persona tiene un canal preferido (`whatsapp` o `telefono`); las llamadas programadas y los recordatorios usan ese canal.
    - Al colgar, el resumen llega al grupo de la familia igual que con WhatsApp.
    - Pruebas automáticas del canal elegido por persona y de la ruta del webhook; una llamada real a un fijo anotada aquí.
- [x] T21 Llamadas programadas a la hora que pone la familia en el panel, con un reintento y aviso al grupo si no contesta (probado en llamada real el 2026-11-03)
- [x] T22 Recordatorios a su hora con una llamada corta (probado en llamada real el 2026-11-03)
- [x] T23 Consentimiento de palabra en la primera llamada; sin permiso no se guardan recuerdos ni respuestas de bienestar (probado en llamada real el 2026-11-03)
- [x] T16 Imágenes de buenos días: Rous ofrece mandar al grupo una imagen de saludo original de parte de la persona (probado en llamada real el 2026-11-04)
- [x] T16b (probado en llamada real el 2026-11-04; falta decidir con Majo si se queda) Imágenes parecidas tipo Google Lens: si la abue le manda una imagen a Rous por WhatsApp, Rous entiende qué muestra (Gemini), aprende el tema que le gusta y le regresa a su chat 3 imágenes parecidas buscadas en internet (ddgs con Bing) para que ella las reenvíe. En la llamada, buscar_imagenes_para_compartir hace lo mismo con el tema que diga o con sus favoritos; si no hay internet, manda la imagen dibujada de T16
- [~] T24 Versión portable en Docker (rama docker): imágenes del agente y del puente, docker-compose con bot, puente, programador y panel, volúmenes para datos y sesión de WhatsApp, atajos rous.ps1 para Windows y guía DOCKER.md. Probado en Linux con Docker; falta probar en Windows con Docker Desktop y con WhatsApp vinculado
- [~] T15 Despliegue en la nube con infraestructura como código (rama panel-control): Terraform en infra/ con una EC2 t3.small, Docker, solo SSH desde la IP de quien administra, panel por túnel SSH, rol de IAM para Nova sin llaves, IP fija y Caddy con HTTPS en https://app.sabia.majodelarous.dev (registro A en Cloudflare sin proxy); desplegar.sh sube el .env. Validado con terraform validate y con Caddy en Docker local; falta el primer apply en la cuenta
- [~] T25 Panel de control (rama panel-control): llamar a la persona o a otro número, colgar, registrar personas y elegir el perfil activo, cambiar teléfono y consentimiento, motor de voz por llamada, recordatorio de prueba en N minutos, mensaje de prueba al grupo, QR para vincular y botón para vincular otro celular, estado en vivo y guía de la demo en /guia. Configuración viva: grupo, prefijo y nombre de la asistente se guardan en la base y el puente los lee del bot al reconectar; el número para imágenes parecidas es el del perfil activo. Inicio de sesión con contraseña (PANEL_CLAVE_HASH) obligatorio en el servidor. Probado con pruebas automáticas y con el puente real en Docker (el QR llega al panel); falta probarlo con WhatsApp vinculado
- [ ] T26 Comandos por WhatsApp (pendiente, después de la demo): mensajes que empiezan con "/" desde números autorizados (WHATSAPP_ADMINS) al chat de la asistente, por ejemplo /llamar, /recordatorio 18:00 pastilla, /horario 10:30, /estado y /motor gemini; cualquier otro número se ignora. Usa las mismas funciones del panel de control (est: 8h)
  - Objetivo: que quien administra opere a Rous solo desde WhatsApp, sin abrir el panel.
  - Criterio de aceptación:
    - El puente reconoce mensajes que empiezan con "/" en el chat privado de la asistente, solo si el remitente está en `WHATSAPP_ADMINS` (números con código de país, separados por coma). Los de otros números se ignoran sin respuesta y quedan en el registro.
    - Comandos: `/ayuda`, `/estado` (WhatsApp vinculado, grupo encontrado, motor, persona activa y siguiente llamada), `/llamar [número]`, `/colgar`, `/motor gemini|nova|openai`, `/recordatorio HH:MM texto`, `/recordatorio N min texto`, `/horario HH:MM` y `/persona` (ver o cambiar la persona activa). Cada uno contesta en el mismo chat con lo que hizo o con el error.
    - Panel y comandos usan las mismas funciones: las acciones de `panel/control.py` pasan a un módulo compartido, sin lógica duplicada.
    - Pruebas: lectura de cada comando, rechazo de números no autorizados y una prueba por comando.
    - Probado con WhatsApp real: `/llamar` desde un número autorizado inicia la llamada y el mismo mensaje desde otro número no hace nada.
    - El panel queda como respaldo. Vincular el WhatsApp de la asistente sigue necesitando una pantalla para el QR (panel o `make vincular`).

- [x] T29 Identidad de Sabia en el panel: colores, tipografías (Fraunces y Manrope, servidas por el propio panel, licencia OFL) y la ramita en el encabezado, el favicon y la pantalla de acceso, sin cambiar rutas ni lógica. Legible en celular (360 px) y escritorio, contraste AA (est: 3h, real: 0.2h)

## Iteración 4: estabilidad de la llamada

- [ ] T27 Sesión nueva de Gemini tras una caída: cuando Gemini Live cierra la sesión con error (`1011`) y la reanudación falla (`1008`), el bot abre una sesión nueva dentro de la misma llamada, sin colgar (est: 6h)
  - Criterio de aceptación:
    - La sesión nueva lleva las instrucciones del sistema y un resumen de lo platicado hasta ese momento, para que Rous retome el tema.
    - Rous dice una frase corta de reconexión (por ejemplo, "Perdón, se me fue la señal un momento. ¿En qué estábamos?").
    - Máximo dos reaperturas por llamada. Si vuelve a fallar, Rous se despide, cuelga y la llamada queda registrada con la falla.
    - Prueba automática con un servicio de voz simulado que cierra la sesión: se crea un servicio nuevo con el contexto y la llamada sigue.
    - Probado en una llamada real forzando el cierre de la sesión.
- [ ] T28 Probar `gemini-4-live` contra `gemini-3.8-live`: el modelo nuevo aparece en la lista de modelos de la API de Gemini (consultada el 2026-12-10) y se elige con `GOOGLE_MODEL`, sin cambiar código (est: 2h)
  - Criterio de aceptación:
    - Revisar que la versión de Pipecat instalada acepta el modelo nuevo.
    - Tres llamadas de prueba con el mismo guion con cada modelo (juego de memoria, recordatorio, nota de voz, mensaje al grupo).
    - Se anotan aquí caídas de sesión, tiempo de respuesta y si las herramientas funcionan, y se elige el modelo predeterminado.
