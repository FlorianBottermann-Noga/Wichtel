<p align="center"><img src="bilder/es/wichtel.png" width="960" alt="Dos ventanas de Wichtel: los programas ordenados por temas y, al lado, el resumen en una ventana estrecha en estilo oscuro"></p>

<p align="center"><a href="README.md">English</a> · <a href="README.de.md">Deutsch</a> · <b>Español</b> · <a href="README.fr.md">Français</a></p>

# Wichtel

**El duende bueno para tu equipo con Ubuntu.** Instala actualizaciones, protege, hace copias de seguridad y ayuda cuando necesitas algo. Lo instalas una vez y te olvidas de él. En los cuentos alemanes, un Wichtel es un duende pequeño que ayuda en casa.

- **Al día:** Ubuntu y tus programas en su última versión, sin un solo clic
- **Protegido:** cortafuegos, antivirus, ocho revisiones diarias y un vigilante que avisa si algo se instala a escondidas
- **Con copia:** tus carpetas en un disco externo o cifradas en Google Drive, con versiones anteriores
- **Servicial:** pulsa Super + W y escribe con palabras normales lo que quieres
- **Ordenado:** un taller que ordena y nombra tus archivos, a propuesta y con un botón

Sin cuenta, sin estadísticas, sin saber usar el terminal. Código abierto y gratis para todos. Habla español, inglés, alemán y francés.

## Instalar

Necesitas Ubuntu 24.04 o posterior. Abre un terminal (Ctrl + Alt + T), pega esta línea y pulsa Intro:

```bash
bash <(wget -qO- https://raw.githubusercontent.com/FlorianBottermann-Noga/Wichtel/main/installieren.sh)
```

El terminal pide tu contraseña una vez. Después se abre una ventana. Allí lees las [condiciones de uso](hilfe/bedingungen.es.md) y la [licencia](hilfe/lizenz.md), las aceptas y eliges qué debe hacer Wichtel. Sin tu aceptación no se sigue adelante. No se cambia nada hasta que haces clic en “Guardar y empezar”. En la misma ventana ves lo que está pasando. Deja el terminal abierto mientras tanto. La primera vez puede tardar más de una hora, porque Ubuntu también descarga e instala sus propias actualizaciones. Puedes seguir trabajando y dejar la ventana en segundo plano.

¿Quieres saber antes qué pasa? Lee [Lo que Wichtel cambia en Ubuntu](hilfe/es.md#lo-que-wichtel-cambia-en-ubuntu). Todo el código está aquí a la vista.

**Actualizar:** Wichtel avisa cuando hay una versión nueva. Basta un clic. También sirve la misma orden de arriba.

**Quitar:** Haz clic en “Quitar Wichtel”, abajo del todo en la ayuda. Después vuelven los ajustes de Ubuntu.

## Pregunta a Wichtel

![Pregunta a Wichtel: escribe, y él pregunta antes de cada cambio](bilder/es/frag-wichtel.gif)

| Tú escribes | Wichtel hace |
|---|---|
| “me molestan las unidades de la izquierda” | las oculta en el dock |
| “el ratón va demasiado rápido”, “pon el dock abajo”, “letra más grande” | lo ajusta |
| “ahorrar batería” | cambia a ahorrar energía |
| “modo oscuro”, “brillo al 40 %”, “fondo gris oscuro” | lo deja así |
| “por qué va lento el equipo” | muestra qué lo ocupa |
| “dónde está el contrato de alquiler” | encuentra el archivo |
| “recuérdame en 20 minutos mirar la pasta” | te avisa a tiempo |
| “haz una copia de seguridad”, “busca virus” | se pone a ello |
| “¿todo bien?” | muestra cómo está el equipo |

Conoce casi 200 ajustes y datos de Ubuntu. No hace falta saber cómo se llaman, basta con decir qué te molesta. Si algo no está claro, eliges entre varias propuestas. Si no lo sabe, te muestra la página adecuada de la guía de Ubuntu.

Antes de cambiar algo, pregunta, y después basta un clic en “Deshacer”. Por esta vía no puede borrar, instalar, pagar, enviar mensajes ni desactivar la protección.

Si prefieres curiosear, todo está en “Ajustes”, ordenado por temas y con un campo de búsqueda.

![Ajustes: a la izquierda los temas de Ubuntu, a la derecha los interruptores del dock](bilder/es/einstellungen.png)

## Asistencia de IA local, si quieres

Con una marca añades Gemma 4, un modelo de lenguaje que funciona por completo en tu equipo. Tienes una asistencia como las que ya conoces: a la izquierda tus chats, a la derecha la conversación. Escribe textos, explica, traduce y lee PDF, archivos de Word y fotos. Consulta los datos en Wikipedia si se lo permites y nombra la fuente. Calcular y contar los días lo hace Wichtel mismo. Tus chats se quedan en el equipo.

![La asistencia de IA local: a la izquierda los chats, a la derecha un dato con su fuente, una pregunta sobre días y una carta breve](bilder/es/assistenz.png)

Te dice con claridad lo que sabe hacer y lo que no: es pequeña, su conocimiento termina a principios de 2025 y nunca hace nada por su cuenta. Si le pides cambiar algo en el equipo, lo propone, y solo tu clic lo ejecuta.

### La IA está en una jaula

Una carta o una página web puede intentar engañar a una IA. Por eso, en Wichtel decide el programa y no la IA.

- **Jaula:** Ubuntu bloquea internet al modelo de lenguaje, y sin clave no responde a nadie. Los PDF, los Word y las fotos los abre un programa aislado que, de tus archivos, solo ve ese.
- **Barreras de protección:** Las instrucciones ocultas se quitan antes de que la IA las lea. Cada respuesta, cada enlace y cada término de búsqueda se revisa. Tu “Sí” vale una vez y durante diez minutos.
- **Para comprobarlo:** La ventana muestra si la jaula está en su sitio y qué se ha detenido. Con un clic, Wichtel ataca a su propia IA y te enseña el resultado.

Ningún filtro lo detecta todo. Lo que funciona y lo que no está en la [ayuda](hilfe/es.md#así-está-protegida-la-ia).

### Taller

El taller pone orden en tus archivos: clasificar documentos, poner nombres, ordenar la bandeja, guardar fotos por año, buscar duplicados. `scan_0042.pdf` se convierte en la propuesta `2026-03-14 Aguas de Villaejemplo Factura 84,81 EUR.pdf` en la carpeta adecuada. No se mueve nada hasta que lo aceptas, no se borra nunca nada y cada paso se puede deshacer.

![Propuestas del taller, con marcas para confirmar](bilder/es/werkstatt.png)

Con una segunda marca llega OpenCode, un asistente de programación de código abierto con su propia ventana. Solo usa este modelo, así que tu código se queda en el equipo. Para tareas pequeñas basta.
## Qué más trae

- **Programas con una marca**, para instalar y borrar sin restos, ordenados por temas y con un enlace a la página oficial:
  - IA: Claude, ChatGPT, Google Gemini, Meta Muse, [Alias](https://github.com/FlorianBottermann-Noga/Alias), IA local, OpenCode
  - Oficina y escritura: LibreOffice, OpenOffice, [Publisher](https://github.com/FlorianBottermann-Noga/Publisher)
  - Internet y mensajes: Firefox, Google Chrome, Thunderbird, Signal, WhatsApp Web
  - Intercambio de archivos: Google Drive, Nextcloud, LocalSend
  - Imagen, sonido y vídeo: GIMP, Inkscape, VLC
  - Programación: GitHub, Visual Studio Code
  - Seguridad: KeePassXC, antivirus
- **Tres modos de energía:** máximo rendimiento, equilibrado, ahorrar energía
- **Archivos de Word** que se abren como PDF con doble clic
- **Cuidado de la batería:** solo carga hasta el 80 % si el portátil lo permite
- **Ligero:** Wichtel solo trabaja cuando hay algo que hacer. Sin un antivirus que funcione todo el tiempo y frene el equipo

Todo está explicado en la [ayuda](hilfe/es.md), de forma breve y con palabras sencillas.

## ¿Puedo confiar en él?

- **Abierto:** Puedes leer cada línea. Son scripts en Bash y Python, nada viene precompilado ni escondido. Los comentarios del código están en alemán.
- **Solo fuentes comprobadas:** Los programas vienen de Ubuntu o directamente del fabricante, con clave o firma comprobada. Solo Alias viene de GitHub con una suma comprobada, y por eso nunca se actualiza solo.
- **Pocos permisos:** Todo lo importante necesita tu contraseña. La ventana solo puede iniciar una única orden de administración, y esa solo conoce palabras fijas.
- **Sin datos:** Wichtel no tiene servidor propio. A qué se conecta está en [Tus datos](hilfe/es.md#tus-datos).
- **Reversible:** Al quitarlo, deshace sus cambios.

¿Has encontrado un fallo de seguridad? Avísanos así: [SECURITY.md](SECURITY.md)

## Conviene saber

- **Probado** con Ubuntu 24.04 y 26.04 con el escritorio GNOME normal. La IA local y OpenCode solo se han probado con 24.04, ChatGPT, Alias y Signal solo sin iniciar sesión, los programas nuevos de la versión 1.7 solo con 24.04. Kubuntu y otras variantes están previstas, pero aún sin comprobar.
- **Idiomas:** Las órdenes y los archivos de ajustes conservan sus nombres en alemán. Los textos en español, inglés y francés aún no los ha revisado ningún hablante nativo. Las correcciones son muy bienvenidas, mira [CONTRIBUTING.md](CONTRIBUTING.md).
- **Tu propia copia:** Ningún programa sustituye una copia de tus archivos más importantes en un segundo lugar.

## Participar

Los [errores y las ideas](https://github.com/FlorianBottermann-Noga/Wichtel/issues) son bienvenidos, el código también. ¿Prefieres escribir en privado? El sobre de arriba a la izquierda en Wichtel abre el formulario de contacto. Cómo se hace está en [CONTRIBUTING.md](CONTRIBUTING.md). Lo que ha cambiado está en [CHANGELOG.md](CHANGELOG.md).

## Licencia

Wichtel es **código abierto** y está bajo la [GNU General Public License, versión 3](LICENSE). Cualquiera puede usarlo, cambiarlo y compartirlo gratis, en privado y en el trabajo. Quien lo comparte lo hace de nuevo bajo la GPL 3 y con el código fuente. Esto también vale para todas las versiones anteriores de este repositorio. Está explicado de forma sencilla en [hilfe/lizenz.md](hilfe/lizenz.md). Los programas ajenos y las marcas están en [hilfe/dritte.es.md](hilfe/dritte.es.md).

Wichtel es un proyecto independiente y no pertenece a Canonical, Anthropic, OpenAI, Google ni Meta. Se ha hecho con ayuda de Claude (Anthropic).

## Proyecto privado

Wichtel es un proyecto puramente privado de Florian Bottermann-Noga. Se ha creado fuera de su horario de trabajo y solo con recursos privados, y no tiene nada que ver con su actividad profesional en la administración pública.

## Exención de responsabilidad

Florian Bottermann-Noga ha desarrollado, probado y optimizado Wichtel según su leal saber y entender, también con ayuda de inteligencia artificial. Aun así, el código puede contener errores. **Usas Wichtel por tu cuenta y riesgo.** Haz copias de tus datos con regularidad y comprueba tú mismo los resultados importantes.

Wichtel se ofrece gratis y sin garantía. La responsabilidad por daños derivados de su uso queda excluida hasta donde lo permite la ley, por ejemplo por daños causados por errores en el código, pérdida de datos, fallos o resultados incorrectos.

No queda excluida la responsabilidad por dolo y negligencia grave, por daños a la vida, la integridad física o la salud, por defectos ocultados de mala fe, ni la que establecen la ley alemana de responsabilidad por productos y otras normas imperativas. Si las versiones difieren, vale la alemana.

## Contacto

Florian Bottermann-Noga<br>
Im Hufschmied 8<br>
45894 Gelsenkirchen<br>
Renania del Norte-Westfalia, Alemania

Correo: [mail@bottermann-noga.com](mailto:mail@bottermann-noga.com)<br>
Web: [bottermann-noga.com](https://bottermann-noga.com)
