# RegexReplace Pro: manual de usuario

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · **Español** · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

El idioma del programa se puede cambiar en cualquier momento en *Ver → Idioma*.

**Buscar desde el Explorador de archivos (Windows).** En *Herramientas → Configuración → General* marca
*Menú del Explorador*. Después podrás hacer clic derecho en cualquier carpeta y elegir
*Buscar aquí con RegexReplace Pro*.

**Actualizaciones.** El programa le avisa cuando sale una versión nueva: vea el [capítulo 14](#s14).

<a name="s2"></a>

## 2. La ventana principal

![Ventana principal](screenshots/main.png)

De arriba abajo:

| Parte | Para qué sirve |
|---|---|
| **Buscar** | El texto o la expresión regular que se busca. |
| **Reemplazar** | El texto de reemplazo. Déjalo vacío para borrar lo encontrado. |
| **En la carpeta** | La carpeta donde buscar. Escríbela, elígela con *Examinar* o arrastra encima una carpeta del Explorador. |
| **Archivos** | Máscaras de archivo: qué archivos buscar, por ejemplo `*.py;*.js`. Vacío significa todos los archivos. |
| **Excluir** | Carpetas que se saltan, por ejemplo `.git;node_modules`. |
| Botones de opciones | *Ignorar mayúsculas*, *Palabra completa*, *Regex*, *Punto = todo*, *Subcarpetas*, *Archivos comprimidos*, *Office*, *PDF* (ver el [capítulo 4](#s4)). |
| **Buscar**, **Reemplazar todo**, **Reemplazar en marcados** | Los tres comandos principales. |
| Lista de resultados (izquierda) | Cada archivo encontrado, con sus líneas debajo. |
| **Filtrar resultados** | Un cuadro encima de la lista que oculta los resultados que no te interesan. |
| Vista previa (derecha) | El archivo seleccionado, con números de línea y las coincidencias resaltadas. |
| Barra de estado (abajo) | Progreso, tiempo transcurrido, número de archivos y coincidencias, botón *Detener*. |

Junto a los campos hay pequeños botones:

- **reloj**: las últimas entradas escritas en ese campo;
- **estrella**: *Búsquedas guardadas* ([capítulo 12](#s12));
- **.\*?**: *Ayuda para regex* ([capítulo 9](#s9));
- **A→B**: *Reemplazo múltiple* ([capítulo 10](#s10));
- **Filtros**: solo archivos de cierta fecha o tamaño ([capítulo 5](#s5)).

Puedes arrastrar la línea entre los resultados y la vista previa para cambiar su tamaño. **F4** oculta o muestra
la vista previa (*Ver → Panel de vista previa*).

<a name="s3"></a>

## 3. La primera búsqueda

1. En **Buscar** escribe la palabra que buscas, por ejemplo `TODO`.
2. En **En la carpeta** elige la carpeta de tu proyecto.
3. En **Archivos** escribe `*.txt` (o déjalo vacío para buscar en todos los archivos).
4. Pulsa **Intro** o haz clic en **Buscar**.

Los resultados aparecen mientras la búsqueda avanza. **Esc** (o *Detener*) la detiene. Haz clic en una línea a
la izquierda y la vista previa de la derecha la muestra en su archivo; **F3** y **Mayús+F3** pasan a la
coincidencia siguiente y anterior.

*Buscar* nunca modifica nada: puedes buscar todas las veces que quieras sin riesgo.

<a name="s4"></a>

## 4. Opciones de búsqueda

| Opción | Significado |
|---|---|
| **Ignorar mayúsculas** | `Nombre`, `nombre` y `NOMBRE` son iguales. |
| **Palabra completa** | Encuentra `cat` pero no `category`. Solo en búsquedas de texto simple; en una regex usa `\b`. |
| **Regex** | *Buscar* es una expresión regular (sintaxis de Python) en lugar de texto simple. |
| **Punto = todo** | Con *Regex*, el punto `.` también coincide con los saltos de línea, así una coincidencia puede ocupar varias líneas. |
| **Subcarpetas** | Busca también en las carpetas dentro de la carpeta elegida. |
| **Archivos comprimidos** | Busca también dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` y `.tar.bz2`, y puede reemplazar dentro de ellos. |
| **Office** | Busca también en documentos de Word, Excel, PowerPoint y LibreOffice. **Solo búsqueda.** |
| **PDF** | Busca también en archivos PDF. **Solo búsqueda.** |

Los documentos *Office* y *PDF* se buscan aunque no estén en la máscara de archivos, pero **nunca se
modifican**: los reemplazos los saltan, y el programa lo indica.

<a name="s5"></a>

## 5. Elegir los archivos

**Máscaras de archivo** (*Archivos*). Uno o más patrones separados por `;`, aplicados al nombre del archivo:

| Máscara | Archivos buscados |
|---|---|
| *(vacío)* | todos los archivos |
| `*.py` | archivos de Python |
| `*.html;*.css;*.js` | páginas web, estilos y scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` es un carácter) |

**Excluir.** Nombres de las carpetas que se saltan, separados por `;`, con `*` y `?` permitidos. Por defecto se
saltan `.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` y `.vs`.

Botón **Filtros**:

- **Modificados en los últimos (días)**: solo archivos recientes;
- **Tamaño mínimo / Tamaño máximo**: solo archivos de cierto tamaño;
- **Omitir lo que excluye .gitignore**: para programadores, sigue los archivos `.gitignore` del proyecto.
- **El archivo también contiene / El archivo no contiene**: busca solo en los archivos que también contienen, o que no contienen, otro texto; en los comprimidos se aplica a cada archivo contenido.

Los filtros siguen activos hasta que los borres (*Restablecer*). Mientras excluyen archivos, el botón *Filtros*
aparece resaltado, así siempre sabes que están activos.

<a name="s6"></a>

## 6. Leer los resultados

Cada archivo de la lista muestra cuántas coincidencias tiene; ábrelo para ver las líneas. El resumen encima de la
lista da los totales.

**La vista previa** muestra todo el archivo con números de línea, su codificación y tipo de salto de línea, y cada
coincidencia resaltada. Cuando *Reemplazar* está relleno, un cuadro bajo la vista previa muestra la línea
seleccionada antes (−) y después (+) del cambio, para comprobar el resultado antes de tocar ningún archivo.

**Filtrar resultados** (el cuadro encima de la lista, **Ctrl+Mayús+F**). Mientras escribes, solo quedan visibles
los archivos y líneas que contienen ese texto:

- mira la ruta del archivo y el texto de las líneas de resultado;
- no distingue mayúsculas y minúsculas y toma el texto literalmente (sin regex: `.py` significa ".py");
- cuando coincide el nombre de un archivo, todas sus líneas siguen visibles;
- la **×** del cuadro, o borrar el texto, vuelve a mostrarlo todo.

Ejemplos: con miles de resultados, escribe `\test\` para ver solo los archivos de carpetas *test*, o `import` para
ver solo las líneas que contienen "import".

> **Importante.** El filtro solo cambia **lo que ves**. No cambia lo que se reemplaza: *Reemplazar todo*
> reemplaza en todos los archivos encontrados, y *Reemplazar en marcados* en todos los archivos marcados, incluidos
> los que el filtro oculta. Para dejar fuera un archivo, desmárcalo y usa *Reemplazar en marcados*.

**Menú del clic derecho** de la lista: *Abrir en el editor*, *Copiar líneas*, *Copiar ruta del archivo*,
*Marcar la selección*, *Desmarcar la selección*, *Marcar todo*, *Desmarcar todo*, *Expandir todo*,
*Contraer todo*.

**Resultados muy grandes.** Se listan como máximo 300 líneas por archivo y 100.000 líneas en total; más allá, las
coincidencias solo se cuentan (el resumen lo indica). Los reemplazos y los informes incluyen siempre todas las
coincidencias.

<a name="s7"></a>

## 7. Reemplazar

Hay dos maneras:

- **Reemplazar todo** (Ctrl+Mayús+R): busca de nuevo y reemplaza **en todos los archivos encontrados**, marcados o
  no.
- **Reemplazar en marcados**: reemplaza solo lo marcado en los resultados. Cada archivo y cada línea tienen su
  propia casilla: desmarca lo que debe quedar igual. La **barra espaciadora** marca o desmarca las líneas
  seleccionadas.

**Vista previa del reemplazo.** Antes de escribir nada, una ventana muestra los cambios archivo por archivo. La usan
*Reemplazar todo*, *Reemplazar en marcados* y *Reemplazo múltiple*; *Reemplazar todo* primero hace una búsqueda. En
cada archivo ve cada línea tal como está ahora (−, coincidencia en rojo) y como quedará (+, reemplazo en verde). La
cabecera muestra la ruta, el número del archivo sobre el total y cuántos archivos ya están confirmados; la ventana
también indica si se harán copias de seguridad.

- **Reemplazar en este archivo** (Intro): confirma este archivo y muestra el siguiente;
- **Saltar este archivo**: deja este archivo sin cambios;
- **Reemplazar en todos los archivos restantes**: confirma este archivo y todos los siguientes;
- **Cancelar**: no reemplaza nada. Si ya hay archivos confirmados, el programa pregunta antes: *Reemplazar* (solo
  esos archivos), *No reemplazar nada* o *Cancelar* (volver a la vista previa).

No se escribe nada hasta el final. Los documentos *Office* y *PDF* no se muestran, porque nunca se modifican.
Desmarque *Mostrar esta vista previa antes de cada reemplazo* para desactivar la vista previa, y vuelva a activarla en
*Herramientas → Configuración → General → Vista previa del reemplazo*. Sin vista previa, el programa solo pide una
confirmación e indica si se harán copias de seguridad.

Forma de trabajar recomendada:

1. rellena *Buscar* y *Reemplazar* y haz clic en **Buscar**;
2. mira los resultados y el cuadro antes/después bajo la vista previa;
3. desmarca lo que no debe cambiar;
4. haga clic en **Reemplazar todo** o **Reemplazar en marcados** y revise cada archivo en la ventana de vista previa.

Si cambias *Buscar* o las opciones después de buscar, *Reemplazar en marcados* te pide buscar de nuevo, para no
reemplazar nunca algo distinto de lo que marcaste. Un archivo modificado por otro programa después de la búsqueda
no se toca.

Los archivos se guardan con su codificación original y sus saltos de línea originales (Windows o Unix).

<a name="s8"></a>

## 8. Deshacer y copias de seguridad

- **Deshacer** (Ctrl+Z, o *Buscar → Deshacer el último reemplazo*) restaura los archivos cambiados por el último
  reemplazo.
- **Historial de reemplazos** (Ctrl+Shift+Z): Aquí se guardan los originales de los archivos modificados por los últimos reemplazos: puedes restaurarlos incluso después de cerrar el programa. Si algunos archivos se modificaron después, el programa avisa y puedes dejarlos como están. El número de reemplazos que se conservan se elige en *Herramientas → Configuración → General → Historial de reemplazos*.
- **Copias de seguridad**: en *Herramientas → Configuración → General → Carpeta de copia de seguridad* elige una carpeta.
  Cada archivo se copia allí, con su estructura de carpetas, antes de modificarse. Estas copias se conservan
  después de cerrar el programa.

Para trabajos importantes, configura una carpeta de copias o usa un sistema de control de versiones como Git.

<a name="s9"></a>

## 9. Expresiones regulares

Activa **Regex** para usar expresiones regulares (sintaxis `re` de Python). Algunos ejemplos:

| Expresión | Encuentra |
|---|---|
| `colou?r` | `color` y `colour` |
| `\d+` | uno o más dígitos |
| `\bv\d+\.\d+` | versiones como `v1.2`, `v10.0` |
| `^\s*#` | líneas que empiezan por `#` (comentarios) |
| `\w+@\w+\.\w+` | direcciones de correo sencillas |
| `(\d{2})/(\d{2})/(\d{4})` | fechas como `31/12/2026`, con tres grupos |

**Reemplazo con grupos.** En *Reemplazar*, `\1` es **toda la coincidencia**, y `\2`, `\3`, … son los grupos entre
paréntesis de tu expresión, en orden. Ejemplo: para convertir `31/12/2026` en `2026-12-31`:

- Buscar: `(\d{2})/(\d{2})/(\d{4})`
- Reemplazar: `\4-\3-\2`

`\n` en el reemplazo es un salto de línea. Sin *Regex*, el reemplazo se usa exactamente como se escribió.

| Reemplazar | |
|---|---|
| `\U` | desde aquí hasta \E: mayúsculas |
| `\L` | desde aquí hasta \E: minúsculas |
| `\E` | fin de \U o \L |
| `\u` | letra siguiente en mayúscula |
| `\l` | letra siguiente en minúscula |
| `\i` | contador: 1, 2, 3… (vuelve a empezar en cada archivo) |
| `\i{001}` | contador con ceros a la izquierda: 001, 002 |
| `\i{10,5}` | contador desde 10, de 5 en 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Ayuda para regex** (**F2** o el botón *.\*?*). Explica tu expresión parte por parte, te deja probarla con tu
propio texto y muestra el resultado del reemplazo antes de tocar ningún archivo. A la izquierda hay patrones
listos para direcciones de correo, URL, fechas, números y más.

![Asistente de regex](screenshots/regex-helper.png)

**Tutorial de expresiones regulares** (**F1**, *Ayuda → Tutorial de expresiones regulares*). Once lecciones cortas, desde lo básico hasta
reemplazos con grupos. Cada ejemplo se abre en el asistente de regex con un clic.

<a name="s10"></a>

## 10. Reemplazo múltiple

Botón **A→B** (o **Ctrl+M**): *Reemplazo múltiple*. Una lista de pares buscar → reemplazar, aplicados juntos en
una sola pasada.

- Cada fila tiene sus propias opciones *Regex*, *Ignorar mayúsculas* y *Palabra completa*.
- Todas las filas trabajan sobre el texto original, así `A→B` y `B→A` intercambian de verdad dos palabras.
- Cuando dos filas encuentran texto superpuesto, gana la que empieza antes, y luego la más larga.
- Puedes pegar filas desde Excel, o importar y exportar la lista como CSV (*Importar*, *Exportar*).
- **Buscar** muestra lo que cambiaría; **Reemplazar todo** aplica la lista.

Ejemplo: traducir tres etiquetas en todo un sitio web de una vez:

| Buscar | Reemplazar |
|---|---|
| `Home` | `Inicio` |
| `Contact us` | `Contacto` |
| `Search` | `Buscar` |

<a name="s11"></a>

## 11. Editar archivos

- **Doble clic en una línea de resultados**: el archivo se abre en tu editor en esa línea (Notepad++ va
  directamente a ella). Elige el editor en *Herramientas → Configuración → General → Editor externo*; si no
  hay ninguno, se usa el editor de texto predeterminado.
- **Doble clic en la vista previa** (o *Editar aquí*): se abre un editor rápido con 30 líneas alrededor de la
  línea pulsada. **Ctrl+S** guarda, **Esc** cierra. Conserva la codificación y los saltos de línea del archivo, y
  no toca el archivo si otro programa lo ha cambiado mientras tanto.

<a name="s12"></a>

## 12. Búsquedas guardadas e historial

**Búsquedas guardadas** (botón de estrella, **Ctrl+S** para guardar, **Ctrl+O** para abrir). Guardan el texto
buscado, el reemplazo, la carpeta, las máscaras, las opciones y los filtros con el nombre que elijas. Al abrir una
se rellenan los campos sin iniciar la búsqueda, para que puedas revisarlos primero.

**Historial.** Cada campo recuerda tus últimas entradas (hasta 100). Haz clic en el botón del reloj para verlas,
o empieza a escribir para recibir sugerencias. En *Herramientas → Historial* (**Ctrl+H**) puedes editarlas,
reordenarlas, quitarlas o vaciarlas.

<a name="s13"></a>

## 13. Exportar los resultados

*Archivo → Exportar resultados* (**Ctrl+E**). El formato sigue la extensión que elijas:

- **Excel** (`.xlsx`): coincidencias resaltadas y con filtros, más hojas con los archivos, la configuración de la
  búsqueda y los posibles errores;
- **HTML**: una sola página para cualquier navegador, con rutas en las que se puede hacer clic;
- **CSV**, **JSON** o **texto**, para otros programas.

El informe contiene siempre todas las coincidencias, incluso las que superan las 300 líneas por archivo de la lista.

<a name="s14"></a>

## 14. Configuración

*Herramientas → Configuración* (**Ctrl+,**). Cada cambio se aplica al momento.

- **General**: *Editor externo*, *Carpeta de copia de seguridad*, *Historial de reemplazos*, *Tema*, *Idioma*, *Caché de búsqueda*,
  *Procesos de búsqueda*, *Menú del Explorador*, *Actualizaciones*.
- **Codificación**: los archivos se leen primero como UTF-8; si falla, la codificación se detecta automáticamente,
  o el programa prueba en orden las codificaciones preferidas. Cámbialas solo si algunos archivos muestran
  caracteres erróneos.
- **Historial**: las listas de entradas anteriores de cada campo.

**Temas e idiomas.** *Ver → Tema* ofrece más de 70 temas claros y oscuros (al pasar por encima se ve la
vista previa); *Ver → Idioma* ofrece 47 idiomas. Ambos pueden seguir a Windows (*Igual que Windows*).

**Actualizaciones.** Al iniciarse, como mucho una vez al día, el programa pregunta a GitHub cuál es la última
Release; solo envía el nombre y la versión del programa, ningún dato personal. Si la Release es más reciente, un
mensaje ofrece *Descargar* (abre la página de la Release en el navegador: nada se descarga ni se instala solo),
*Omitir esta versión* (no más avisos automáticos para esa versión) y *Más tarde*.
*Ayuda → Buscar actualizaciones* comprueba al momento y siempre indica el resultado. En
*Herramientas → Configuración → General → Actualizaciones*, *Buscar actualizaciones al iniciar* activa o desactiva la
comprobación automática, y *Buscar ahora* comprueba al momento.

**Pasar a otro PC.** *Herramientas → Exportar configuración* guarda todo (historial, búsquedas guardadas, opciones) en
un archivo; *Herramientas → Importar configuración* lo carga en el otro PC.

**Dónde se guarda la configuración:** `%APPDATA%\RegexReplacePro` (Windows con instalador), junto al programa
(versión portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Herramientas → Abrir la carpeta de configuración* la abre.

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
| Intro (en los campos) / Ctrl+Intro | Buscar |
| Esc | Detener |
| F3 / Mayús+F3 | Siguiente coincidencia / Coincidencia anterior |
| Ctrl+F | Campo Buscar |
| Ctrl+Mayús+F | Filtrar resultados |
| Ctrl+Mayús+R | Reemplazar todo |
| Ctrl+Z | Deshacer el último reemplazo |
| Ctrl+Shift+Z | Historial de reemplazos |
| Ctrl+M | Reemplazo múltiple |
| Ctrl+S / Ctrl+O | Guardar esta búsqueda / Búsquedas guardadas |
| Ctrl+E | Exportar resultados |
| Ctrl+H | Historial |
| Ctrl+, | Configuración |
| F1 | Tutorial de expresiones regulares |
| F2 | Ayuda para regex |
| F4 | Panel de vista previa |
| Intro (Vista previa del reemplazo) | Reemplazar en este archivo |
| Barra espaciadora | Marcar la selección / Desmarcar la selección |
| Ctrl+Q | Salir |

<a name="s17"></a>

## 17. Preguntas y problemas

**Falta un archivo que esperaba en los resultados.** Revisa la máscara de archivos, el campo *Excluir*, la
opción *Subcarpetas* y el botón *Filtros* (resaltado cuando está activo). Comprueba también que
*Filtrar resultados* esté vacío.

**Los archivos de Word, Excel o PDF no han cambiado.** Son solo de búsqueda: el programa nunca los modifica.

**Caracteres extraños en la vista previa.** El archivo usa una codificación poco común: configúrala en
*Herramientas → Configuración → Codificación*.

**"Expresión no válida".** Con *Regex* activo, caracteres como `( ) [ ] . * + ? \ |` tienen un significado
especial. Para buscarlos literalmente, ponles `\` delante (`\.` encuentra un punto) o desactiva *Regex*.

**La primera búsqueda es lenta.** Normalmente el antivirus revisa cada archivo al abrirlo. Las búsquedas
siguientes en la misma carpeta son mucho más rápidas gracias a la caché de búsqueda.

**He reemplazado algo por error.** Pulsa **Ctrl+Z** (*Historial de reemplazos*: Ctrl+Shift+Z), o recupera los archivos de la carpeta de copias de seguridad.

**Ha salido una versión nueva pero el programa no lo indica.** Compruebe que *Buscar actualizaciones al iniciar*
esté activado (*Herramientas → Configuración → General → Actualizaciones*), o use *Ayuda → Buscar actualizaciones*.
La comprobación necesita acceso a internet hacia github.com.

**Informar de un problema o una idea:** abre un [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
en GitHub.

---

RegexReplace Pro es software libre (GNU GPL 3.0). Si te resulta útil, puedes apoyar su desarrollo con una
[donación](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
