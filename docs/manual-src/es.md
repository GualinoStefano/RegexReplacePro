# RegexReplace Pro: manual de usuario

{{LANGUAGES}}

Este manual explica paso a paso cómo usar el programa. Los botones y menús se llaman como el programa los
muestra en este idioma. Para la lista de funciones, las descargas y la compilación desde el código fuente,
consulta el [README](../README.md).

## Índice

1. [Instalación e inicio](#s1)
2. [La ventana principal](#s2)
3. [La primera búsqueda](#s3)
4. [Opciones de búsqueda](#s4)
5. [Elegir los archivos](#s5)
6. [Leer los resultados](#s6)
7. [Reemplazar](#s7)
8. [Deshacer y copias de seguridad](#s8)
9. [Expresiones regulares](#s9)
10. [Reemplazo múltiple](#s10)
11. [Editar archivos](#s11)
12. [Búsquedas guardadas e historial](#s12)
13. [Exportar los resultados](#s13)
14. [Configuración](#s14)
15. [Línea de comandos](#s15)
16. [Atajos de teclado](#s16)
17. [Preguntas y problemas](#s17)

---

<a name="s1"></a>

## 1. Instalación e inicio

Descarga el archivo para tu sistema desde la página
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalador** (`…-setup.exe`): ejecútalo, elige el idioma y si instalar solo para ti (sin contraseña
  de administrador) o para todos los usuarios. Puedes añadir un icono en el escritorio.
- **Windows, portátil** (`…-windows-x64.zip`): descomprímelo donde quieras, incluso en una memoria USB, e inicia
  `RegexReplacePro.exe`. La configuración se guarda en `settings.dat`, junto al programa.
- **Linux**: haz ejecutable el archivo `.AppImage` (`chmod +x`) y haz doble clic en él.
- **macOS**: abre el `.dmg` y arrastra la app a *Aplicaciones*. La primera vez, haz clic derecho y elige *Abrir*.

En Windows el programa está firmado con un certificado personal, por eso Windows puede indicar un *editor
desconocido*. Si aparece SmartScreen, haz clic en *Más información → Ejecutar de todas formas*.

El idioma del programa se puede cambiar en cualquier momento en *{{&View}} → {{Language}}*.

**Buscar desde el Explorador de archivos (Windows).** En *{{&Tools}} → {{Settings…}} → {{General}}* marca
*{{Explorer menu}}*. Después podrás hacer clic derecho en cualquier carpeta y elegir
*{{Search here with RegexReplace Pro}}*.

**Actualizaciones.** El programa le avisa cuando sale una versión nueva: vea el [capítulo 14](#s14).

<a name="s2"></a>

## 2. La ventana principal

![Ventana principal](screenshots/main.png)

De arriba abajo:

| Parte | Para qué sirve |
|---|---|
| **{{Find}}** | El texto o la expresión regular que se busca. |
| **{{Replace}}** | El texto de reemplazo. Déjalo vacío para borrar lo encontrado. |
| **{{In folder}}** | La carpeta donde buscar. Escríbela, elígela con *{{Browse…}}* o arrastra encima una carpeta del Explorador. |
| **{{Files}}** | Máscaras de archivo: qué archivos buscar, por ejemplo `*.py;*.js`. Vacío significa todos los archivos. |
| **{{Exclude}}** | Carpetas que se saltan, por ejemplo `.git;node_modules`. |
| Botones de opciones | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (ver el [capítulo 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Los tres comandos principales. |
| Lista de resultados (izquierda) | Cada archivo encontrado, con sus líneas debajo. |
| **{{Filter results…}}** | Un cuadro encima de la lista que oculta los resultados que no te interesan. |
| Vista previa (derecha) | El archivo seleccionado, con números de línea y las coincidencias resaltadas. |
| Barra de estado (abajo) | Progreso, tiempo transcurrido, número de archivos y coincidencias, botón *{{Stop}}*. |

Junto a los campos hay pequeños botones:

- **reloj**: las últimas entradas escritas en ese campo;
- **estrella**: *{{Saved searches}}* ([capítulo 12](#s12));
- **.\*?**: *{{Regex helper}}* ([capítulo 9](#s9));
- **A→B**: *{{Multiple replace}}* ([capítulo 10](#s10));
- **{{Filters}}**: solo archivos de cierta fecha o tamaño ([capítulo 5](#s5)).

Puedes arrastrar la línea entre los resultados y la vista previa para cambiar su tamaño. **F4** oculta o muestra
la vista previa (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. La primera búsqueda

1. En **{{Find}}** escribe la palabra que buscas, por ejemplo `TODO`.
2. En **{{In folder}}** elige la carpeta de tu proyecto.
3. En **{{Files}}** escribe `*.txt` (o déjalo vacío para buscar en todos los archivos).
4. Pulsa **Intro** o haz clic en **{{Search}}**.

Los resultados aparecen mientras la búsqueda avanza. **Esc** (o *{{Stop}}*) la detiene. Haz clic en una línea a
la izquierda y la vista previa de la derecha la muestra en su archivo; **F3** y **Mayús+F3** pasan a la
coincidencia siguiente y anterior.

*{{Search}}* nunca modifica nada: puedes buscar todas las veces que quieras sin riesgo.

<a name="s4"></a>

## 4. Opciones de búsqueda

| Opción | Significado |
|---|---|
| **{{Ignore case}}** | `Nombre`, `nombre` y `NOMBRE` son iguales. |
| **{{Whole word}}** | Encuentra `cat` pero no `category`. Solo en búsquedas de texto simple; en una regex usa `\b`. |
| **{{Regex}}** | *{{Find}}* es una expresión regular (sintaxis de Python) en lugar de texto simple. |
| **{{Dot all}}** | Con *{{Regex}}*, el punto `.` también coincide con los saltos de línea, así una coincidencia puede ocupar varias líneas. |
| **{{Subfolders}}** | Busca también en las carpetas dentro de la carpeta elegida. |
| **{{Archives}}** | Busca también dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` y `.tar.bz2`, y puede reemplazar dentro de ellos. |
| **{{Office}}** | Busca también en documentos de Word, Excel, PowerPoint y LibreOffice. **Solo búsqueda.** |
| **{{PDF}}** | Busca también en archivos PDF. **Solo búsqueda.** |

Los documentos *{{Office}}* y *{{PDF}}* se buscan aunque no estén en la máscara de archivos, pero **nunca se
modifican**: los reemplazos los saltan, y el programa lo indica.

<a name="s5"></a>

## 5. Elegir los archivos

**Máscaras de archivo** (*{{Files}}*). Uno o más patrones separados por `;`, aplicados al nombre del archivo:

| Máscara | Archivos buscados |
|---|---|
| *(vacío)* | todos los archivos |
| `*.py` | archivos de Python |
| `*.html;*.css;*.js` | páginas web, estilos y scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` es un carácter) |

**{{Exclude}}.** Nombres de las carpetas que se saltan, separados por `;`, con `*` y `?` permitidos. Por defecto se
saltan `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` y `.vs`.

Botón **{{Filters}}**:

- **{{Modified in the last (days)}}**: solo archivos recientes;
- **{{Size at least}} / {{Size at most}}**: solo archivos de cierto tamaño;
- **{{Skip what .gitignore excludes}}**: para programadores, sigue los archivos `.gitignore` del proyecto.
- **{{File also contains}} / {{File does not contain}}**: busca solo en los archivos que también contienen, o que no contienen, otro texto; en los comprimidos se aplica a cada archivo contenido.

Los filtros siguen activos hasta que los borres (*{{Reset}}*). Mientras excluyen archivos, el botón *{{Filters}}*
aparece resaltado, así siempre sabes que están activos.

<a name="s6"></a>

## 6. Leer los resultados

Cada archivo de la lista muestra cuántas coincidencias tiene; ábrelo para ver las líneas. El resumen encima de la
lista da los totales.

**La vista previa** muestra todo el archivo con números de línea, su codificación y tipo de salto de línea, y cada
coincidencia resaltada. Cuando *{{Replace}}* está relleno, un cuadro bajo la vista previa muestra la línea
seleccionada antes (−) y después (+) del cambio, para comprobar el resultado antes de tocar ningún archivo.

**{{Filter results…}}** (el cuadro encima de la lista, **Ctrl+Mayús+F**). Mientras escribes, solo quedan visibles
los archivos y líneas que contienen ese texto:

- mira la ruta del archivo y el texto de las líneas de resultado;
- no distingue mayúsculas y minúsculas y toma el texto literalmente (sin regex: `.py` significa ".py");
- cuando coincide el nombre de un archivo, todas sus líneas siguen visibles;
- la **×** del cuadro, o borrar el texto, vuelve a mostrarlo todo.

Ejemplos: con miles de resultados, escribe `\test\` para ver solo los archivos de carpetas *test*, o `import` para
ver solo las líneas que contienen "import".

> **Importante.** El filtro solo cambia **lo que ves**. No cambia lo que se reemplaza: *{{Replace all}}*
> reemplaza en todos los archivos encontrados, y *{{Replace in checked}}* en todos los archivos marcados, incluidos
> los que el filtro oculta. Para dejar fuera un archivo, desmárcalo y usa *{{Replace in checked}}*.

**Menú del clic derecho** de la lista: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Resultados muy grandes.** Se listan como máximo 300 líneas por archivo y 100.000 líneas en total; más allá, las
coincidencias solo se cuentan (el resumen lo indica). Los reemplazos y los informes incluyen siempre todas las
coincidencias.

<a name="s7"></a>

## 7. Reemplazar

Hay dos maneras:

- **{{Replace all}}** (Ctrl+Mayús+R): busca de nuevo y reemplaza **en todos los archivos encontrados**, marcados o
  no.
- **{{Replace in checked}}**: reemplaza solo lo marcado en los resultados. Cada archivo y cada línea tienen su
  propia casilla: desmarca lo que debe quedar igual. La **barra espaciadora** marca o desmarca las líneas
  seleccionadas.

**{{Replace preview}}.** Antes de escribir nada, una ventana muestra los cambios archivo por archivo. La usan
*{{Replace all}}*, *{{Replace in checked}}* y *{{Multiple replace}}*; *{{Replace all}}* primero hace una búsqueda. En
cada archivo ve cada línea tal como está ahora (−, coincidencia en rojo) y como quedará (+, reemplazo en verde). La
cabecera muestra la ruta, el número del archivo sobre el total y cuántos archivos ya están confirmados; la ventana
también indica si se harán copias de seguridad.

- **{{Replace in this file}}** (Intro): confirma este archivo y muestra el siguiente;
- **{{Skip this file}}**: deja este archivo sin cambios;
- **{{Replace in all remaining files}}**: confirma este archivo y todos los siguientes;
- **{{Cancel}}**: no reemplaza nada. Si ya hay archivos confirmados, el programa pregunta antes: *{{Replace}}* (solo
  esos archivos), *{{Replace nothing}}* o *{{Cancel}}* (volver a la vista previa).

No se escribe nada hasta el final. Los documentos *{{Office}}* y *{{PDF}}* no se muestran, porque nunca se modifican.
Desmarque *{{Show this preview before every replace}}* para desactivar la vista previa, y vuelva a activarla en
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Sin vista previa, el programa solo pide una
confirmación e indica si se harán copias de seguridad.

Forma de trabajar recomendada:

1. rellena *{{Find}}* y *{{Replace}}* y haz clic en **{{Search}}**;
2. mira los resultados y el cuadro antes/después bajo la vista previa;
3. desmarca lo que no debe cambiar;
4. haga clic en **{{Replace all}}** o **{{Replace in checked}}** y revise cada archivo en la ventana de vista previa.

Si cambias *{{Find}}* o las opciones después de buscar, *{{Replace in checked}}* te pide buscar de nuevo, para no
reemplazar nunca algo distinto de lo que marcaste. Un archivo modificado por otro programa después de la búsqueda
no se toca.

Los archivos se guardan con su codificación original y sus saltos de línea originales (Windows o Unix).

<a name="s8"></a>

## 8. Deshacer y copias de seguridad

- **Deshacer** (Ctrl+Z, o *{{&Search}} → {{&Undo last replace}}*) restaura los archivos cambiados por el último
  reemplazo.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Si algunos archivos se modificaron después, el programa avisa y puedes dejarlos como están. El número de reemplazos que se conservan se elige en *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Copias de seguridad**: en *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* elige una carpeta.
  Cada archivo se copia allí, con su estructura de carpetas, antes de modificarse. Estas copias se conservan
  después de cerrar el programa.

Para trabajos importantes, configura una carpeta de copias o usa un sistema de control de versiones como Git.

<a name="s9"></a>

## 9. Expresiones regulares

Activa **{{Regex}}** para usar expresiones regulares (sintaxis `re` de Python). Algunos ejemplos:

| Expresión | Encuentra |
|---|---|
| `colou?r` | `color` y `colour` |
| `\d+` | uno o más dígitos |
| `\bv\d+\.\d+` | versiones como `v1.2`, `v10.0` |
| `^\s*#` | líneas que empiezan por `#` (comentarios) |
| `\w+@\w+\.\w+` | direcciones de correo sencillas |
| `(\d{2})/(\d{2})/(\d{4})` | fechas como `31/12/2026`, con tres grupos |

**Reemplazo con grupos.** En *{{Replace}}*, `\1` es **toda la coincidencia**, y `\2`, `\3`, … son los grupos entre
paréntesis de tu expresión, en orden. Ejemplo: para convertir `31/12/2026` en `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` en el reemplazo es un salto de línea. Sin *{{Regex}}*, el reemplazo se usa exactamente como se escribió.

| {{Replace}} | |
|---|---|
| `\U` | {{from here to \E: uppercase}} |
| `\L` | {{from here to \E: lowercase}} |
| `\E` | {{end of \U or \L}} |
| `\u` | {{next letter uppercase}} |
| `\l` | {{next letter lowercase}} |
| `\i` | {{counter: 1, 2, 3… (restarts in each file)}} |
| `\i{001}` | {{counter with leading zeros: 001, 002…}} |
| `\i{10,5}` | {{counter from 10, adding 5 each time}} |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**{{Regex helper}}** (**F2** o el botón *.\*?*). Explica tu expresión parte por parte, te deja probarla con tu
propio texto y muestra el resultado del reemplazo antes de tocar ningún archivo. A la izquierda hay patrones
listos para direcciones de correo, URL, fechas, números y más.

![Asistente de regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Once lecciones cortas, desde lo básico hasta
reemplazos con grupos. Cada ejemplo se abre en el asistente de regex con un clic.

<a name="s10"></a>

## 10. Reemplazo múltiple

Botón **A→B** (o **Ctrl+M**): *{{Multiple replace}}*. Una lista de pares buscar → reemplazar, aplicados juntos en
una sola pasada.

- Cada fila tiene sus propias opciones *{{Regex}}*, *{{Ignore case}}* y *{{Whole word}}*.
- Todas las filas trabajan sobre el texto original, así `A→B` y `B→A` intercambian de verdad dos palabras.
- Cuando dos filas encuentran texto superpuesto, gana la que empieza antes, y luego la más larga.
- Puedes pegar filas desde Excel, o importar y exportar la lista como CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** muestra lo que cambiaría; **{{Replace all}}** aplica la lista.

Ejemplo: traducir tres etiquetas en todo un sitio web de una vez:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Inicio` |
| `Contact us` | `Contacto` |
| `Search` | `Buscar` |

<a name="s11"></a>

## 11. Editar archivos

- **Doble clic en una línea de resultados**: el archivo se abre en tu editor en esa línea (Notepad++ va
  directamente a ella). Elige el editor en *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; si no
  hay ninguno, se usa el editor de texto predeterminado.
- **Doble clic en la vista previa** (o *{{Edit here}}*): se abre un editor rápido con 30 líneas alrededor de la
  línea pulsada. **Ctrl+S** guarda, **Esc** cierra. Conserva la codificación y los saltos de línea del archivo, y
  no toca el archivo si otro programa lo ha cambiado mientras tanto.

<a name="s12"></a>

## 12. Búsquedas guardadas e historial

**{{Saved searches}}** (botón de estrella, **Ctrl+S** para guardar, **Ctrl+O** para abrir). Guardan el texto
buscado, el reemplazo, la carpeta, las máscaras, las opciones y los filtros con el nombre que elijas. Al abrir una
se rellenan los campos sin iniciar la búsqueda, para que puedas revisarlos primero.

**{{History}}.** Cada campo recuerda tus últimas entradas (hasta 100). Haz clic en el botón del reloj para verlas,
o empieza a escribir para recibir sugerencias. En *{{&Tools}} → {{History…}}* (**Ctrl+H**) puedes editarlas,
reordenarlas, quitarlas o vaciarlas.

<a name="s13"></a>

## 13. Exportar los resultados

*{{&File}} → {{Export results…}}* (**Ctrl+E**). El formato sigue la extensión que elijas:

- **Excel** (`.xlsx`): coincidencias resaltadas y con filtros, más hojas con los archivos, la configuración de la
  búsqueda y los posibles errores;
- **HTML**: una sola página para cualquier navegador, con rutas en las que se puede hacer clic;
- **CSV**, **JSON** o **texto**, para otros programas.

El informe contiene siempre todas las coincidencias, incluso las que superan las 300 líneas por archivo de la lista.

<a name="s14"></a>

## 14. Configuración

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Cada cambio se aplica al momento.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: los archivos se leen primero como UTF-8; si falla, la codificación se detecta automáticamente,
  o el programa prueba en orden las codificaciones preferidas. Cámbialas solo si algunos archivos muestran
  caracteres erróneos.
- **{{History}}**: las listas de entradas anteriores de cada campo.

**Temas e idiomas.** *{{&View}} → {{Theme}}* ofrece más de 70 temas claros y oscuros (al pasar por encima se ve la
vista previa); *{{&View}} → {{Language}}* ofrece 47 idiomas. Ambos pueden seguir a Windows (*{{Same as Windows}}*).

**Actualizaciones.** Al iniciarse, como mucho una vez al día, el programa pregunta a GitHub cuál es la última
Release; solo envía el nombre y la versión del programa, ningún dato personal. Si la Release es más reciente, un
mensaje ofrece *{{Download}}* (abre la página de la Release en el navegador: nada se descarga ni se instala solo),
*{{Skip this version}}* (no más avisos automáticos para esa versión) y *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* comprueba al momento y siempre indica el resultado. En
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* activa o desactiva la
comprobación automática, y *{{Check now}}* comprueba al momento.

**Pasar a otro PC.** *{{&Tools}} → {{Export settings…}}* guarda todo (historial, búsquedas guardadas, opciones) en
un archivo; *{{&Tools}} → {{Import settings…}}* lo carga en el otro PC.

**Dónde se guarda la configuración:** `%APPDATA%\RegexReplacePro` (Windows con instalador), junto al programa
(versión portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* la abre.

<a name="s15"></a>

## 15. Línea de comandos

`rdr` usa el mismo motor que la ventana, para scripts y tareas programadas. `rdr --help` muestra todas las
opciones.

    rdr "TODO" C:\proyecto -m "*.py;*.js"               búsqueda
    rdr -E "\bv\d+\.\d+" . -o versiones.xlsx            búsqueda regex, con informe Excel
    rdr "viejo" . -r "nuevo"                            muestra lo que cambiaría
    rdr "viejo" . -r "nuevo" --apply --backup D:\copias reemplaza, guardando copias de los originales
    rdr --saved "Nombre" -o informe.csv                 ejecuta una búsqueda guardada en el programa

**Sin `--apply` no se modifica nada.** Los reemplazos hechos desde la línea de comandos no se pueden deshacer desde
la ventana, así que usa `--backup`. Códigos de salida: 0 encontrado, 1 nada encontrado, 2 errores.

<a name="s16"></a>

## 16. Atajos de teclado

| Tecla | Acción |
|---|---|
| Intro (en los campos) / Ctrl+Intro | {{Search}} |
| Esc | {{Stop}} |
| F3 / Mayús+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Mayús+F | {{Filter results}} |
| Ctrl+Mayús+R | {{Replace &all}} |
| Ctrl+Z | {{&Undo last replace}} |
| Ctrl+Shift+Z | {{Replacement history}} |
| Ctrl+M | {{Multiple replace}} |
| Ctrl+S / Ctrl+O | {{Save this search…}} / {{Saved searches}} |
| Ctrl+E | {{Export results…}} |
| Ctrl+H | {{History…}} |
| Ctrl+, | {{Settings…}} |
| F1 | {{Regex tutorial}} |
| F2 | {{Regex helper}} |
| F4 | {{Preview panel}} |
| Intro ({{Replace preview}}) | {{Replace in this file}} |
| Barra espaciadora | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Preguntas y problemas

**Falta un archivo que esperaba en los resultados.** Revisa la máscara de archivos, el campo *{{Exclude}}*, la
opción *{{Subfolders}}* y el botón *{{Filters}}* (resaltado cuando está activo). Comprueba también que
*{{Filter results…}}* esté vacío.

**Los archivos de Word, Excel o PDF no han cambiado.** Son solo de búsqueda: el programa nunca los modifica.

**Caracteres extraños en la vista previa.** El archivo usa una codificación poco común: configúrala en
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Expresión no válida".** Con *{{Regex}}* activo, caracteres como `( ) [ ] . * + ? \ |` tienen un significado
especial. Para buscarlos literalmente, ponles `\` delante (`\.` encuentra un punto) o desactiva *{{Regex}}*.

**La primera búsqueda es lenta.** Normalmente el antivirus revisa cada archivo al abrirlo. Las búsquedas
siguientes en la misma carpeta son mucho más rápidas gracias a la caché de búsqueda.

**He reemplazado algo por error.** Pulsa **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), o recupera los archivos de la carpeta de copias de seguridad.

**Ha salido una versión nueva pero el programa no lo indica.** Compruebe que *{{Check for updates at startup}}*
esté activado (*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), o use *{{&Help}} → {{Check for updates…}}*.
La comprobación necesita acceso a internet hacia github.com.

**Informar de un problema o una idea:** abre un [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
en GitHub.

---

RegexReplace Pro es software libre (GNU GPL 3.0). Si te resulta útil, puedes apoyar su desarrollo con una
[donación](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
