# RegexReplace Pro: manual do usuário

[English](MANUAL.md) · [العربية](MANUAL.ar.md) · [Български](MANUAL.bg.md) · [বাংলা](MANUAL.bn.md) · [Català](MANUAL.ca.md) · [Čeština](MANUAL.cs.md) · [Dansk](MANUAL.da.md) · [Deutsch](MANUAL.de.md) · [Ελληνικά](MANUAL.el.md) · [Español](MANUAL.es.md) · [Eesti](MANUAL.et.md) · [فارسی](MANUAL.fa.md) · [Suomi](MANUAL.fi.md) · [Français](MANUAL.fr.md) · [Gàidhlig](MANUAL.gd.md) · [עברית](MANUAL.he.md) · [हिन्दी](MANUAL.hi.md) · [Hrvatski](MANUAL.hr.md) · [Magyar](MANUAL.hu.md) · [Bahasa Indonesia](MANUAL.id.md) · [Italiano](MANUAL.it.md) · [日本語](MANUAL.ja.md) · [ქართული](MANUAL.ka.md) · [Қазақ тілі](MANUAL.kk.md) · [한국어](MANUAL.ko.md) · [Luganda](MANUAL.lg.md) · [Lietuvių](MANUAL.lt.md) · [Latviešu](MANUAL.lv.md) · [Bahasa Melayu](MANUAL.ms.md) · [Norsk bokmål](MANUAL.nb.md) · [Nederlands](MANUAL.nl.md) · [Norsk nynorsk](MANUAL.nn.md) · [Polski](MANUAL.pl.md) · **Português (Brasil)** · [Português (Portugal)](MANUAL.pt_PT.md) · [Română](MANUAL.ro.md) · [Русский](MANUAL.ru.md) · [Slovenčina](MANUAL.sk.md) · [Slovenščina](MANUAL.sl.md) · [Српски](MANUAL.sr.md) · [Svenska](MANUAL.sv.md) · [ไทย](MANUAL.th.md) · [Türkçe](MANUAL.tr.md) · [Українська](MANUAL.uk.md) · [Tiếng Việt](MANUAL.vi.md) · [简体中文](MANUAL.zh_CN.md) · [繁體中文](MANUAL.zh_TW.md)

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

O idioma do programa pode ser trocado a qualquer momento em *Exibir → Idioma*.

**Pesquisar pelo Explorador de Arquivos (Windows).** Em *Ferramentas → Configurações → Geral* marque
*Menu do Explorador*. Depois você pode clicar com o botão direito em qualquer pasta e escolher
*Pesquisar aqui com o RegexReplace Pro*.

**Atualizações.** O programa avisa quando sai uma nova versão: veja o [capítulo 14](#s14).

<a name="s2"></a>

## 2. A janela principal

![Janela principal](screenshots/main.png)

De cima para baixo:

| Parte | Para que serve |
|---|---|
| **Localizar** | O texto ou a expressão regular a procurar. |
| **Substituir** | O texto de substituição. Deixe vazio para apagar o que for encontrado. |
| **Na pasta** | A pasta onde pesquisar. Digite, escolha com *Procurar* ou arraste uma pasta do Explorador para cima dela. |
| **Arquivos** | Máscaras de arquivo: quais arquivos pesquisar, por exemplo `*.py;*.js`. Vazio significa todos os arquivos. |
| **Excluir** | Pastas a ignorar, por exemplo `.git;node_modules`. |
| Botões de opção | *Ignorar maiúsculas*, *Palavra inteira*, *Regex*, *Ponto = tudo*, *Subpastas*, *Arquivos compactados*, *Office*, *PDF* (veja o [capítulo 4](#s4)). |
| **Buscar**, **Substituir tudo**, **Substituir nos marcados** | Os três comandos principais. |
| Lista de resultados (esquerda) | Cada arquivo encontrado, com as linhas encontradas embaixo. |
| **Filtrar resultados** | Uma caixa acima da lista que esconde os resultados que não interessam. |
| Visualização (direita) | O arquivo selecionado, com números de linha e as ocorrências destacadas. |
| Barra de status (embaixo) | Progresso, tempo decorrido, número de arquivos e ocorrências, botão *Parar*. |

Ao lado dos campos há pequenos botões:

- **relógio**: as últimas entradas digitadas naquele campo;
- **estrela**: *Pesquisas salvas* ([capítulo 12](#s12));
- **.\*?**: *Ajuda para regex* ([capítulo 9](#s9));
- **A→B**: *Substituição múltipla* ([capítulo 10](#s10));
- **Filtros**: só arquivos de certa data ou tamanho ([capítulo 5](#s5)).

Você pode arrastar a linha entre os resultados e a visualização para mudar o tamanho. **F4** esconde ou mostra a
visualização (*Exibir → Painel de visualização*).

<a name="s3"></a>

## 3. A primeira pesquisa

1. Em **Localizar** digite a palavra a procurar, por exemplo `TODO`.
2. Em **Na pasta** escolha a pasta do seu projeto.
3. Em **Arquivos** digite `*.txt` (ou deixe vazio para pesquisar todos os arquivos).
4. Pressione **Enter** ou clique em **Buscar**.

Os resultados aparecem enquanto a pesquisa avança. **Esc** (ou *Parar*) a interrompe. Clique numa linha à
esquerda e a visualização à direita a mostra no seu arquivo; **F3** e **Shift+F3** vão para a ocorrência seguinte
e anterior.

*Buscar* nunca modifica nada: você pode pesquisar quantas vezes quiser sem risco.

<a name="s4"></a>

## 4. Opções de pesquisa

| Opção | Significado |
|---|---|
| **Ignorar maiúsculas** | `Nome`, `nome` e `NOME` são iguais. |
| **Palavra inteira** | Encontra `cat` mas não `category`. Só na pesquisa de texto simples; numa regex use `\b`. |
| **Regex** | *Localizar* é uma expressão regular (sintaxe Python) em vez de texto simples. |
| **Ponto = tudo** | Com *Regex*, o ponto `.` também corresponde a quebras de linha, então uma ocorrência pode ocupar várias linhas. |
| **Subpastas** | Pesquisa também nas pastas dentro da pasta escolhida. |
| **Arquivos compactados** | Pesquisa também dentro de `.zip`, `.tar`, `.tar.gz`, `.tgz` e `.tar.bz2`, e pode substituir dentro deles. |
| **Office** | Pesquisa também em documentos Word, Excel, PowerPoint e LibreOffice. **Só pesquisa.** |
| **PDF** | Pesquisa também em arquivos PDF. **Só pesquisa.** |

Os documentos *Office* e *PDF* são pesquisados mesmo que não estejam na máscara de arquivos, mas **nunca
são modificados**: as substituições os pulam, e o programa avisa.

<a name="s5"></a>

## 5. Escolher os arquivos

**Máscaras de arquivo** (*Arquivos*). Um ou mais padrões separados por `;`, aplicados ao nome do arquivo:

| Máscara | Arquivos pesquisados |
|---|---|
| *(vazio)* | todos os arquivos |
| `*.py` | arquivos Python |
| `*.html;*.css;*.js` | páginas web, estilos e scripts |
| `config.*` | `config.ini`, `config.json`, … |
| `report_??.txt` | `report_01.txt`, `report_AB.txt`, … (`?` é um caractere) |

**Excluir.** Nomes das pastas a ignorar, separados por `;`, com `*` e `?` permitidos. Por padrão são ignoradas
`.git`, `.hg`, `.svn`, `node_modules`, `__pycache__`, `.venv`, `venv`, `.idea` e `.vs`.

Botão **Filtros**:

- **Modificados nos últimos (dias)**: só arquivos recentes;
- **Tamanho mínimo / Tamanho máximo**: só arquivos de certo tamanho;
- **Ignorar o que o .gitignore exclui**: para programadores, segue os arquivos `.gitignore` do projeto.
- **O arquivo também contém / O arquivo não contém**: pesquisa somente nos arquivos que também contêm, ou que não contêm, outro texto; em arquivos compactados vale para cada arquivo contido.

Os filtros continuam ativos até você limpá-los (*Restaurar*). Enquanto excluem arquivos, o botão *Filtros*
fica destacado, para você saber sempre que estão ativos.

<a name="s6"></a>

## 6. Ler os resultados

Cada arquivo da lista mostra quantas ocorrências tem; abra-o para ver as linhas. O resumo acima da lista dá os
totais.

**A visualização** mostra o arquivo inteiro com números de linha, a codificação e o tipo de quebra de linha, e
cada ocorrência destacada. Quando *Substituir* está preenchido, uma caixa abaixo da visualização mostra a linha
selecionada antes (−) e depois (+) da mudança, para você conferir o resultado antes de mexer em qualquer arquivo.

**Filtrar resultados** (a caixa acima da lista, **Ctrl+Shift+F**). Enquanto você digita, ficam visíveis só os
arquivos e linhas que contêm aquele texto:

- olha o caminho do arquivo e o texto das linhas de resultado;
- não diferencia maiúsculas e minúsculas e toma o texto ao pé da letra (sem regex: `.py` significa ".py");
- quando o nome de um arquivo corresponde, todas as suas linhas continuam visíveis;
- o **×** da caixa, ou apagar o texto, mostra tudo de novo.

Exemplos: com milhares de resultados, digite `\test\` para ver só os arquivos das pastas *test*, ou `import` para
ver só as linhas que contêm "import".

> **Importante.** O filtro muda só **o que você vê**. Não muda o que é substituído: *Substituir tudo* substitui em
> todos os arquivos encontrados, e *Substituir nos marcados* em todos os arquivos marcados, inclusive os que o
> filtro esconde. Para deixar um arquivo de fora, desmarque-o e use *Substituir nos marcados*.

**Menu do botão direito** da lista: *Abrir no editor*, *Copiar linhas*, *Copiar caminho do arquivo*,
*Marcar a seleção*, *Desmarcar a seleção*, *Marcar tudo*, *Desmarcar tudo*, *Expandir tudo*,
*Recolher tudo*.

**Resultados muito grandes.** São listadas no máximo 300 linhas por arquivo e 100.000 linhas no total; além disso,
as ocorrências são só contadas (o resumo avisa). As substituições e os relatórios sempre incluem todas as
ocorrências.

<a name="s7"></a>

## 7. Substituir

Há duas maneiras:

- **Substituir tudo** (Ctrl+Shift+R): pesquisa de novo e substitui **em todos os arquivos encontrados**, marcados
  ou não.
- **Substituir nos marcados**: substitui só o que está marcado nos resultados. Cada arquivo e cada linha tem sua
  própria caixa: desmarque o que deve ficar como está. A **barra de espaço** marca ou desmarca as linhas
  selecionadas.

**Prévia da substituição.** Antes de gravar qualquer coisa, uma janela mostra as alterações um arquivo por vez. Ela é
usada por *Substituir tudo*, *Substituir nos marcados* e *Substituição múltipla*; *Substituir tudo* faz uma busca antes.
Em cada arquivo você vê cada linha como está agora (−, ocorrência em vermelho) e como ficará (+, substituição em
verde). O cabeçalho mostra o caminho, o número do arquivo sobre o total e quantos arquivos já estão confirmados; a
janela também informa se serão feitas cópias de segurança.

- **Substituir neste arquivo** (Enter): confirma este arquivo e mostra o próximo;
- **Pular este arquivo**: deixa este arquivo sem alteração;
- **Substituir em todos os arquivos restantes**: confirma este arquivo e todos os seguintes;
- **Cancelar**: não substitui nada. Se alguns arquivos já estiverem confirmados, o programa pergunta antes:
  *Substituir* (só esses arquivos), *Não substituir nada* ou *Cancelar* (voltar à visualização).

Nada é gravado até o final. Documentos *Office* e *PDF* não aparecem, porque nunca são modificados. Desmarque
*Mostrar esta prévia antes de cada substituição* para desativar a visualização, e reative-a em
*Ferramentas → Configurações → Geral → Prévia da substituição*. Com a visualização desativada, o programa só pede
uma confirmação e informa se serão feitas cópias de segurança.

Forma de trabalhar recomendada:

1. preencha *Localizar* e *Substituir* e clique em **Buscar**;
2. veja os resultados e a caixa antes/depois abaixo da visualização;
3. desmarque o que não deve mudar;
4. clique em **Substituir tudo** ou **Substituir nos marcados** e confira cada arquivo na janela de visualização.

Se você mudar *Localizar* ou as opções depois da pesquisa, *Substituir nos marcados* pede para pesquisar de novo,
assim nunca substitui algo diferente do que você marcou. Um arquivo alterado por outro programa depois da pesquisa
não é tocado.

Os arquivos são salvos na codificação original e com as quebras de linha originais (Windows ou Unix).

<a name="s8"></a>

## 8. Desfazer e cópias de backup

- **Desfazer** (Ctrl+Z, ou *Buscar → Desfazer a última substituição*) restaura os arquivos alterados pela última
  substituição.
- **Histórico de substituições** (Ctrl+Shift+Z): Os originais dos arquivos modificados pelas últimas substituições ficam guardados aqui: você pode restaurá-los mesmo depois de fechar o programa. Se alguns arquivos foram alterados depois, o programa avisa e você pode deixá-los como estão. O número de substituições guardadas é definido em *Ferramentas → Configurações → Geral → Histórico de substituições*.
- **Cópias de backup**: em *Ferramentas → Configurações → Geral → Pasta de backup* escolha uma pasta. Cada
  arquivo é copiado para lá, com sua estrutura de pastas, antes de ser modificado. Essas cópias continuam depois
  que o programa é fechado.

Para trabalhos importantes, defina uma pasta de backup ou use um sistema de controle de versão como o Git.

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
parênteses da sua expressão, em ordem. Exemplo: para transformar `31/12/2026` em `2026-12-31`:

- Localizar: `(\d{2})/(\d{2})/(\d{4})`
- Substituir: `\4-\3-\2`

`\n` na substituição é uma quebra de linha. Sem *Regex*, a substituição é usada exatamente como foi digitada.

| Substituir | |
|---|---|
| `\U` | daqui até \E: maiúsculas |
| `\L` | daqui até \E: minúsculas |
| `\E` | fim de \U ou \L |
| `\u` | próxima letra maiúscula |
| `\l` | próxima letra minúscula |
| `\i` | contador: 1, 2, 3… (recomeça em cada arquivo) |
| `\i{001}` | contador com zeros à esquerda: 001, 002 |
| `\i{10,5}` | contador a partir de 10, de 5 em 5 |

`\w+` → `\u\L\1`: `anna ROSSI` → `Anna Rossi`

**Ajuda para regex** (**F2** ou o botão *.\*?*). Explica sua expressão parte por parte, deixa você testá-la no seu
próprio texto e mostra o resultado da substituição antes de mexer em qualquer arquivo. À esquerda há padrões
prontos para endereços de e-mail, URLs, datas, números e mais.

![Assistente de regex](screenshots/regex-helper.png)

**Tutorial de expressões regulares** (**F1**, *Ajuda → Tutorial de expressões regulares*). Onze lições curtas, do básico às substituições
com grupos. Cada exemplo abre no assistente de regex com um clique.

<a name="s10"></a>

## 10. Substituição múltipla

Botão **A→B** (ou **Ctrl+M**): *Substituição múltipla*. Uma lista de pares procurar → substituir, aplicados juntos
numa só passada.

- Cada linha tem suas próprias opções *Regex*, *Ignorar maiúsculas* e *Palavra inteira*.
- Todas as linhas trabalham sobre o texto original, então `A→B` e `B→A` trocam de verdade duas palavras.
- Quando duas linhas encontram texto sobreposto, vence a que começa antes, depois a mais longa.
- Você pode colar linhas do Excel, ou importar e exportar a lista como CSV (*Importar*, *Exportar*).
- **Buscar** mostra o que mudaria; **Substituir tudo** aplica a lista.

Exemplo: traduzir três rótulos num site inteiro de uma vez:

| Localizar | Substituir |
|---|---|
| `Home` | `Início` |
| `Contact us` | `Contato` |
| `Search` | `Pesquisar` |

<a name="s11"></a>

## 11. Editar arquivos

- **Clique duplo numa linha de resultado**: o arquivo abre no seu editor naquela linha (o Notepad++ vai direto
  para ela). Escolha o editor em *Ferramentas → Configurações → Geral → Editor externo*; sem editor
  definido, é usado o editor de texto padrão.
- **Clique duplo na visualização** (ou *Editar aqui*): abre um editor rápido com 30 linhas em volta da linha
  clicada. **Ctrl+S** salva, **Esc** fecha. Mantém a codificação e as quebras de linha do arquivo, e não mexe no
  arquivo se outro programa o alterou nesse meio-tempo.

<a name="s12"></a>

## 12. Pesquisas salvas e histórico

**Pesquisas salvas** (botão estrela, **Ctrl+S** para salvar, **Ctrl+O** para abrir). Guardam texto procurado,
substituição, pasta, máscaras, opções e filtros com um nome à sua escolha. Abrir uma preenche os campos sem iniciar
a pesquisa, para você conferir antes.

**Histórico.** Cada campo lembra as últimas entradas (até 100). Clique no botão do relógio para vê-las, ou comece
a digitar para receber sugestões. Em *Ferramentas → Histórico* (**Ctrl+H**) você pode editá-las, reordená-las,
removê-las ou limpá-las.

<a name="s13"></a>

## 13. Exportar os resultados

*Arquivo → Exportar resultados* (**Ctrl+E**). O formato segue a extensão escolhida:

- **Excel** (`.xlsx`): ocorrências destacadas e com filtros, mais planilhas com os arquivos, as configurações da
  pesquisa e eventuais erros;
- **HTML**: uma única página para qualquer navegador, com caminhos clicáveis;
- **CSV**, **JSON** ou **texto**, para outros programas.

O relatório sempre contém todas as ocorrências, mesmo as além das 300 linhas por arquivo mostradas na lista.

<a name="s14"></a>

## 14. Configurações

*Ferramentas → Configurações* (**Ctrl+,**). Cada mudança vale na hora.

- **Geral**: *Editor externo*, *Pasta de backup*, *Histórico de substituições*, *Tema*, *Idioma*, *Cache de busca*,
  *Processos de busca*, *Menu do Explorador*, *Atualizações*.
- **Codificação**: os arquivos são lidos primeiro como UTF-8; se falhar, a codificação é detectada
  automaticamente, ou o programa tenta em ordem as codificações preferidas. Mude-as só se alguns arquivos
  mostrarem caracteres errados.
- **Histórico**: as listas das entradas anteriores de cada campo.

**Temas e idiomas.** *Exibir → Tema* oferece mais de 70 temas claros e escuros (passar o mouse mostra uma
prévia); *Exibir → Idioma* oferece 47 idiomas. Ambos podem seguir o Windows (*Igual ao Windows*).

**Atualizações.** Ao iniciar, no máximo uma vez por dia, o programa pergunta ao GitHub qual é a Release mais
recente; ele envia só o nome e a versão do programa, nenhum dado pessoal. Se a Release for mais nova, uma mensagem
oferece *Baixar* (abre a página da Release no navegador: nada é baixado ou instalado automaticamente),
*Pular esta versão* (sem mais avisos automáticos para essa versão) e *Mais tarde*.
*Ajuda → Verificar atualizações* verifica na hora e sempre informa o resultado. Em
*Ferramentas → Configurações → Geral → Atualizações*, *Verificar atualizações ao iniciar* liga ou desliga a
verificação automática, e *Verificar agora* verifica na hora.

**Passar para outro PC.** *Ferramentas → Exportar configurações* salva tudo (histórico, pesquisas salvas, opções) num
arquivo; *Ferramentas → Importar configurações* o carrega no outro PC.

**Onde ficam as configurações:** `%APPDATA%\RegexReplacePro` (Windows com instalador), ao lado do programa (versão
portátil), `~/.config/RegexReplacePro` (Linux), `~/Library/Application Support/RegexReplacePro` (macOS).
*Ferramentas → Abrir a pasta de configurações* abre a pasta.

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
| Enter (nos campos) / Ctrl+Enter | Buscar |
| Esc | Parar |
| F3 / Shift+F3 | Próxima correspondência / Correspondência anterior |
| Ctrl+F | Campo Localizar |
| Ctrl+Shift+F | Filtrar resultados |
| Ctrl+Shift+R | Substituir tudo |
| Ctrl+Z | Desfazer a última substituição |
| Ctrl+Shift+Z | Histórico de substituições |
| Ctrl+M | Substituição múltipla |
| Ctrl+S / Ctrl+O | Salvar esta pesquisa / Pesquisas salvas |
| Ctrl+E | Exportar resultados |
| Ctrl+H | Histórico |
| Ctrl+, | Configurações |
| F1 | Tutorial de expressões regulares |
| F2 | Ajuda para regex |
| F4 | Painel de visualização |
| Enter (Prévia da substituição) | Substituir neste arquivo |
| Barra de espaço | Marcar a seleção / Desmarcar a seleção |
| Ctrl+Q | Sair |

<a name="s17"></a>

## 17. Perguntas e problemas

**Um arquivo que eu esperava não está nos resultados.** Confira a máscara de arquivos, o campo *Excluir*, a
opção *Subpastas* e o botão *Filtros* (destacado quando ativo). Confira também se *Filtrar resultados*
está vazio.

**Os arquivos Word, Excel ou PDF não foram alterados.** Eles são só de pesquisa: o programa nunca os modifica.

**Caracteres estranhos na visualização.** O arquivo usa uma codificação incomum: defina-a em
*Ferramentas → Configurações → Codificação*.

**"Expressão inválida".** Com *Regex* ativo, caracteres como `( ) [ ] . * + ? \ |` têm um significado especial.
Para procurá-los literalmente, coloque `\` na frente (`\.` encontra um ponto) ou desative *Regex*.

**A primeira pesquisa é lenta.** Normalmente é o antivírus que verifica cada arquivo ao abri-lo. As pesquisas
seguintes na mesma pasta são muito mais rápidas graças ao cache de pesquisa.

**Substituí algo por engano.** Pressione **Ctrl+Z** (*Histórico de substituições*: Ctrl+Shift+Z), ou recupere os arquivos da pasta de backup.

**Saiu uma nova versão, mas o programa não avisa.** Confira se *Verificar atualizações ao iniciar* está ligado
(*Ferramentas → Configurações → Geral → Atualizações*), ou use *Ajuda → Verificar atualizações*. A verificação
precisa de acesso à internet para github.com.

**Relatar um problema ou uma ideia:** abra uma [issue](https://github.com/GualinoStefano/RegexReplacePro/issues)
no GitHub.

---

RegexReplace Pro é software livre (GNU GPL 3.0). Se ele for útil para você, pode apoiar o desenvolvimento com uma
[doação](https://www.paypal.com/donate/?hosted_button_id=5KCSPB4N2L8S6).
