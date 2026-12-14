# Guía de Translator

<p class="lede">Translator escucha a quien habla y dice lo que dice en otro idioma, en directo, por cualquier salida de audio. Un Translator, llamado pista, por idioma.</p>

## Qué necesitas

- Un PC con Windows o un Mac en la sala o en la sala de control, instalado con Spectacast Setup o Spectacast para Mac y activado en tu cuenta.
- Un plan con Translator: sus minutos llegan con la licencia del PC, sin configurar nada. O tu propia clave de Google Gemini o de OpenAI.
- Una entrada con la voz de quien habla: un micrófono, el mezclador, un teléfono a través de [Mic](/es/ayuda/mic/) o una señal por NDI.

## La página de control

Cada pista tiene su propia página de control, en **http://127.0.0.1:4720** para la primera pista de ese PC. Elige:

1. el **Micrófono**, la entrada: una tarjeta de sonido, o una fuente NDI como un participante de [Meet](/es/ayuda/meet/);
2. la **Salida**: una tarjeta de sonido, un cable virtual hacia OBS o el mezclador, o el canal de interpretación de Meet;
3. **Hablar en**: el idioma en que hablar;

y pulsa **Iniciar**. La página muestra cada frase dos veces, tal como se oyó y tal como se dijo, mientras se habla.

{{shot:translator|La página de control de Translator: lo que se oyó en italiano y lo que se dijo en inglés, línea a línea}}

## Motores

El motor decide cómo suena Translator y lo rápido que responde. Google Gemini es el predeterminado; OpenAI es el otro. Los motores de **intérprete** actúan como una intérprete de congreso: dales el **Tema** de la sesión en la página de control; además usan un glosario de nombres y términos técnicos guardado en el PC, uno por línea. El glosario lo preparamos contigo.

## Sentido invertido

Mientras una pista funciona, un segundo modelo lee lo que se oyó junto a lo que se dijo y marca en rojo los puntos donde la traducción dice algo distinto: un «no» perdido, un número, izquierda por derecha, un nombre. No cambia nada de lo que dice la pista; es para quien la vigila. La casilla **Avisar cuando el sentido se invierte** lo desactiva.

## En la reunión

Para dar un idioma a quienes escuchan en la reunión en línea, pon la salida de la pista en el canal de interpretación de Meet. Meet se une como intérprete de ese idioma, y quienes escuchan eligen el idioma en Zoom. Consulta [Meet](/es/ayuda/meet/).

## Tras un reinicio

Una pista recuerda lo que estaba haciendo. Tras un reinicio del PC vuelve con la misma entrada, salida e idioma, y arranca de nuevo si estaba en marcha; lo reintenta durante diez minutos mientras falte una tarjeta de sonido o la red.

## Minutos

Cada minuto que habla una pista cuenta, por idioma, y se factura: ningún plan incluye minutos de traducción; tu cuenta muestra cuántos has usado. Con tu propia clave del motor no te facturamos nada. Consulta [Cuenta y facturación](/es/ayuda/cuenta-y-facturacion/).
