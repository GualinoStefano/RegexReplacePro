# RegexReplace Pro: manual do usuário

{{LANGUAGES}}

Este manual explica passo a passo como usar o programa. Botões e menus têm os nomes que o programa mostra neste
idioma. Para a lista de recursos, os downloads e a compilação a partir do código-fonte, veja o
[README](../README.md).

## Índice

1. [Instalação e início](#s1)
2. [A janela principal](#s2)
3. [A primeira pesquisa](#s3)
4. [Opções de pesquisa](#s4)
5. [Escolher os arquivos](#s5)
6. [Ler os resultados](#s6)
7. [Substituir](#s7)
8. [Desfazer e cópias de backup](#s8)
9. [Expressões regulares](#s9)
10. [Substituição múltipla](#s10)
11. [Editar arquivos](#s11)
12. [Pesquisas salvas e histórico](#s12)
13. [Exportar os resultados](#s13)
14. [Configurações](#s14)
15. [Linha de comando](#s15)
16. [Atalhos de teclado](#s16)
17. [Perguntas e problemas](#s17)

---

<a name="s1"></a>

## 1. Instalação e início

Baixe o arquivo para o seu sistema na página
[Releases](https://github.com/GualinoStefano/RegexReplacePro/releases).

- **Windows, instalador** (`…-setup.exe`): execute-o, escolha o idioma e se quer instalar só para você (sem senha
  de administrador) ou para todos os usuários. Você pode adicionar um ícone na área de trabalho.
- **Windows, portátil** (`…-windows-x64.zip`): descompacte onde quiser, até num pendrive, e abra
  `RegexReplacePro.exe`. As configurações ficam em `settings.dat`, ao lado do programa.
- **Linux**: torne o arquivo `.AppImage` executável (`chmod +x`) e dê um clique duplo nele.
- **macOS**: abra o `.dmg` e arraste o app para *Aplicativos*. Na primeira vez, clique com o botão direito e
  escolha *Abrir*.

No Windows o programa é assinado com um certificado pessoal, por isso o Windows pode indicar um *editor
desconhecido*. Se aparecer o SmartScreen, clique em *Mais informações → Executar assim mesmo*.

O idioma do programa pode ser trocado a qualquer momento em *{{&View}} → {{Language}}*.

**Pesquisar pelo Explorador de Arquivos (Windows).** Em *{{&Tools}} → {{Settings…}} → {{General}}* marque
*{{Explorer menu}}*. Depois você pode clicar com o botão direito em qualquer pasta e escolher
*{{Search here with RegexReplace Pro}}*.

**Atualizações.** O programa avisa quando sai uma nova versão: veja o [capítulo 14](#s14).

<a name="s2"></a>

## 2. A janela principal

![Janela principal](screenshots/main.png)

De cima para baixo:

| Parte | Para que serve |
|---|---|
| **{{Find}}** | O texto ou a expressão regular a procurar. |
| **{{Replace}}** | O texto de substituição. Deixe vazio para apagar o que for encontrado. |
| **{{In folder}}** | A pasta onde pesquisar. Digite, escolha com *{{Browse…}}* ou arraste uma pasta do Explorador para cima dela. |
| **{{Files}}** | Máscaras de arquivo: quais arquivos pesquisar, por exemplo `*.py;*.js`. Vazio significa todos os arquivos. |
| **{{Exclude}}** | Pastas a ignorar, por exemplo `.git;node_modules`. |
| Botões de opção | *{{Ignore case}}*, *{{Whole word}}*, *{{Regex}}*, *{{Dot all}}*, *{{Subfolders}}*, *{{Archives}}*, *{{Office}}*, *{{PDF}}* (veja o [capítulo 4](#s4)). |
| **{{Search}}**, **{{Replace all}}**, **{{Replace in checked}}** | Os três comandos principais. |
| Lista de resultados (esquerda) | Cada arquivo encontrado, com as linhas encontradas embaixo. |
| **{{Filter results…}}** | Uma caixa acima da lista que esconde os resultados que não interessam. |
| Visualização (direita) | O arquivo selecionado, com números de linha e as ocorrências destacadas. |
| Barra de status (embaixo) | Progresso, tempo decorrido, número de arquivos e ocorrências, botão *{{Stop}}*. |

Ao lado dos campos há pequenos botões:

- **relógio**: as últimas entradas digitadas naquele campo;
- **estrela**: *{{Saved searches}}* ([capítulo 12](#s12));
- **.\*?**: *{{Regex helper}}* ([capítulo 9](#s9));
- **A→B**: *{{Multiple replace}}* ([capítulo 10](#s10));
- **{{Filters}}**: só arquivos de certa data ou tamanho ([capítulo 5](#s5)).

Você pode arrastar a linha entre os resultados e a visualização para mudar o tamanho. **F4** esconde ou mostra a
visualização (*{{&View}} → {{Preview panel}}*).

<a name="s3"></a>

## 3. A primeira pesquisa

1. Em **{{Find}}** digite a palavra a procurar, por exemplo `TODO`.
2. Em **{{In folder}}** escolha a pasta do seu projeto.
3. Em **{{Files}}** digite `*.txt` (ou deixe vazio para pesquisar todos os arquivos).
4. Pressione **Enter** ou clique em **{{Search}}**.

Os resultados aparecem enquanto a pesquisa avança. **Esc** (ou *{{Stop}}*) a interrompe. Clique numa linha à
esquerda e a visualização à direita a mostra no seu arquivo; **F3** e **Shift+F3** vão para a ocorrência seguinte
e anterior.

*{{Search}}* nunca modifica nada: você pode pesquisar quantas vezes quiser sem risco.

<a name="s4"></a>

## 4. Opções de pesquisa

| Opção | Significado |
|---|---|
| **{{Ignore case}}** | `Nome`, `nome` e `NOME` são iguais. |
| **{{Whole word}}** | Encontra `cat` mas não `category`. Só na pesquisa de texto simples; numa regex use `\b`. |
| **{{Regex}}** | *{{Find}}* é uma expressão regular (sintaxe Python) em vez de texto simples. |
| **{{Dot all}}** | Com *{{Regex}}*, o ponto `.` também corresponde a quebras de linha, então uma ocorrência pode ocupar várias linhas. |
| **{{Subfolders}}** | Pesquisa também nas pastas dentro da pasta escolhida. |
| **{{Archives}}** | Pesquisa também dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e pode substituir dentro deles. |
| **{{Office}}** | Pesquisa também em documentos Word, Excel, PowerPoint e LibreOffice. **Só pesquisa.** |
| **{{PDF}}** | Pesquisa também em arquivos PDF. **Só pesquisa.** |

Os documentos *{{Office}}* e *{{PDF}}* são pesquisados mesmo que não estejam na máscara de arquivos, mas **nunca
são modificados**: as substituições os pulam, e o programa avisa.

<a name="s5"></a>

## 5. Escolher os arquivos

**Máscaras de arquivo** (*{{Files}}*). Um ou mais padrões separados por `;`, aplicados ao nome do arquivo:

| Máscara | Arquivos pesquisados |
|---|---|
| *(vazio)* | todos os arquivos |
| `*.py` | arquivos Python |
| `*.html;*.css;*.js` | páginas web, estilos e scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` é um caractere) |

**{{Exclude}}.** Nomes das pastas a ignorar, separados por `;`, com `*` e `?` permitidos. Por padrão são ignoradas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Botão **{{Filters}}**:

- **{{Modified in the last (days)}}**: só arquivos recentes;
- **{{Size at least}} / {{Size at most}}**: só arquivos de certo tamanho;
- **{{Skip what .gitignore excludes}}**: para programadores, segue os arquivos `.gitignore` do projeto.
- **{{File also contains}} / {{File does not contain}}**: pesquisa somente nos arquivos que também contêm, ou que não contêm, outro texto; em arquivos compactados vale para cada arquivo contido.

Os filtros continuam ativos até você limpá-los (*{{Reset}}*). Enquanto excluem arquivos, o botão *{{Filters}}*
fica destacado, para você saber sempre que estão ativos.

<a name="s6"></a>

## 6. Ler os resultados

Cada arquivo da lista mostra quantas ocorrências tem; abra-o para ver as linhas. O resumo acima da lista dá os
totais.

**A visualização** mostra o arquivo inteiro com números de linha, a codificação e o tipo de quebra de linha, e
cada ocorrência destacada. Quando *{{Replace}}* está preenchido, uma caixa abaixo da visualização mostra a linha
selecionada antes (−) e depois (+) da mudança, para você conferir o resultado antes de mexer em qualquer arquivo.

**{{Filter results…}}** (a caixa acima da lista, **Ctrl+Shift+F**). Enquanto você digita, ficam visíveis só os
arquivos e linhas que contêm aquele texto:

- olha o caminho do arquivo e o texto das linhas de resultado;
- não diferencia maiúsculas e minúsculas e toma o texto ao pé da letra (sem regex: `.py` significa ".py");
- quando o nome de um arquivo corresponde, todas as suas linhas continuam visíveis;
- o **×** da caixa, ou apagar o texto, mostra tudo de novo.

Exemplos: com milhares de resultados, digite `\test\` para ver só os arquivos das pastas *test*, ou `import` para
ver só as linhas que contêm "import".

> **Importante.** O filtro muda só **o que você vê**. Não muda o que é substituído: *{{Replace all}}* substitui em
> todos os arquivos encontrados, e *{{Replace in checked}}* em todos os arquivos marcados, inclusive os que o
> filtro esconde. Para deixar um arquivo de fora, desmarque-o e use *{{Replace in checked}}*.

**Menu do botão direito** da lista: *{{Open in editor}}*, *{{Copy lines}}*, *{{Copy file path}}*,
*{{Check selected}}*, *{{Uncheck selected}}*, *{{Check all}}*, *{{Uncheck all}}*, *{{Expand all}}*,
*{{Collapse all}}*.

**Resultados muito grandes.** São listadas no máximo 300 linhas por arquivo e 100.000 linhas no total; além disso,
as ocorrências são só contadas (o resumo avisa). As substituições e os relatórios sempre incluem todas as
ocorrências.

<a name="s7"></a>

## 7. Substituir

Há duas maneiras:

- **{{Replace all}}** (Ctrl+Shift+R): pesquisa de novo e substitui **em todos os arquivos encontrados**, marcados
  ou não.
- **{{Replace in checked}}**: substitui só o que está marcado nos resultados. Cada arquivo e cada linha tem sua
  própria caixa: desmarque o que deve ficar como está. A **barra de espaço** marca ou desmarca as linhas
  selecionadas.

**{{Replace preview}}.** Antes de gravar qualquer coisa, uma janela mostra as alterações um arquivo por vez. Ela é
usada por *{{Replace all}}*, *{{Replace in checked}}* e *{{Multiple replace}}*; *{{Replace all}}* faz uma busca antes.
Em cada arquivo você vê cada linha como está agora (−, ocorrência em vermelho) e como ficará (+, substituição em
verde). O cabeçalho mostra o caminho, o número do arquivo sobre o total e quantos arquivos já estão confirmados; a
janela também informa se serão feitas cópias de segurança.

- **{{Replace in this file}}** (Enter): confirma este arquivo e mostra o próximo;
- **{{Skip this file}}**: deixa este arquivo sem alteração;
- **{{Replace in all remaining files}}**: confirma este arquivo e todos os seguintes;
- **{{Cancel}}**: não substitui nada. Se alguns arquivos já estiverem confirmados, o programa pergunta antes:
  *{{Replace}}* (só esses arquivos), *{{Replace nothing}}* ou *{{Cancel}}* (voltar à visualização).

Nada é gravado até o final. Documentos *{{Office}}* e *{{PDF}}* não aparecem, porque nunca são modificados. Desmarque
*{{Show this preview before every replace}}* para desativar a visualização, e reative-a em
*{{&Tools}} → {{Settings…}} → {{General}} → {{Replace preview}}*. Com a visualização desativada, o programa só pede
uma confirmação e informa se serão feitas cópias de segurança.

Forma de trabalhar recomendada:

1. preencha *{{Find}}* e *{{Replace}}* e clique em **{{Search}}**;
2. veja os resultados e a caixa antes/depois abaixo da visualização;
3. desmarque o que não deve mudar;
4. clique em **{{Replace all}}** ou **{{Replace in checked}}** e confira cada arquivo na janela de visualização.

Se você mudar *{{Find}}* ou as opções depois da pesquisa, *{{Replace in checked}}* pede para pesquisar de novo,
assim nunca substitui algo diferente do que você marcou. Um arquivo alterado por outro programa depois da pesquisa
não é tocado.

Os arquivos são salvos na codificação original e com as quebras de linha originais (Windows ou Unix).

<a name="s8"></a>

## 8. Desfazer e cópias de backup

- **Desfazer** (Ctrl+Z, ou *{{&Search}} → {{&Undo last replace}}*) restaura os arquivos alterados pela última
  substituição.
- **{{Replacement history}}** (Ctrl+Shift+Z): {{The originals of the files modified by the last replacements are kept here: you can restore them even after closing the program.}} Se alguns arquivos foram alterados depois, o programa avisa e você pode deixá-los como estão. O número de substituições guardadas é definido em *{{&Tools}} → {{Settings…}} → {{General}} → {{Replacement history}}*.
- **Cópias de backup**: em *{{&Tools}} → {{Settings…}} → {{General}} → {{Backup folder}}* escolha uma pasta. Cada
  arquivo é copiado para lá, com sua estrutura de pastas, antes de ser modificado. Essas cópias continuam depois
  que o programa é fechado.

Para trabalhos importantes, defina uma pasta de backup ou use um sistema de controle de versão como o Git.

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
parênteses da sua expressão, em ordem. Exemplo: para transformar `31/12/2026` em `2026-12-31`:

- {{Find}}: `(\d{2})/(\d{2})/(\d{4})`
- {{Replace}}: `\4-\3-\2`

`\n` na substituição é uma quebra de linha. Sem *{{Regex}}*, a substituição é usada exatamente como foi digitada.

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

**{{Regex helper}}** (**F2** ou o botão *.\*?*). Explica sua expressão parte por parte, deixa você testá-la no seu
próprio texto e mostra o resultado da substituição antes de mexer em qualquer arquivo. À esquerda há padrões
prontos para endereços de e-mail, URLs, datas, números e mais.

![Assistente de regex](screenshots/regex-helper.png)

**{{Regex tutorial}}** (**F1**, *{{&Help}} → {{Regex tutorial}}*). Onze lições curtas, do básico às substituições
com grupos. Cada exemplo abre no assistente de regex com um clique.

<a name="s10"></a>

## 10. Substituição múltipla

Botão **A→B** (ou **Ctrl+M**): *{{Multiple replace}}*. Uma lista de pares procurar → substituir, aplicados juntos
numa só passada.

- Cada linha tem suas próprias opções *{{Regex}}*, *{{Ignore case}}* e *{{Whole word}}*.
- Todas as linhas trabalham sobre o texto original, então `A→B` e `B→A` trocam de verdade duas palavras.
- Quando duas linhas encontram texto sobreposto, vence a que começa antes, depois a mais longa.
- Você pode colar linhas do Excel, ou importar e exportar a lista como CSV (*{{Import…}}*, *{{Export…}}*).
- **{{Search}}** mostra o que mudaria; **{{Replace all}}** aplica a lista.

Exemplo: traduzir três rótulos num site inteiro de uma vez:

| {{Find}} | {{Replace}} |
|---|---|
| `Home` | `Início` |
| `Contact us` | `Contato` |
| `Search` | `Pesquisar` |

<a name="s11"></a>

## 11. Editar arquivos

- **Clique duplo numa linha de resultado**: o arquivo abre no seu editor naquela linha (o Notepad++ vai direto
  para ela). Escolha o editor em *{{&Tools}} → {{Settings…}} → {{General}} → {{External editor}}*; sem editor
  definido, é usado o editor de texto padrão.
- **Clique duplo na visualização** (ou *{{Edit here}}*): abre um editor rápido com 30 linhas em volta da linha
  clicada. **Ctrl+S** salva, **Esc** fecha. Mantém a codificação e as quebras de linha do arquivo, e não mexe no
  arquivo se outro programa o alterou nesse meio-tempo.

<a name="s12"></a>

## 12. Pesquisas salvas e histórico

**{{Saved searches}}** (botão estrela, **Ctrl+S** para salvar, **Ctrl+O** para abrir). Guardam texto procurado,
substituição, pasta, máscaras, opções e filtros com um nome à sua escolha. Abrir uma preenche os campos sem iniciar
a pesquisa, para você conferir antes.

**{{History}}.** Cada campo lembra as últimas entradas (até 100). Clique no botão do relógio para vê-las, ou comece
a digitar para receber sugestões. Em *{{&Tools}} → {{History…}}* (**Ctrl+H**) você pode editá-las, reordená-las,
removê-las ou limpá-las.

<a name="s13"></a>

## 13. Exportar os resultados

*{{&File}} → {{Export results…}}* (**Ctrl+E**). O formato segue a extensão escolhida:

- **Excel** (`.xlsx`): ocorrências destacadas e com filtros, mais planilhas com os arquivos, as configurações da
  pesquisa e eventuais erros;
- **HTML**: uma única página para qualquer navegador, com caminhos clicáveis;
- **CSV**, **JSON** ou **texto**, para outros programas.

O relatório sempre contém todas as ocorrências, mesmo as além das 300 linhas por arquivo mostradas na lista.

<a name="s14"></a>

## 14. Configurações

*{{&Tools}} → {{Settings…}}* (**Ctrl+,**). Cada mudança vale na hora.

- **{{General}}**: *{{External editor}}*, *{{Backup folder}}*, *{{Replacement history}}*, *{{Theme}}*, *{{Language}}*, *{{Search cache}}*,
  *{{Search processes}}*, *{{Explorer menu}}*, *{{Updates}}*.
- **{{Encoding}}**: os arquivos são lidos primeiro como UTF-8; se falhar, a codificação é detectada
  automaticamente, ou o programa tenta em ordem as codificações preferidas. Mude-as só se alguns arquivos
  mostrarem caracteres errados.
- **{{History}}**: as listas das entradas anteriores de cada campo.

**Temas e idiomas.** *{{&View}} → {{Theme}}* oferece mais de 70 temas claros e escuros (passar o mouse mostra uma
prévia); *{{&View}} → {{Language}}* oferece 47 idiomas. Ambos podem seguir o Windows (*{{Same as Windows}}*).

**Atualizações.** Ao iniciar, no máximo uma vez por dia, o programa pergunta ao GitHub qual é a Release mais
recente; ele envia só o nome e a versão do programa, nenhum dado pessoal. Se a Release for mais nova, uma mensagem
oferece *{{Download}}* (abre a página da Release no navegador: nada é baixado ou instalado automaticamente),
*{{Skip this version}}* (sem mais avisos automáticos para essa versão) e *{{Later}}*.
*{{&Help}} → {{Check for updates…}}* verifica na hora e sempre informa o resultado. Em
*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*, *{{Check for updates at startup}}* liga ou desliga a
verificação automática, e *{{Check now}}* verifica na hora.

**Passar para outro PC.** *{{&Tools}} → {{Export settings…}}* salva tudo (histórico, pesquisas salvas, opções) num
arquivo; *{{&Tools}} → {{Import settings…}}* o carrega no outro PC.

**Onde ficam as configurações:** `%APPDATA%\RegexReplacePro` (Windows com instalador), ao lado do programa (versão
portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*{{&Tools}} → {{Open settings folder}}* abre a pasta.

<a name="s15"></a>

## 15. Linha de comando

`rdr` usa o mesmo mecanismo da janela, para scripts e tarefas agendadas. `rdr --help` lista todas as opções.

    rdr "TODO" C:\projeto -m "*.py;*.js"                pesquisa
    rdr -E "\bv\d+\.\d+" . -o versoes.xlsx              pesquisa regex, com relatório Excel
    rdr "velho" . -r "novo"                             mostra o que mudaria
    rdr "velho" . -r "novo" --apply --backup D:\copias  substitui, guardando cópias dos originais
    rdr --saved "Nome" -o relatorio.csv                 executa uma pesquisa salva no programa

**Sem `--apply` nada é modificado.** As substituições feitas pela linha de comando não podem ser desfeitas pela
janela, então use `--backup`. Códigos de saída: 0 encontrado, 1 nada encontrado, 2 erros.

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

**Um arquivo que eu esperava não está nos resultados.** Confira a máscara de arquivos, o campo *{{Exclude}}*, a
opção *{{Subfolders}}* e o botão *{{Filters}}* (destacado quando ativo). Confira também se *{{Filter results…}}*
está vazio.

**Os arquivos Word, Excel ou PDF não foram alterados.** Eles são só de pesquisa: o programa nunca os modifica.

**Caracteres estranhos na visualização.** O arquivo usa uma codificação incomum: defina-a em
*{{&Tools}} → {{Settings…}} → {{Encoding}}*.

**"Expressão inválida".** Com *{{Regex}}* ativo, caracteres como `( ) [ ] . * + ? \ |` têm um significado especial.
Para procurá-los literalmente, coloque `\` na frente (`\.` encontra um ponto) ou desative *{{Regex}}*.

**A primeira pesquisa é lenta.** Normalmente é o antivírus que verifica cada arquivo ao abri-lo. As pesquisas
seguintes na mesma pasta são muito mais rápidas graças ao cache de pesquisa.

**Substituí algo por engano.** Pressione **Ctrl+Z** (*{{Replacement history}}*: Ctrl+Shift+Z), ou recupere os arquivos da pasta de backup.

**Saiu uma nova versão, mas o programa não avisa.** Confira se *{{Check for updates at startup}}* está ligado
(*{{&Tools}} → {{Settings…}} → {{General}} → {{Updates}}*), ou use *{{&Help}} → {{Check for updates…}}*. A verificação
precisa de acesso à internet para github.com.

**Relatar um problema ou uma ideia:** abra uma [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
no GitHub.

---

RegexReplace Pro é software livre (GNU GPL 3.0). Se ele for útil para você, pode apoiar o desenvolvimento com uma
[doação](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
