# RegexReplace Pro: manual do utilizador

{{LANGUAGES}}

Este manual explica passo a passo como usar o programa. Botões e menus têm os nomes que o programa mostra neste
idioma. Para a lista de funcionalidades, os downloads e a compilação a partir do código-fonte, veja o
[README](../README.md).

## Índice

1. [Instalação e início](#s1)
2. [A janela principal](#s2)
3. [A primeira pesquisa](#s3)
4. [Opções de pesquisa](#s4)
5. [Escolher os ficheiros](#s5)
6. [Ler os resultados](#s6)
7. [Substituir](#s7)
8. [Anular e cópias de backup](#s8)
9. [Expressões regulares](#s9)
10. [Substituição múltipla](#s10)
11. [Editar ficheiros](#s11)
12. [Pesquisas guardadas e histórico](#s12)
13. [Exportar os resultados](#s13)
14. [Definições](#s14)
15. [Linha de comando](#s15)
16. [Atalhos de teclado](#s16)
17. [Perguntas e problemas](#s17)

---

<a name="s1"></a>

## 1. Instalação e início

Transfira o ficheiro para o seu sistema na página
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalador** (`…-setup.exe`): execute-o, escolha o idioma e se quer instalar só para si (sem palavra-passe
  de administrador) ou para todos os utilizadores. Pode adicionar um ícone no ambiente de trabalho.
- **Windows, portátil** (`…-windows-x64.zip`): descompacte onde quiser, até numa pen USB, e abra
  `RegexReplacePro.exe`. As definições ficam em `settings.dat`, ao lado do programa.
- **Linux**: torne o ficheiro `.AppImage` executável (`chmod +x`) e faça duplo clique sobre ele.
- **macOS**: abra o `.dmg` e arraste a aplicação para *Aplicações*. Da primeira vez, clique com o botão direito e
  escolha *Abrir*.

No Windows o programa é assinado com um certificado pessoal, por isso o Windows pode indicar um *editor
desconhecido*. Se aparecer o SmartScreen, clique em *Mais informações → Executar mesmo assim*.

O idioma do programa pode ser alterado a qualquer momento em *{{&View}} → {{Language}}*.

**Pesquisar a partir do Explorador de Ficheiros (Windows).** Em *{{&Tools}} → {{Settings…}} → {{General}}* marque
*{{Explorer menu}}*. Depois pode clicar com o botão direito em qualquer pasta e escolher
*{{Search here with RegexReplace Pro}}*.

**Atualizações.** O programa avisa quando sai uma nova versão: veja o [capítulo 14](#s14).

<a name="s2"></a>

## 2. A janela principal

![Janela principal](screenshots/main.png)

De cima para baixo:

| Parte | Para que serve |
|---|---|
| **{{Find}}** | O texto ou a expressão regular a procurar. |
| **{{Replace}}** | O texto de substituição. Deixe em branco para apagar o que for encontrado. |
| **{{In folder}}** | A pasta onde pesquisar. Escreva, escolha com *{{Browse…}}* ou arraste para lá uma pasta do Explorador. |
| **{{Files}}** | Máscaras de ficheiro: quais ficheiros pesquisar, por exemplo `*.py;*.js`. Vazio significa todos os ficheiros. |
| **{{Exclude}}** | Pastas a ignorar, por exemplo `.git;node_modules`. |
| Botões de opção | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (veja o [capítulo 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Os três comandos principais. |
| Lista de resultados (à esquerda) | Cada ficheiro encontrado, com as linhas encontradas por baixo. |
| **{{Filter results…}}** | Uma caixa acima da lista que esconde os resultados que não interessam. |
| Pré-visualização (à direita) | O ficheiro selecionado, com números de linha e as ocorrências destacadas. |
| Barra de estado (em baixo) | Progresso, tempo decorrido, número de ficheiros e ocorrências, botão *{{Stop}}*. |

Ao lado dos campos há pequenos botões:

- **relógio**: as últimas entradas escritas naquele campo;
- **estrela**: *{{Saved searches}}* ([capítulo 12](#s12));
- **.\*?**: *{{Regex helper}}* ([capítulo 9](#s9));
- **A→B**: *{{Multiple replace}}* ([capítulo 10](#s10));
- **{{Filters}}**: só ficheiros de certa data ou tamanho ([capítulo 5](#s5)).

Pode arrastar a linha entre os resultados e a pré-visualização para mudar o tamanho. **F4** esconde ou mostra a
pré-visualização (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. A primeira pesquisa

1. Em **{{Find}}** escreva a palavra a procurar, por exemplo `TODO`.
2. Em **{{In folder}}** escolha a pasta do seu projeto.
3. Em **{{Files}}** escreva `*.txt` (ou deixe vazio para pesquisar todos os ficheiros).
4. Prima **Enter** ou clique em **{{Search}}**.

Os resultados aparecem enquanto a pesquisa avança. **Esc** (ou *{{Stop}}*) interrompe-a. Clique numa linha à
esquerda e a pré-visualização à direita mostra-a no seu ficheiro; **F3** e **Shift+F3** vão para a ocorrência seguinte
e anterior.

*{{Search}}* nunca modifica nada: pode pesquisar quantas vezes quiser sem risco.

<a name="s4"></a>

## 4. Opções de pesquisa

| Opção | Significado |
|---|---|
| **{{Ignore case}}** | `Nome`, `nome` e `NOME` são iguais. |
| **{{Whole word}}** | Encontra `cat` mas não `category`. Só na pesquisa de texto simples; numa regex use `\b`. |
| **{{Regex}}** | *{{Find}}* é uma expressão regular (sintaxe Python) em vez de texto simples. |
| **{{Dot all}}** | Com *{{Regex}}*, o ponto `.` também corresponde a quebras de linha, por isso uma ocorrência pode ocupar várias linhas. |
| **{{Subfolders}}** | Pesquisa também nas pastas dentro da pasta escolhida. |
| **{{Archives}}** | Pesquisa também dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e pode substituir dentro deles. |
| **{{Office}}** | Pesquisa também em documentos Word, Excel, PowerPoint e LibreOffice. **Só pesquisa.** |
| **{{PDF}}** | Pesquisa também em ficheiros PDF. **Só pesquisa.** |

Os documentos *{{Office}}* e *{{PDF}}* são pesquisados mesmo que não estejam na máscara de ficheiros, mas **nunca
são modificados**: as substituições ignoram-nos, e o programa avisa.

<a name="s5"></a>

## 5. Escolher os ficheiros

**Máscaras de ficheiro** (*{{Files}}*). Um ou mais padrões separados por `;`, aplicados ao nome do ficheiro:

| Máscara | Ficheiros pesquisados |
|---|---|
| *(vazio)* | todos os ficheiros |
| `*.py` | ficheiros Python |
| `*.html;*.css;*.js` | páginas web, estilos e scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` é um carácter) |

**{{Exclude}}.** Nomes das pastas a ignorar, separados por `;`, com `*` e `?` permitidos. Por predefinição são ignoradas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Botão **{{Filters}}**:

- **{{Modified in the last (days)}}**: só ficheiros recentes;
- **{{Size at least}} / {{Size at most}}**: só ficheiros de certo tamanho;
- **{{Skip what .gitignore excludes}}**: para programadores, segue os ficheiros `.gitignore` do projeto.
- **{{File also contains}} / {{File does not contain}}**: pesquisa apenas nos ficheiros que também contêm, ou que não contêm, outro texto; nos arquivos comprimidos aplica-se a cada ficheiro contido.

Os filtros continuam ativos até os limpar (*{{Reset}}*). Enquanto excluem ficheiros, o botão *{{Filters}}*
fica destacado, para saber sempre que estão ativos.

<a name="s6"></a>

## 6. Ler os resultados

Cada ficheiro da lista mostra quantas ocorrências tem; abra-o para ver as linhas. O resumo acima da lista dá os
totais.

**A pré-visualização** mostra o ficheiro inteiro com números de linha, a codificação e o tipo de quebra de linha, e
cada ocorrência destacada. Quando *{{Replace}}* está preenchido, uma caixa por baixo da pré-visualização mostra a linha
selecionada antes (−) e depois (+) da mudança, para verificar o resultado antes de alterar qualquer ficheiro.

**{{Filter results…}}** (a caixa acima da lista, **Ctrl+Shift+F**). Enquanto escreve, ficam visíveis só os
ficheiros e linhas que contêm aquele texto:

- analisa o caminho do ficheiro e o texto das linhas de resultado;
- não diferencia maiúsculas e minúsculas e toma o texto literalmente (sem regex: `.py` significa ".py");
- quando o nome de um ficheiro corresponde, todas as suas linhas continuam visíveis;
- o **×** da caixa, ou apagar o texto, mostra tudo de novo.

Exemplos: com milhares de resultados, escreva `\test\` para ver só os ficheiros das pastas *test*, ou `import` para
ver só as linhas que contêm "import".

> **Importante.** O filtro muda só **o que vê**. Não muda o que é substituído: *{{Replace all}}* substitui em
> todos os ficheiros encontrados, e *{{Replace in checked}}* em todos os ficheiros marcados, incluindo os que o
> filtro esconde. Para deixar um ficheiro de fora, desmarque-o e use *{{Replace in checked}}*.

**Menu do botão direito** da lista: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Resultados muito grandes.** São listadas no máximo 300 linhas por ficheiro e 100.000 linhas no total; além disso,
as ocorrências são só contadas (o resumo avisa). As substituições e os relatórios incluem sempre todas as
ocorrências.

<a name="s7"></a>

## 7. Substituir

Há duas maneiras:

- **{{Replace all}}** (Ctrl+Shift+R): pesquisa de novo e substitui **em todos os ficheiros encontrados**, marcados
  ou não.
- **{{Replace in checked}}**: substitui só o que está marcado nos resultados. Cada ficheiro e cada linha tem a sua
  própria caixa: desmarque o que deve ficar como está. A **barra de espaço** marca ou desmarca as linhas
  selecionadas.

**{{Replace preview}}.** Antes de gravar seja o que for, uma janela mostra as alterações um ficheiro de cada vez. É
usada por *{{Replace all}}*, *{{Replace in checked}}* e *{{Multiple replace}}*; *{{Replace all}}* faz primeiro uma
pesquisa. Em cada ficheiro vê cada linha tal como está agora (−, ocorrência a vermelho) e como vai ficar (+,
substituição a verde). O cabeçalho mostra o caminho, o número do ficheiro sobre o total e quantos ficheiros já estão
confirmados; a janela indica também se serão feitas cópias de segurança.

- **{{Replace in this file}}** (Enter): confirma este ficheiro e mostra o seguinte;
- **{{Skip this file}}**: deixa este ficheiro sem alterações;
- **{{Replace in all remaining files}}**: confirma este ficheiro e todos os seguintes;
- **{{Cancel}}**: não substitui nada. Se já houver ficheiros confirmados, o programa pergunta primeiro: *{{Replace}}*
  (só esses ficheiros), *{{Replace nothing}}* ou *{{Cancel}}* (voltar à pré-visualização).

Nada é gravado até ao fim. Os documentos *{{Office}}* e *{{PDF}}* não são mostrados, porque nunca são modificados.
Desmarque *{{Show this preview before every replace}}* para desativar a pré-visualização, e volte a ativá-la em
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Sem pré-visualização, o programa só pede uma
confirmação e indica se serão feitas cópias de segurança.

Forma de trabalhar recomendada:

1. preencha *{{Find}}* e *{{Replace}}* e clique em **{{Search}}**;
2. veja os resultados e a caixa antes/depois por baixo da pré-visualização;
3. desmarque o que não deve mudar;
4. clique em **{{Replace all}}** ou **{{Replace in checked}}** e verifique cada ficheiro na janela de pré-visualização.

Se mudar *{{Find}}* ou as opções depois da pesquisa, *{{Replace in checked}}* pede para pesquisar de novo,
assim nunca substitui algo diferente do que marcou. Um ficheiro alterado por outro programa depois da pesquisa
não é tocado.

Os ficheiros são guardados na codificação original e com as quebras de linha originais (Windows ou Unix).

<a name="s8"></a>

## 8. Anular e cópias de backup

- **Anular** (Ctrl+Z, ou *{{&Search}} → {{&Undo last replace}}*) restaura os ficheiros alterados pela última
  substituição.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Se alguns ficheiros foram alterados depois, o programa avisa e pode deixá-los como estão. O número de substituições guardadas define-se em *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Cópias de backup**: em *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* escolha uma pasta. Cada
  ficheiro é copiado para lá, com a sua estrutura de pastas, antes de ser modificado. Essas cópias mantêm-se depois
  de fechar o programa.

Para trabalhos importantes, defina uma pasta de backup ou use um sistema de controlo de versões como o Git.

<a name="s9"></a>

## 9. Expressões regulares

Ative **{{Regex}}** para usar expressões regulares (sintaxe `re` do Python). Alguns exemplos:

| Expressão | Encontra |
|---|---|
| `colou?r` | `color` e `colour` |
| `\d+` | um ou mais dígitos |
| `\bv\d+\.\d+` | versões como `v1.2`, `v10.0` |
| `^\s*#` | linhas que começam com `#` (comentários) |
| `\w+@\w+\.\w+` | endereços de e-mail simples |
| `(\d{2})/(\d{2})/(\d{4})` | datas como `31/12/2026`, com três grupos |

**Substituição com grupos.** Em *{{Replace}}*, `\1` é **a ocorrência inteira**, e `\2`, `\3`, … são os grupos entre
parênteses da sua expressão, por ordem. Exemplo: para transformar `31/12/2026` em `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` na substituição é uma quebra de linha. Sem *{{Regex}}*, a substituição é usada exatamente como foi escrita.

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

**{{Regex helper}}** (**F2** ou o botão *.\*?*). Explica a sua expressão parte por parte, permite testá-la no seu
próprio texto e mostra o resultado da substituição antes de alterar qualquer ficheiro. À esquerda há padrões
prontos para endereços de e-mail, URLs, datas, números e mais.

![Assistente de regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Onze lições curtas, do básico às substituições
com grupos. Cada exemplo abre no assistente de regex com um clique.

<a name="s10"></a>

## 10. Substituição múltipla

Botão **A→B** (ou **Ctrl+M**): *{{Multiple replace}}*. Uma lista de pares procurar → substituir, aplicados em conjunto
numa única passagem.

- Cada linha tem as suas próprias opções *{{Regex}}*, *{{Ignore case}}* e *{{Whole word}}*.
- Todas as linhas trabalham sobre o texto original, por isso `A→B` e `B→A` trocam realmente duas palavras.
- Quando duas linhas encontram texto sobreposto, vence a que começa antes, depois a mais longa.
- Pode colar linhas do Excel, ou importar e exportar a lista como CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** mostra o que mudaria; **{{Replace all}}** aplica a lista.

Exemplo: traduzir três etiquetas num site inteiro de uma vez:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Início` |
| `Contact us` | `Contacto` |
| `Search` | `Pesquisar` |

<a name="s11"></a>

## 11. Editar ficheiros

- **Duplo clique numa linha de resultado**: o ficheiro abre-se no seu editor naquela linha (o Notepad++ vai diretamente
  para ela). Escolha o editor em *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; sem editor
  definido, é usado o editor de texto predefinido.
- **Duplo clique na pré-visualização** (ou *{{Edit here}}*): abre-se um editor rápido com 30 linhas à volta da linha
  clicada. **Ctrl+S** guarda, **Esc** fecha. Mantém a codificação e as quebras de linha do ficheiro, e não altera o
  ficheiro se outro programa o alterou entretanto.

<a name="s12"></a>

## 12. Pesquisas guardadas e histórico

**{{Saved searches}}** (botão estrela, **Ctrl+S** para guardar, **Ctrl+O** para abrir). Guardam texto procurado,
substituição, pasta, máscaras, opções e filtros com um nome à sua escolha. Abrir uma preenche os campos sem iniciar
a pesquisa, para verificar antes.

**{{History}}.** Cada campo lembra as últimas entradas (até 100). Clique no botão do relógio para vê-las, ou comece
a escrever para receber sugestões. Em *{{&Tools}} → {{History…}}* (**Ctrl+H**) pode editá-las, reordená-las,
removê-las ou limpá-las.

<a name="s13"></a>

## 13. Exportar os resultados

*{{&File}} → {{Export results…}}* (**Ctrl+E**). O formato segue a extensão escolhida:

- **Excel** (`.xlsx`): ocorrências destacadas e com filtros, mais folhas com os ficheiros, as definições da
  pesquisa e eventuais erros;
- **HTML**: uma única página para qualquer navegador, com caminhos clicáveis;
- **CSV**, **JSON** ou **texto**, para outros programas.

O relatório contém sempre todas as ocorrências, mesmo as que ultrapassam as 300 linhas por ficheiro mostradas na lista.

<a name="s14"></a>

## 14. Definições

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Cada mudança aplica-se de imediato.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: os ficheiros são lidos primeiro como UTF-8; se falhar, a codificação é detetada
  automaticamente, ou o programa tenta por ordem as codificações preferidas. Altere-as só se alguns ficheiros
  mostrarem caracteres errados.
- **{{History}}**: as listas das entradas anteriores de cada campo.

**Temas e idiomas.** *{{&View}} → {{Theme}}* oferece mais de 70 temas claros e escuros (passar o rato mostra uma
pré-visualização); *{{&View}} → {{Language}}* oferece 47 idiomas. Ambos podem seguir o Windows (*{{Same as Windows}}*).

**Atualizações.** Ao arrancar, no máximo uma vez por dia, o programa pergunta ao GitHub qual é a Release mais
recente; envia apenas o nome e a versão do programa, nenhum dado pessoal. Se a Release for mais recente, uma mensagem
propõe *{{Download}}* (abre a página da Release no navegador: nada é transferido nem instalado automaticamente),
*{{Skip this version}}* (sem mais avisos automáticos para essa versão) e *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* verifica de imediato e indica sempre o resultado. Em
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* ativa ou desativa a
verificação automática, e *{{Check now}}* verifica de imediato.

**Passar para outro PC.** *{{&Tools}} → {{Export settings…}}* guarda tudo (histórico, pesquisas guardadas, opções) num
ficheiro; *{{&Tools}} → {{Import settings…}}* carrega-o no outro PC.

**Onde ficam as definições:** `%APPDATA%\RegexReplacePro` (Windows com instalador), ao lado do programa (versão
portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* abre a pasta.

<a name="s15"></a>

## 15. Linha de comando

`rdr` usa o mesmo motor da janela, para scripts e tarefas agendadas. `rdr --help` lista todas as opções.

    rdr "TODO" C:\projeto -m "*.py;*.js"                pesquisa
    rdr -E "\bv\d+\.\d+" . -o versoes.xlsx              pesquisa regex, com relatório Excel
    rdr "velho" . -r "novo"                             mostra o que mudaria
    rdr "velho" . -r "novo" --apply --backup D:\copias  substitui, guardando cópias dos originais
    rdr --saved "Nome" -o relatorio.csv                 executa uma pesquisa guardada no programa

**Sem `--apply` nada é modificado.** As substituições feitas pela linha de comando não podem ser anuladas a partir da
janela, por isso use `--backup`. Códigos de saída: 0 encontrado, 1 nada encontrado, 2 erros.

<a name="s16"></a>

## 16. Atalhos de teclado

| Tecla | Ação |
|---|---|
| Enter (nos campos) / Ctrl+Enter | {{Search}} |
| Esc | {{Stop}} |
| F3 / Shift+F3 | {{Next match}} / {{Previous match}} |
| Ctrl+F | {{Find field}} |
| Ctrl+Shift+F | {{Filter results}} |
| Ctrl+Shift+R | {{Replace &all}} |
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
| Enter ({{Replace preview}}) | {{Replace in this file}} |
| Barra de espaço | {{Check selected}} / {{Uncheck selected}} |
| Ctrl+Q | {{E&xit}} |

<a name="s17"></a>

## 17. Perguntas e problemas

**Um ficheiro que eu esperava não está nos resultados.** Verifique a máscara de ficheiros, o campo *{{Exclude}}*, a
opção *{{Subfolders}}* e o botão *{{Filters}}* (destacado quando ativo). Verifique também se *{{Filter results…}}*
está vazio.

**Os ficheiros Word, Excel ou PDF não foram alterados.** São só de pesquisa: o programa nunca os modifica.

**Caracteres estranhos na pré-visualização.** O ficheiro usa uma codificação incomum: defina-a em
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Expressão inválida".** Com *{{Regex}}* ativo, caracteres como `( ) [ ] . * + ? \ |` têm um significado especial.
Para procurá-los literalmente, coloque `\` antes (`\.` encontra um ponto) ou desative *{{Regex}}*.

**A primeira pesquisa é lenta.** Normalmente é o antivírus que verifica cada ficheiro ao abri-lo. As pesquisas
seguintes na mesma pasta são muito mais rápidas graças ao cache de pesquisa.

**Substituí algo por engano.** Prima **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), ou recupere os ficheiros da pasta de backup.

**Saiu uma nova versão, mas o programa não o indica.** Verifique se *{{Check for updates at startup}}* está ativo
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), ou use *{{&Help}} → {{Check for updates…}}*. A verificação
precisa de acesso à internet a github.com.

**Comunicar um problema ou uma ideia:** abra uma [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
no GitHub.

---

RegexReplace Pro é software livre (GNU GPL 3.0). Se lhe for útil, pode apoiar o desenvolvimento com uma
[doação](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
