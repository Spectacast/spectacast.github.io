# Política de privacidad

Última actualización: {{date}}

Esta política explica qué datos personales trata Spectacast, por qué y qué derechos tienes. Abarca el sitio web spectacast.com, la cuenta de cliente de Spectacast, Spectacast Pass, Spectacast Translator y la comprobación de la licencia en Spectacast Director, Meet y Mic. Lo que hace la aplicación para teléfono Spectacast Mic con tu voz está en el apartado 11.

## Quiénes somos

**Spectacast** es el responsable del tratamiento de los datos descritos aquí, salvo que una sección indique otra cosa. Contacto de privacidad: {{PRIVACY_EMAIL}}.

## En resumen

- La mayor parte de Spectacast funciona en los ordenadores de nuestros clientes. El vídeo, el audio y las reuniones de un evento se quedan allí y no los recibimos.
- Tres partes envían datos a internet: **Spectacast Pass**, que alojamos nosotros, **Spectacast Translator**, que envía voz a un motor de IA externo, y **Spectacast Meet**, que inicia sesión en tu cuenta de Zoom a través de nuestro servidor.
- Para los datos de las personas de un evento (asistentes, ponentes), **el organizador del evento es el responsable del tratamiento y nosotros actuamos como su encargado** (art. 28 RGPD).
- No vendemos datos personales, no mostramos publicidad ni usamos cookies de seguimiento.

## 1. Nuestros clientes: cuenta, facturación y soporte

| Datos | Finalidad | Base jurídica | Conservación |
|---|---|---|---|
| Nombre, correo electrónico, organización (si la tienes), país, tu plan | Gestionar tu cuenta y tu licencia | Contrato (art. 6.1.b) | Mientras seas cliente y 12 meses más |
| Registros de pedidos y pagos | Contabilidad e impuestos | Obligación legal (art. 6.1.c) | 10 años (Código de Comercio y Código Tributario alemanes) |
| Correos electrónicos y solicitudes de soporte | Responderte | Contrato, interés legítimo (art. 6.1.f) | 24 meses desde el último mensaje |

**Paddle.com** vende Spectacast como nuestro revendedor y Merchant of Record. Paddle recoge directamente tus datos de pago, tu dirección de facturación y tu número de identificación fiscal, y es responsable de ellos según su propio [aviso de privacidad](https://www.paddle.com/legal/privacy). De Paddle recibimos tu nombre, tu correo electrónico, tu país, lo que compraste y el estado del pago, nunca el número de tu tarjeta.

## 2. La comprobación de la licencia (Director, Meet, receptor de Mic, Translator)

Los programas instalados contactan con nuestro servidor de licencias al arrancar y periódicamente. Envían la clave del ordenador, el identificador que Windows o macOS da al ordenador (solo guardamos su hash), el nombre del ordenador y la versión del programa. Nuestro servidor ve la dirección IP del ordenador. Usamos estos datos para comprobar que el plan está activo y cuántas salas están en uso (contrato, art. 6.1.b) y conservamos el registro durante 12 meses. Una vez al día envían también los totales de uso, sin ningún contenido del evento: minutos en emisión, minutos de Translator por idioma y acreditaciones leídas. Cuando se abre un reembolso o una disputa de pago sobre tu pedido, podemos entregar a Paddle un resumen de este registro, como los ordenadores activados y las horas de uso, para mostrar si el plan se usó (interés legítimo, art. 6.1.f).

Cuando inicias sesión en Zoom desde Spectacast Meet, el inicio de sesión pasa por nuestro servidor. Este guarda tu nombre y tu correo electrónico de Zoom, tus números de usuario y de cuenta de Zoom y la autorización que Zoom da a Meet para organizar tus reuniones, para que el ordenador de la sala pueda organizar la reunión en tu cuenta (contrato, art. 6.1.b). Los eliminamos cuando desconectas Meet de Zoom.

## 3. Spectacast Pass: datos de asistentes

Alojamos Pass para el organizador del evento. **El organizador es el responsable del tratamiento** de los datos de los asistentes y decide qué se recoge y por qué; **nosotros los tratamos por cuenta del organizador**, siguiendo solo sus instrucciones, conforme a un contrato de encargo del tratamiento, que enviamos a petición ({{PRIVACY_EMAIL}}).

Datos que un organizador suele guardar en Pass:

- nombre, correo electrónico, organización, categoría (por ejemplo ponente, congresista, personal) y código de acreditación del asistente;
- las horas en que se leyó cada acreditación en cada puerta, y las sesiones y el tiempo en cada sala calculados a partir de ellas;
- los certificados de asistencia elaborados con esos registros;
- los nombres del personal del organizador que usa las páginas de administración y los lectores de las puertas.

Dónde se guardan: en servidores de **Hetzner Online GmbH** en la Unión Europea. Los teléfonos de las puertas conservan las lecturas sin conexión hasta que pueden enviarlas, y después solo lo que necesita la pantalla del lector.

Cuánto tiempo: lo decide el organizador. Por defecto, los datos de un evento se conservan 24 meses después del evento, lo que cubre los informes de formación médica continuada (FMC), y se eliminan cuando el organizador elimina el evento o 30 días después de que termine su plan.

Los asistentes que quieran ver, corregir o eliminar sus datos deben pedirlo al organizador del evento. Si nos escriben a nosotros, trasladamos la solicitud al organizador.

## 4. Spectacast Translator: voz enviada a motores de IA

Translator escucha un micrófono, una señal de sala o una reunión y devuelve una traducción en directo. Para ello, **la voz se envía en directo, por una conexión cifrada, al motor de IA elegido para ese idioma**:

- **Google** (Gemini API), Google Ireland Limited / Google LLC, o
- **OpenAI** (Realtime API), OpenAI Ireland Ltd / OpenAI, L.L.C.

El motor devuelve audio traducido y una transcripción escrita. Translator muestra la transcripción en la pantalla del operador y la guarda en el registro del programa en el ordenador de la sala; no nos envía audio ni transcripciones.

Mientras la comprobación de sentido invertido está activada, Translator envía además la transcripción escrita del último minuto a un modelo de texto, que marca los puntos donde la traducción dice algo distinto de lo que dijo el ponente: un modelo de Google o, si el cliente ha puesto una clave de Anthropic en el ordenador, de Anthropic (Anthropic, PBC). La comprobación se puede desactivar en cada pista.

Cuando usas nuestros minutos de traducción, el programa usa **nuestra** cuenta del motor: el motor trata la voz como nuestro subencargado, y **nosotros actuamos como encargado del organizador del evento**, que es el responsable de las voces de los ponentes. Cuando el cliente usa **sus propias** claves del motor, contrata directamente con el motor y nosotros no recibimos nada.

Qué hacen los motores con ella: según sus condiciones de API publicadas a 17 de noviembre de 2026, ni Google ni OpenAI usan estos datos de API para entrenar sus modelos generales. Ambos los conservan durante un tiempo limitado para detectar abusos y luego los eliminan: OpenAI hasta 30 días, Google hasta 55 días. Mantenemos desactivado el registro opcional de solicitudes en nuestro proyecto de Google. Sus servidores pueden estar fuera de la UE (incluidos los Estados Unidos); las transferencias se basan en el Marco de Privacidad de Datos UE-EE. UU. y en las Cláusulas Contractuales Tipo de la Comisión Europea.

La voz puede contener datos personales, incluidos datos de salud en charlas médicas (art. 9 RGPD). El organizador debe informar a los ponentes de que su voz es traducida por un motor de IA externo y no debe traducir voz que no tenga derecho a tratar. El organizador puede desactivar Translator para cualquier ponente.

## 5. El sitio web spectacast.com

Nuestro servidor registra la dirección IP, la página, la fecha y el navegador de cada visita en su registro de accesos, para mantener el sitio seguro y en funcionamiento (interés legítimo, art. 6.1.f), y elimina el registro a los 14 días. El sitio no instala cookies ni usa analítica o publicidad. Tu cuenta y las páginas de administración de Pass guardan en tu navegador una cookie de inicio de sesión, necesaria para que funcionen.

## 6. Quién más recibe datos

- **Paddle.com** (Merchant of Record): pedidos, pagos, facturas, impuestos.
- **Hetzner Online GmbH**, Alemania: alojamiento de Pass, del servidor de licencias y de este sitio web.
- **Google** y **OpenAI**: voz para traducir, como se describe arriba.
- **Brevo** (Sendinblue SAS), Francia: envía los correos de tu cuenta y las acreditaciones que Pass envía por correo electrónico a los asistentes.
- **Porkbun, LLC**, Estados Unidos: reenvía a nuestro buzón el correo enviado a nuestras direcciones de spectacast.com.
- Nuestro asesor contable y nuestros abogados, y las autoridades públicas cuando la ley lo exija.

Cada proveedor trabaja con un contrato que protege los datos. La lista actual de subencargados está disponible a petición.

## 7. Seguridad

Los datos viajan cifrados (HTTPS). Los datos de Pass están en servidores en la UE, con acceso limitado a las personas que gestionan el servicio, protegidos por claves y con copia de seguridad cada noche. Los micrófonos de teléfono están emparejados y cifrados de extremo a extremo con el ordenador con el que hablan.

## 8. Tus derechos

Según el RGPD puedes pedirnos acceder a tus datos, rectificarlos o suprimirlos, limitar su uso u oponerte a él, y recibirlos en un formato portable. Cuando nos basamos en el consentimiento, puedes retirarlo en cualquier momento. Escribe a {{PRIVACY_EMAIL}}: respondemos en el plazo de un mes. También puedes presentar una reclamación ante una autoridad de protección de datos, en particular la del lugar donde vives o trabajas.

Para los datos de Pass o de una sesión traducida, el responsable es el organizador del evento: escríbele primero a él.

## 9. Menores

Spectacast es una herramienta para organizar eventos. No está dirigida a menores, y solo una persona mayor de edad puede comprar un plan.

## 10. Cambios

Si esta política cambia, publicamos aquí la nueva versión con una nueva fecha y avisamos a los clientes por correo electrónico cuando el cambio es importante.

## 11. La aplicación para teléfono Spectacast Mic

Spectacast Mic convierte un teléfono en un micrófono para un ordenador de la misma red en el que funciona Spectacast Mic.

**En resumen: tu voz va directamente de tu teléfono al ordenador que eliges, por tu red local, y a ningún servidor.** No hay cuenta, ni publicidad, ni seguimiento. Nunca recibimos tu voz ni ningún dato sobre ti.

### Qué envía la aplicación al ordenador

Solo mientras estás en un canal, y solo al ordenador de ese canal:

- **Tu voz**, en directo, mientras tu micrófono está activado. La aplicación no la graba. El ordenador la reproduce en un micrófono que sus programas (Zoom, Teams, OBS y otros) pueden usar; lo que hagan con ella depende de sus propias condiciones y de quien gestiona el ordenador.
- **El nombre que eliges** en los ajustes (hasta que elijas uno, el modelo de tu teléfono). El ordenador lo muestra a quien lo gestiona y a los demás teléfonos del canal.
- **Un número aleatorio** creado al instalar la aplicación, para que el ordenador reconozca tu teléfono después del emparejamiento.
- **El estado de la conexión**, para que quien gestiona el ordenador vea por qué una voz se entrecorta: intensidad de la señal, banda, canal y velocidad de la wifi, cuántas veces el teléfono pasa a otro punto de acceso, pérdida de paquetes y retardo, y si la pantalla está apagada o el ahorro de batería activado.

El ordenador también ve la dirección de tu teléfono en la red, como cualquier dispositivo al que te conectas.

### Qué no recoge la aplicación

Tu ubicación, tus contactos, archivos o fotos, el nombre de tu red wifi, ni cómo usas la aplicación. La aplicación no contiene código de analítica, de informes de fallos ni de publicidad.

### Cifrado

La primera vez que te unes a un ordenador, emparejas el teléfono con un código que el ordenador muestra. Desde entonces, todo lo que pasa entre tu teléfono y ese ordenador va cifrado (intercambio de claves X25519, XChaCha20-Poly1305), con claves que solo tienen tu teléfono y el ordenador. Quien gestiona un ordenador puede desactivar el emparejamiento para un canal; tu voz hacia ese ordenador viaja entonces sin cifrar por la red local.

### Lectura del código de emparejamiento

En un iPhone o iPad, la aplicación lee el código QR con la cámara, después de pedirte permiso, y la imagen nunca sale del teléfono.

En Android, si escaneas el código QR en lugar de escribir el código, la lectura la hacen los servicios de Google Play, sin que la aplicación tenga acceso a tu cámara. Google puede recoger datos de diagnóstico sobre la lectura, como se describe en la [información sobre datos de ML Kit](https://developers.google.com/ml-kit/android-data-disclosure) y en la [política de privacidad](https://policies.google.com/privacy?hl=es) de Google. Si escribes el código, lo evitas.

### Qué se queda en tu teléfono

Tus ajustes, tu nombre, la última dirección que escribiste y las claves de emparejamiento.

En Android están protegidos con una clave del almacenamiento seguro de Android y no se guardan en la nube. Al desinstalar la aplicación se borran.

En un iPhone o iPad, las claves de emparejamiento están en el llavero solo de este dispositivo: no están en ninguna copia de seguridad ni en ningún otro dispositivo. Los ajustes, el nombre y la dirección forman parte de la copia de seguridad del teléfono, como los ajustes de cualquier aplicación. Al eliminar la aplicación se borran los ajustes; iOS puede conservar las claves, que no sirven sin el ordenador que tiene la otra mitad.

### En el ordenador

El ordenador lo gestiona quien creó el canal, por ejemplo tu organización o el evento, no nosotros. Guarda el nombre de tu teléfono, su número y la clave de emparejamiento, para que no tengas que emparejarlo de nuevo, y un registro de la calidad de la conexión que empieza de cero cada vez que se inicia Spectacast Mic. No guarda tu voz. Quien gestiona el ordenador puede quitar tu teléfono de los emparejados.

### Tus derechos

Como no tenemos datos tuyos procedentes de la aplicación, no hay nada que podamos entregarte ni borrar; tus datos en un ordenador están en manos de quien lo gestiona. Si tienes preguntas, escribe a {{PRIVACY_EMAIL}}.
