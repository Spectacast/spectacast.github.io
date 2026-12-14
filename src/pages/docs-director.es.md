# Guía de Director

<p class="lede">De un PC de control nuevo a tu primera sala al aire en una media hora.</p>

Necesitas un PC con Windows 10 u 11 o un Mac para la sala de control y, para cada sala, un PC con Windows o un Mac con OBS Studio y Spectacast Meet. Todos los ordenadores deben estar en la misma red.

## 1. Instalar en el PC de control

1. Descarga Spectacast Setup desde **Descargas** en [tu cuenta](/account/) y ejecútalo. Windows pide permisos de administrador.
2. Elige **Sala de control**. Para probarlo todo en un solo PC, elige en su lugar **Todo en este PC**.
3. Setup instala Director, abre sus puertos en el cortafuegos y lo inicia.
4. En la última página, pulsa **Activar en el navegador**. Tu cuenta se abre con el PC ya nombrado: inicia sesión, o crea una cuenta gratuita, y confirma.
5. Unos segundos después el PC tiene su licencia y, si aún no tienes plan, su prueba. Un PC sin navegador muestra en su lugar un código como `K7QM-3XRB`: escríbelo en **Plan y PC** antes de una hora.

Director se inicia ahora cada vez que inicias sesión en este PC. Sus archivos están en `C:\ProgramData\Spectacast\director`: el show en `shows\default.json`, los ajustes en `.env` y el registro en `logs\engine.log`. En un Mac, abre en su lugar Spectacast para Mac y actívalo desde el icono de Spectacast en la barra de menús; los archivos están entonces en `~/Library/Application Support/Spectacast/director`.

## 2. Abrir el panel

Abre **http://127.0.0.1:4700** en un navegador de ese PC. El menú de idioma arriba a la derecha cambia entre English, Deutsch, Español e Italiano.

Para abrir el panel desde una tableta u otro PC, añade estas dos líneas a `C:\ProgramData\Spectacast\director\.env`, y luego cierra la sesión y vuelve a entrar:

```
HOST=0.0.0.0
PIN=<un PIN tuyo>
```

Sin PIN, Director no escucha en la red. Quien abre el panel escribe el PIN una vez. Para alguien que debe llevar el show sin cambiarlo, añade `OPERATOR_PIN=<otro PIN>`: abre solo los paneles.

## 3. Empezar con el show de ejemplo

1. En el menú del show, arriba, haz clic en **Ejemplo…**.
2. Elige el ejemplo con dos salas.
3. Confirma con **Usarlo**. Esto sustituye el show vacío.

El ejemplo tiene dos salas, Sala A y Sala B, cada una con Meet y OBS. También tiene una tira de canal por sala, el Wall con ambas pantallas y la regla que pone una sala al aire. Sus direcciones (192.168.1.11 y .12) son de ejemplo; las cambias en el paso siguiente.

## 4. Tu primera sala

En el PC de sala:

1. En OBS, abre **Herramientas > Configuración del servidor WebSocket**, activa el servidor, deja el puerto 4455 y pon una contraseña. Si Spectacast Setup instaló OBS, el servidor ya está activado con una contraseña propia: cópiala de la misma ventana.
2. Inicia Spectacast Meet e inicia sesión con Zoom.

En el panel, en la página **Dispositivos**:

1. Haz clic en **buscar** en **Buscar en la red**. Director muestra los OBS y Meet que encuentra en la red.
2. Abre la tarjeta OBS de Sala A y pon su dirección en `ws://<PC de sala>:4455`. Luego abre la tarjeta de la reunión de Sala A y pon como host la dirección del PC de sala. Cada tarjeta se pone verde cuando el dispositivo responde.
3. Pon la contraseña de OBS en `.env` como `OBS_PASSWORD=<contraseña>`, y luego cierra la sesión y vuelve a entrar.
4. Si tienes una sola sala, quita los dos dispositivos de Sala B, o déjalos: aparecen desconectados y no hacen nada.

## 5. Al aire

Antes de empezar, mira la insignia **¿Listo para el show?** en la cabecera. Dice **Listo**, o cuántas cosas hay que arreglar: un clic lista cada dispositivo que no responde, un OBS sin escenas, un Meet fuera de su reunión, y qué hacer con cada uno.

Abre **Paneles**. La tira de canal de Sala A muestra su imagen, su reunión y si está al aire.

1. Inicia la reunión desde la tira.
2. Pulsa **Streaming** en la tira: OBS empieza a emitir a la dirección configurada en OBS.
3. Pulsa **Streaming** otra vez para parar. **Iniciar todos los streams** pone todas las salas al aire a la vez.

En la prueba, dos salas pueden estar al aire 20 minutos seguidos, y las imágenes llevan una marca de prueba. A los 20 minutos las salas salen del aire; reinicia Director (cierra la sesión y vuelve a entrar) para probar otra vez.

{{shot:director-channels|Spectacast Director con cuatro salas una al lado de otra: quién está en cada reunión, la sala de espera, Preview y Program}}

## Lo siguiente

- **Más salas:** añade el OBS y el Meet de cada sala en **Dispositivos** y copia una tira de canal en **Paneles**.
- **Reglas:** en **Reglas**, cada regla dice qué la activa y qué hace, y muestra cuándo se ejecutó por última vez. Parte de las reglas del ejemplo y cámbialas.
- **Mic y Translator:** aparecen en **Dispositivos** como cualquier otro dispositivo. Consulta las guías de [Mic](/es/ayuda/mic/) y [Translator](/es/ayuda/translator/).
- **Cada página a fondo:** [Dispositivos y drivers](/es/ayuda/director-devices/), [Tu propio driver](/es/ayuda/director-drivers/), [Paneles](/es/ayuda/director-panels/), [Reglas y scripts](/es/ayuda/director-rules/) y [API, webhooks y Stream Deck](/es/ayuda/director-api/).

## Cuando algo no funciona

- **Una tarjeta sigue roja:** la dirección está mal, o el cortafuegos del PC de sala bloquea el puerto. Haz clic en la tarjeta para ver el último error.
- **«sin licencia para salir al aire»:** activa el PC (paso 1.5). La cabecera dice por qué no hay licencia.
- **Nada en http://127.0.0.1:4700:** mira `C:\ProgramData\Spectacast\director\logs\engine.log`.
- **Deshacer el ejemplo:** **Nuevo…** en el menú del show empieza uno vacío; **Exportar** guarda antes el que tienes.
