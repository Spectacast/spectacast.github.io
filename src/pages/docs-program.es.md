# Guía de Program

<p class="lede">Spectacast Program es el orden del día de todas las salas: las listas de ponencias y cirugías en directo, colocadas en pantallas y horas, preparadas y puestas en el aire a través de Director.</p>

## Qué necesitas

- Un evento en [Pass](/es/ayuda/pass/), con sus días y sesiones. El horario del día en la línea de tiempo va de la primera sesión a la última.
- Para preparar y poner en el aire: [Director](/es/ayuda/director/) en la sala de control, accesible desde Pass por internet. Esa conexión la configuramos contigo.

## Abrirlo

Abre **Programa** desde el menú de apps arriba a la izquierda en Pass, o ve a [spectacast.com/program](/program). Inicia sesión con tu cuenta de Spectacast, o con una clave que solo abre Program: créala en Pass en **Asistentes**, **Claves API**, con el ámbito **App Programa**, para quien lleva el programa. Esa clave no abre nada más de Pass.

## Importar las listas

Pulsa **Importar Excel…** y elige una o más listas (`.xlsx` o CSV), una fila por elemento. La primera fila nombra las columnas: quién (`speaker` o `surgeon`), qué (`title` o `procedure`), `hospital`, `city`, `day` y, si los tienes, `screen`, una hora de inicio, los minutos y un `clip`.

Antes de guardar nada, Program muestra cada fila con lo que ha ordenado (fechas escritas como texto, nombres en mayúsculas, la misma ciudad escrita de dos maneras) y te deja corregirlo ahí. Importar otra vez una lista actualiza sus elementos sin deshacer tus correcciones.

## Planificar el día

- Arrastra un elemento de **Por programar** a una pantalla y una hora; arrastra su borde inferior para cambiar los minutos.
- Haz clic en un elemento para cambiar sus textos, su tipo (Zoom, VOD, tarjeta informativa…), la sala de Zoom de la que viene o su clip. Los cambios se guardan mientras escribes.
- **Horario** muestra una columna por pantalla, **Filas** una fila por pantalla, **Columnas** una lista por pantalla. **Ajustar** muestra el día entero.
- Un borde rojo discontinuo marca un elemento que se solapa con otro, queda fuera del horario del día o es un VOD sin clip.
- Ctrl+Z deshace el último cambio; las flechas mueven el elemento elegido 5 minutos.

## En el aire

En la ventana de un elemento, **Preparar** lo envía a la Preview de la pantalla en Director, con su rótulo y su escena. **Iniciar** pulsa Transition, o la sala la pulsa, y Program lee de Director la hora real de inicio. **Terminar** lo cierra. La cabecera de una pantalla muestra un punto rojo mientras hay algo en el aire.

Para la sala de control, **Pantalla completa** en el menú ⋯ muestra un recuadro por pantalla con lo que está en el aire, los minutos que quedan y lo siguiente. Ahí no se puede cambiar nada.

## Después del evento

**Historial** lista cada paso con quién lo hizo y cuándo. **Programa real (CSV)** da las horas previstas y las reales de cada elemento una al lado de otra.
