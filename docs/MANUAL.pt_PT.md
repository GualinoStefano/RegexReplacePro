# RegexReplace Pro: manual do utilizador

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · [Português (Brasil)](MANUAL.pt_BR.md) · **Português (Portugal)** · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

O idioma do programa pode ser alterado a qualquer momento em *Ver → Idioma*.

**Pesquisar a partir do Explorador de Ficheiros (Windows).** Em *Ferramentas → Definições → Geral* marque
*Menu do Explorador*. Depois pode clicar com o botão direito em qualquer pasta e escolher
*Pesquisar aqui com o RegexReplace Pro*.

**Atualizações.** O programa avisa quando sai uma nova versão: veja o [capítulo 14](#s14).

<a name="s2"></a>

## 2. A janela principal

![Janela principal](screenshots/main.png)

De cima para baixo:

| Parte | Para que serve |
|---|---|
| **Localizar** | O texto ou a expressão regular a procurar. |
| **Substituir** | O texto de substituição. Deixe em branco para apagar o que for encontrado. |
| **Na pasta** | A pasta onde pesquisar. Escreva, escolha com *Procurar* ou arraste para lá uma pasta do Explorador. |
| **Ficheiros** | Máscaras de ficheiro: quais ficheiros pesquisar, por exemplo `*.py;*.js`. Vazio significa todos os ficheiros. |
| **Excluir** | Pastas a ignorar, por exemplo `.git;node_modules`. |
| Botões de opção | *Ignorar maiúsculas*, *Palavra inteira*, *Regex*, *Ponto = tudo*, *Subpastas*, *Arquivos*, *Office*, *PDF* (veja o [capítulo 4](#s4)). |
| **Pesquisar**, **Substituir tudo**, **Substituir nos assinalados** | Os três comandos principais. |
| Lista de resultados (à esquerda) | Cada ficheiro encontrado, com as linhas encontradas por baixo. |
| **Filtrar resultados** | Uma caixa acima da lista que esconde os resultados que não interessam. |
| Pré-visualização (à direita) | O ficheiro selecionado, com números de linha e as ocorrências destacadas. |
| Barra de estado (em baixo) | Progresso, tempo decorrido, número de ficheiros e ocorrências, botão *Parar*. |

Ao lado dos campos há pequenos botões:

- **relógio**: as últimas entradas escritas naquele campo;
- **estrela**: *Pesquisas guardadas* ([capítulo 12](#s12));
- **.\*?**: *Ajuda para regex* ([capítulo 9](#s9));
- **A→B**: *Substituição múltipla* ([capítulo 10](#s10));
- **Filtros**: só ficheiros de certa data ou tamanho ([capítulo 5](#s5)).

Pode arrastar a linha entre os resultados e a pré-visualização para mudar o tamanho. **F4** esconde ou mostra a
pré-visualização (*Ver → Painel de pré-visualização*).

<a name="s3"></a>

## 3. A primeira pesquisa

1. Em **Localizar** escreva a palavra a procurar, por exemplo `TODO`.
2. Em **Na pasta** escolha a pasta do seu projeto.
3. Em **Ficheiros** escreva `*.txt` (ou deixe vazio para pesquisar todos os ficheiros).
4. Prima **Enter** ou clique em **Pesquisar**.

Os resultados aparecem enquanto a pesquisa avança. **Esc** (ou *Parar*) interrompe-a. Clique numa linha à
esquerda e a pré-visualização à direita mostra-a no seu ficheiro; **F3** e **Shift+F3** vão para a ocorrência seguinte
e anterior.

*Pesquisar* nunca modifica nada: pode pesquisar quantas vezes quiser sem risco.

<a name="s4"></a>

## 4. Opções de pesquisa

| Opção | Significado |
|---|---|
| **Ignorar maiúsculas** | `Nome`, `nome` e `NOME` são iguais. |
| **Palavra inteira** | Encontra `cat` mas não `category`. Só na pesquisa de texto simples; numa regex use `\b`. |
| **Regex** | *Localizar* é uma expressão regular (sintaxe Python) em vez de texto simples. |
| **Ponto = tudo** | Com *Regex*, o ponto `.` também corresponde a quebras de linha, por isso uma ocorrência pode ocupar várias linhas. |
| **Subpastas** | Pesquisa também nas pastas dentro da pasta escolhida. |
| **Arquivos** | Pesquisa também dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e pode substituir dentro deles. |
| **Office** | Pesquisa também em documentos Word, Excel, PowerPoint e LibreOffice. **Só pesquisa.** |
| **PDF** | Pesquisa também em ficheiros PDF. **Só pesquisa.** |

Os documentos *Office* e *PDF* são pesquisados mesmo que não estejam na máscara de ficheiros, mas **nunca
são modificados**: as substituições ignoram-nos, e o programa avisa.

<a name="s5"></a>

## 5. Escolher os ficheiros

**Máscaras de ficheiro** (*Ficheiros*). Um ou mais padrões separados por `;`, aplicados ao nome do ficheiro:

| Máscara | Ficheiros pesquisados |
|---|---|
| *(vazio)* | todos os ficheiros |
| `*.py` | ficheiros Python |
| `*.html;*.css;*.js` | páginas web, estilos e scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` é um carácter) |

**Excluir.** Nomes das pastas a ignorar, separados por `;`, com `*` e `?` permitidos. Por predefinição são ignoradas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Botão **Filtros**:

- **Modificados nos últimos (dias)**: só ficheiros recentes;
- **Tamanho mínimo / Tamanho máximo**: só ficheiros de certo tamanho;
- **Ignorar o que o .gitignore exclui**: para programadores, segue os ficheiros `.gitignore` do projeto.
- **O ficheiro também contém / O ficheiro não contém**: pesquisa apenas nos ficheiros que também contêm, ou que não contêm, outro texto; nos arquivos comprimidos aplica-se a cada ficheiro contido.

Os filtros continuam ativos até os limpar (*Repor*). Enquanto excluem ficheiros, o botão *Filtros*
fica destacado, para saber sempre que estão ativos.

<a name="s6"></a>

## 6. Ler os resultados

Cada ficheiro da lista mostra quantas ocorrências tem; abra-o para ver as linhas. O resumo acima da lista dá os
totais.

**A pré-visualização** mostra o ficheiro inteiro com números de linha, a codificação e o tipo de quebra de linha, e
cada ocorrência destacada. Quando *Substituir* está preenchido, uma caixa por baixo da pré-visualização mostra a linha
selecionada antes (−) e depois (+) da mudança, para verificar o resultado antes de alterar qualquer ficheiro.

**Filtrar resultados** (a caixa acima da lista, **Ctrl+Shift+F**). Enquanto escreve, ficam visíveis só os
ficheiros e linhas que contêm aquele texto:

- analisa o caminho do ficheiro e o texto das linhas de resultado;
- não diferencia maiúsculas e minúsculas e toma o texto literalmente (sem regex: `.py` significa ".py");
- quando o nome de um ficheiro corresponde, todas as suas linhas continuam visíveis;
- o **×** da caixa, ou apagar o texto, mostra tudo de novo.

Exemplos: com milhares de resultados, escreva `\test\` para ver só os ficheiros das pastas *test*, ou `import` para
ver só as linhas que contêm "import".

> **Importante.** O filtro muda só **o que vê**. Não muda o que é substituído: *Substituir tudo* substitui em
> todos os ficheiros encontrados, e *Substituir nos assinalados* em todos os ficheiros marcados, incluindo os que o
> filtro esconde. Para deixar um ficheiro de fora, desmarque-o e use *Substituir nos assinalados*.

**Menu do botão direito** da lista: *Abrir no editor*, *Copiar linhas*, *Copiar caminho do ficheiro*,
*Assinalar a seleção*, *Desassinalar a seleção*, *Assinalar tudo*, *Desassinalar tudo*, *Expandir tudo*,
*Fechar tudo*.

**Resultados muito grandes.** São listadas no máximo 300 linhas por ficheiro e 100.000 linhas no total; além disso,
as ocorrências são só contadas (o resumo avisa). As substituições e os relatórios incluem sempre todas as
ocorrências.

<a name="s7"></a>

## 7. Substituir

Há duas maneiras:

- **Substituir tudo** (Ctrl+Shift+R): pesquisa de novo e substitui **em todos os ficheiros encontrados**, marcados
  ou não.
- **Substituir nos assinalados**: substitui só o que está marcado nos resultados. Cada ficheiro e cada linha tem a sua
  própria caixa: desmarque o que deve ficar como está. A **barra de espaço** marca ou desmarca as linhas
  selecionadas.

**Pré-visualização da substituição.** Antes de gravar seja o que for, uma janela mostra as alterações um ficheiro de cada vez. É
usada por *Substituir tudo*, *Substituir nos assinalados* e *Substituição múltipla*; *Substituir tudo* faz primeiro uma
pesquisa. Em cada ficheiro vê cada linha tal como está agora (−, ocorrência a vermelho) e como vai ficar (+,
substituição a verde). O cabeçalho mostra o caminho, o número do ficheiro sobre o total e quantos ficheiros já estão
confirmados; a janela indica também se serão feitas cópias de segurança.

- **Substituir neste ficheiro** (Enter): confirma este ficheiro e mostra o seguinte;
- **Ignorar este ficheiro**: deixa este ficheiro sem alterações;
- **Substituir em todos os ficheiros restantes**: confirma este ficheiro e todos os seguintes;
- **Cancelar**: não substitui nada. Se já houver ficheiros confirmados, o programa pergunta primeiro: *Substituir*
  (só esses ficheiros), *Não substituir nada* ou *Cancelar* (voltar à pré-visualização).

Nada é gravado até ao fim. Os documentos *Office* e *PDF* não são mostrados, porque nunca são modificados.
Desmarque *Mostrar esta pré-visualização antes de cada substituição* para desativar a pré-visualização, e volte a ativá-la em
*Ferramentas → Definições → Geral → Pré-visualização da substituição*. Sem pré-visualização, o programa só pede uma
confirmação e indica se serão feitas cópias de segurança.

Forma de trabalhar recomendada:

1. preencha *Localizar* e *Substituir* e clique em **Pesquisar**;
2. veja os resultados e a caixa antes/depois por baixo da pré-visualização;
3. desmarque o que não deve mudar;
4. clique em **Substituir tudo** ou **Substituir nos assinalados** e verifique cada ficheiro na janela de pré-visualização.

Se mudar *Localizar* ou as opções depois da pesquisa, *Substituir nos assinalados* pede para pesquisar de novo,
assim nunca substitui algo diferente do que marcou. Um ficheiro alterado por outro programa depois da pesquisa
não é tocado.

Os ficheiros são guardados na codificação original e com as quebras de linha originais (Windows ou Unix).

<a name="s8"></a>

## 8. Anular e cópias de backup

- **Anular** (Ctrl+Z, ou *Pesquisar → Anular a última substituição*) restaura os ficheiros alterados pela última
  substituição.
- **Histórico de substituições** (Ctrl+Shift+Z): Os originais dos ficheiros modificados pelas últimas substituições são guardados aqui: pode restaurá-los mesmo depois de fechar o programa. Se alguns ficheiros foram alterados depois, o programa avisa e pode deixá-los como estão. O número de substituições guardadas define-se em *Ferramentas → Definições → Geral → Histórico de substituições*.
- **Cópias de backup**: em *Ferramentas → Definições → Geral → Pasta de cópia de segurança* escolha uma pasta. Cada
  ficheiro é copiado para lá, com a sua estrutura de pastas, antes de ser modificado. Essas cópias mantêm-se depois
  de fechar o programa.

Para trabalhos importantes, defina uma pasta de backup ou use um sistema de controlo de versões como o Git.

<a name="s9"></a>

## 9. Expressões regulares

Ative **Regex** para usar expressões regulares (sintaxe `re` do Python). Alguns exemplos:

| Expressão | Encontra |
|---|---|
| `colou?r` | `color` e `colour` |
| `\d+` | um ou mais dígitos |
| `\bv\d+\.\d+` | versões como `v1.2`, `v10.0` |
| `^\s*#` | linhas que começam com `#` (comentários) |
| `\w+@\w+\.\w+` | endereços de e-mail simples |
| `(\d{2})/(\d{2})/(\d{4})` | datas como `31/12/2026`, com três grupos |

**Substituição com grupos.** Em *Substituir*, `\1` é **a ocorrência inteira**, e `\2`, `\3`, … são os grupos entre
parênteses da sua expressão, por ordem. Exemplo: para transformar `31/12/2026` em `2026-12-31`:

- Localizar: `(\d{2})/(\d{2})/(\d{4})`
- Substituir: `\4-\3-\2`

`\n` na substituição é uma quebra de linha. Sem *Regex*, a substituição é usada exatamente como foi escrita.

| Substituir | |
|---|---|
| `\U` | daqui até \E: maiúsculas |
| `\L` | daqui até \E: minúsculas |
| `\E` | fim de \U ou \L |
| `\u` | letra seguinte maiúscula |
| `\l` | letra seguinte minúscula |
| `\i` | contador: 1, 2, 3… (recomeça em cada ficheiro) |
| `\i{001}` | contador com zeros à esquerda: 001, 002 |
| `\i{10,5}` | contador a partir de 10, de 5 em 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Ajuda para regex** (**F2** ou o botão *.\*?*). Explica a sua expressão parte por parte, permite testá-la no seu
próprio texto e mostra o resultado da substituição antes de alterar qualquer ficheiro. À esquerda há padrões
prontos para endereços de e-mail, URLs, datas, números e mais.

![Assistente de regex](screenshots/regex-helper.png)

**Tutorial de expressões regulares** (**F1**, *Ajuda → Tutorial de expressões regulares*). Onze lições curtas, do básico às substituições
com grupos. Cada exemplo abre no assistente de regex com um clique.

<a name="s10"></a>

## 10. Substituição múltipla

Botão **A→B** (ou **Ctrl+M**): *Substituição múltipla*. Uma lista de pares procurar → substituir, aplicados em conjunto
numa única passagem.

- Cada linha tem as suas próprias opções *Regex*, *Ignorar maiúsculas* e *Palavra inteira*.
- Todas as linhas trabalham sobre o texto original, por isso `A→B` e `B→A` trocam realmente duas palavras.
- Quando duas linhas encontram texto sobreposto, vence a que começa antes, depois a mais longa.
- Pode colar linhas do Excel, ou importar e exportar a lista como CSV (*Importar*, *Exportar*).
- **Pesquisar** mostra o que mudaria; **Substituir tudo** aplica a lista.

Exemplo: traduzir três etiquetas num site inteiro de uma vez:

| Localizar | Substituir |
|---|---|
| `Home` | `Início` |
| `Contact us` | `Contacto` |
| `Search` | `Pesquisar` |

<a name="s11"></a>

## 11. Editar ficheiros

- **Duplo clique numa linha de resultado**: o ficheiro abre-se no seu editor naquela linha (o Notepad++ vai diretamente
  para ela). Escolha o editor em *Ferramentas → Definições → Geral → Editor externo*; sem editor
  definido, é usado o editor de texto predefinido.
- **Duplo clique na pré-visualização** (ou *Editar aqui*): abre-se um editor rápido com 30 linhas à volta da linha
  clicada. **Ctrl+S** guarda, **Esc** fecha. Mantém a codificação e as quebras de linha do ficheiro, e não altera o
  ficheiro se outro programa o alterou entretanto.

<a name="s12"></a>

## 12. Pesquisas guardadas e histórico

**Pesquisas guardadas** (botão estrela, **Ctrl+S** para guardar, **Ctrl+O** para abrir). Guardam texto procurado,
substituição, pasta, máscaras, opções e filtros com um nome à sua escolha. Abrir uma preenche os campos sem iniciar
a pesquisa, para verificar antes.

**Histórico.** Cada campo lembra as últimas entradas (até 100). Clique no botão do relógio para vê-las, ou comece
a escrever para receber sugestões. Em *Ferramentas → Histórico* (**Ctrl+H**) pode editá-las, reordená-las,
removê-las ou limpá-las.

<a name="s13"></a>

## 13. Exportar os resultados

*Ficheiro → Exportar resultados* (**Ctrl+E**). O formato segue a extensão escolhida:

- **Excel** (`.xlsx`): ocorrências destacadas e com filtros, mais folhas com os ficheiros, as definições da
  pesquisa e eventuais erros;
- **HTML**: uma única página para qualquer navegador, com caminhos clicáveis;
- **CSV**, **JSON** ou **texto**, para outros programas.

O relatório contém sempre todas as ocorrências, mesmo as que ultrapassam as 300 linhas por ficheiro mostradas na lista.

<a name="s14"></a>

## 14. Definições

*Ferramentas → Definições* (**Ctrl+,**). Cada mudança aplica-se de imediato.

- **Geral**: *Editor externo*, *Pasta de cópia de segurança*, *Histórico de substituições*, *Tema*, *Idioma*, *Cache de pesquisa*,
  *Processos de pesquisa*, *Menu do Explorador*, *Atualizações*.
- **Codificação**: os ficheiros são lidos primeiro como UTF-8; se falhar, a codificação é detetada
  automaticamente, ou o programa tenta por ordem as codificações preferidas. Altere-as só se alguns ficheiros
  mostrarem caracteres errados.
- **Histórico**: as listas das entradas anteriores de cada campo.

**Temas e idiomas.** *Ver → Tema* oferece mais de 70 temas claros e escuros (passar o rato mostra uma
pré-visualização); *Ver → Idioma* oferece 47 idiomas. Ambos podem seguir o Windows (*Igual ao Windows*).

**Atualizações.** Ao arrancar, no máximo uma vez por dia, o programa pergunta ao GitHub qual é a Release mais
recente; envia apenas o nome e a versão do programa, nenhum dado pessoal. Se a Release for mais recente, uma mensagem
propõe *Transferir* (abre a página da Release no navegador: nada é transferido nem instalado automaticamente),
*Ignorar esta versão* (sem mais avisos automáticos para essa versão) e *Mais tarde*.
*Ajuda → Procurar atualizações* verifica de imediato e indica sempre o resultado. Em
*Ferramentas → Definições → Geral → Atualizações*, *Procurar atualizações ao iniciar* ativa ou desativa a
verificação automática, e *Procurar agora* verifica de imediato.

**Passar para outro PC.** *Ferramentas → Exportar definições* guarda tudo (histórico, pesquisas guardadas, opções) num
ficheiro; *Ferramentas → Importar definições* carrega-o no outro PC.

**Onde ficam as definições:** `%APPDATA%\RegexReplacePro` (Windows com instalador), ao lado do programa (versão
portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Ferramentas → Abrir a pasta das definições* abre a pasta.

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
| Enter (nos campos) / Ctrl+Enter | Pesquisar |
| Esc | Parar |
| F3 / Shift+F3 | Correspondência seguinte / Correspondência anterior |
| Ctrl+F | Campo Localizar |
| Ctrl+Shift+F | Filtrar resultados |
| Ctrl+Shift+R | Substituir tudo |
| Ctrl+Z | Anular a última substituição |
| Ctrl+Shift+Z | Histórico de substituições |
| Ctrl+M | Substituição múltipla |
| Ctrl+S / Ctrl+O | Guardar esta pesquisa / Pesquisas guardadas |
| Ctrl+E | Exportar resultados |
| Ctrl+H | Histórico |
| Ctrl+, | Definições |
| F1 | Tutorial de expressões regulares |
| F2 | Ajuda para regex |
| F4 | Painel de pré-visualização |
| Enter (Pré-visualização da substituição) | Substituir neste ficheiro |
| Barra de espaço | Assinalar a seleção / Desassinalar a seleção |
| Ctrl+Q | Sair |

<a name="s17"></a>

## 17. Perguntas e problemas

**Um ficheiro que eu esperava não está nos resultados.** Verifique a máscara de ficheiros, o campo *Excluir*, a
opção *Subpastas* e o botão *Filtros* (destacado quando ativo). Verifique também se *Filtrar resultados*
está vazio.

**Os ficheiros Word, Excel ou PDF não foram alterados.** São só de pesquisa: o programa nunca os modifica.

**Caracteres estranhos na pré-visualização.** O ficheiro usa uma codificação incomum: defina-a em
*Ferramentas → Definições → Codificação*.

**"Expressão inválida".** Com *Regex* ativo, caracteres como `( ) [ ] . * + ? \ |` têm um significado especial.
Para procurá-los literalmente, coloque `\` antes (`\.` encontra um ponto) ou desative *Regex*.

**A primeira pesquisa é lenta.** Normalmente é o antivírus que verifica cada ficheiro ao abri-lo. As pesquisas
seguintes na mesma pasta são muito mais rápidas graças ao cache de pesquisa.

**Substituí algo por engano.** Prima **Ctrl+Z** (*Histórico de substituições*: Ctrl+Shift+Z), ou recupere os ficheiros da pasta de backup.

**Saiu uma nova versão, mas o programa não o indica.** Verifique se *Procurar atualizações ao iniciar* está ativo
(*Ferramentas → Definições → Geral → Atualizações*), ou use *Ajuda → Procurar atualizações*. A verificação
precisa de acesso à internet a github.com.

**Comunicar um problema ou uma ideia:** abra uma [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
no GitHub.

---

RegexReplace Pro é software livre (GNU GPL 3.0). Se lhe for útil, pode apoiar o desenvolvimento com uma
[doação](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
