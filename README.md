# Conversor Markdown → PDF (estilizado)

Script Python (`md_to_pdf.py`) que converte qualquer arquivo `.md` em um PDF
bem formatado: capa automática, tipografia cuidada, tabelas, blocos de
código com syntax highlighting, blockquotes, listas, links e **imagens**
(locais ou remotas).

Usa `markdown` (parser) + `weasyprint` (renderização HTML/CSS → PDF), então
toda a estilização é feita em CSS dentro do próprio script — fácil de
customizar.

## Instalação

Requer Python 3.11 ou superior e as dependências nativas do WeasyPrint.
O [pipx](https://pipx.pypa.io/) instala o comando em um ambiente isolado.
No macOS, instale o pipx com Homebrew:

```bash
brew install pipx
pipx ensurepath
```

Reabra o terminal se necessário. Em outros sistemas, consulte a
[instalação do pipx](https://pipx.pypa.io/stable/installation/).
Para instalar uma versão estável, prefira usar uma tag de versão em vez da
branch padrão (`main` ou `master`). Assim, a instalação fica vinculada a uma
versão específica. Substitua `v1.2.3` por uma tag publicada no repositório:

```bash
pipx install "git+https://github.com/igormotta92/md2pdf.git@v1.2.3"
md2pdf --version
md2pdf --help
```

Para instalar a versão mais recente da branch padrão (que pode incluir
alterações ainda não publicadas), use:

```bash
pipx install git+https://github.com/igormotta92/md2pdf.git
```

Para instalar a partir de uma cópia local:

```bash
cd /caminho/para/md2pdf
pipx install .
md2pdf --version
md2pdf --help
```

Se já existir um comando `md2pdf` instalado manualmente, verifique sua origem
com `which -a md2pdf` e resolva o conflito antes de instalar.

### Dependências nativas

O pipx instala os pacotes Python, mas não as bibliotecas do sistema exigidas
pelo WeasyPrint, como o Pango. Consulte as
[instruções de instalação do WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation)
para seu sistema e, em caso de erro, a seção de resolução de problemas.

### Atualizar ou remover

```bash
pipx upgrade md2pdf
pipx uninstall md2pdf
```

Se instalou de uma cópia local, atualize a cópia e execute
`pipx install --force .` dentro dela para reinstalar.

## Uso básico

```bash
md2pdf entrada.md
md2pdf entrada.md --subtitle "Passagem de bastão"
```

Também é possível executar o script diretamente em um ambiente com as
dependências instaladas:

```bash
python3 md_to_pdf.py entrada.md
```

Gera `entrada.pdf` na mesma pasta.

## Opções

```bash
python3 md_to_pdf.py entrada.md -o saida.pdf        # nome/caminho de saída
python3 md_to_pdf.py entrada.md --theme dark         # tema escuro
python3 md_to_pdf.py entrada.md --no-cover           # sem página de capa
python3 md_to_pdf.py entrada.md --css extra.css      # CSS adicional/override
python3 md_to_pdf.py entrada.md --subtitle "Relatório Q3" --meta "Equipe de Dados · Julho/2026"
python3 md_to_pdf.py entrada.md --cover-image capa.jpg --logo logo.png --logo-position all
python3 md_to_pdf.py entrada.md --page-background "caminho/para/fundo.png"
```

Para testar com os assets incluidos neste diretorio:

```bash
python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --cover-image capa-exemplo.svg \
  --logo logo-exemplo.svg \
  --logo-position all \
  -o md2pdf/exemplo-com-capa-e-logo.pdf
```

- **Capa automática:** se o Markdown começar com um `# Título`, esse título
  vira a capa do PDF (com gradiente colorido) e não se repete no corpo do
  texto. Use `--subtitle` e `--meta` para complementar a capa. Use
  `--no-cover` para desativar e manter o `H1` normalmente no corpo.
- **Temas:** `light` (padrão) ou `dark`. Para uma paleta própria, edite o
  dicionário `THEMES` no topo do script ou passe um `--css` extra.
- **Imagens:** referencie normalmente em Markdown:
  ```markdown
  ![Legenda da imagem](caminho/imagem.png)
  ![Legenda](https://exemplo.com/imagem.jpg)
  ```
  Caminhos relativos são resolvidos a partir da pasta onde o `.md` está
  salvo. O texto do `alt` vira uma legenda automática abaixo da imagem.
- **Imagem da capa:** use `--cover-image` com um caminho local, URL ou data
  URI. A imagem é exibida inteira, preservando sua proporção, e o título e o
  subtítulo continuam sendo inseridos pelo conversor sobre a imagem. O
  gradiente azul só é usado quando nenhuma imagem de capa é informada.
- **Logo nas páginas:** use `--logo` para repetir uma imagem nas páginas após
  a capa. Escolha `--logo-position top-left`, `top-right`, `bottom-left`,
  `bottom-right` ou `all`. O logo fica na área de margem, fora do conteúdo.
- **Fundo das páginas:** use `--page-background` para aplicar uma imagem como
  plano de fundo em todas as páginas do PDF. O arquivo pode ser local, URL ou
  data URI.
- **Assets de teste:** `capa-exemplo.svg` demonstra uma imagem em retrato,
  sem texto próprio e na proporção da página A4. `logo-exemplo.svg` demonstra
  um logo compacto e transparente para os cantos das páginas.

## Exemplo incluso

Este pacote já traz um exemplo pronto para testar:

```bash
python3 md_to_pdf.py exemplo.md --subtitle "Documentação interna" --meta "Gerado automaticamente"
```

`exemplo.md` demonstra títulos, listas, tabela, bloco de código Python com
highlight, blockquote e uma imagem (`grafico.png`) com legenda.

## Temas customizados

Há temas prontos no diretório `md2pdf/thema` para uso direto com `--css`.
Esses arquivos são disponibilizados na cópia do repositório, não na instalação
do comando pelo pipx.

### Tema azul

```bash
python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-azul.css \
  --subtitle "Documentação interna" \
  --meta "Tema azul" \
  -o md2pdf/thema/exemplo-gradiente-azul.pdf
```

### Tema vermelho

```bash
python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-vermelho.css \
  --subtitle "Documentação interna" \
  # --meta "Tema vermelho" \
  -o md2pdf/thema/exemplo-gradiente-vermelho.pdf
```

### Tema laranja

```bash
python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-laranja.css \
  --subtitle "Documentação interna" \
  --meta "Tema laranja" \
  -o md2pdf/thema/exemplo-gradiente-laranja.pdf
```

Esses arquivos usam gradientes inspirados em paletas de marca e deixam a capa e os destaques alinhados com cada identidade visual.

## O que é suportado (via extensões do `python-markdown`)

- `extra`: tabelas, notas de rodapé, abreviações, `def_list`, etc.
- `sane_lists`, `nl2br`
- `toc` (permite gerar sumário se você inserir `[TOC]` no Markdown)
- `admonition` (blocos de aviso tipo `!!! note`)
- `codehilite` (highlight de código via Pygments — detecta a linguagem
  informada após `` no bloco de código, ex: ` ``python `)

## Personalizando o estilo

Toda a aparência vem da função `build_css()` dentro de `md_to_pdf.py`
(cores, espaçamentos, fontes, bordas, tabela, capa, rodapé com numeração de
página). Para um ajuste rápido sem mexer no script, use `--css meu.css`:
esse arquivo é aplicado por cima do CSS padrão e pode sobrescrever qualquer
regra (ex: trocar a cor de destaque, fonte, etc.).

## Limitações conhecidas

- Tabelas são distribuídas pela largura da página e podem continuar em outras
  páginas, com o cabeçalho repetido. Identificadores longos quebram dentro das
  células; tabelas com muitas colunas podem exigir orientação ou formatação
  específica em um CSS adicional.
- Fontes usadas são as padrões do sistema (Helvetica/Arial, Courier). Para
  usar fontes customizadas (ex: Google Fonts baixadas localmente), adicione
  `@font-face` no CSS extra apontando para arquivos `.ttf`/`.otf` locais
  (evite depender de internet no momento da geração do PDF).
- Markdown com HTML embutido é repassado como está (o parser `python-markdown`
  permite HTML inline).

## Contribuindo

Correções, melhorias e sugestões são bem-vindas. Para contribuir com código:

1. Faça um fork do repositório no GitHub e clone sua cópia, substituindo
   `SEU-USUARIO` pelo seu nome de usuário:

   ```bash
   git clone https://github.com/SEU-USUARIO/md2pdf.git
   cd md2pdf
   git switch main
   git switch -c minha-contribuicao
   ```

2. Crie um ambiente virtual e instale o projeto para desenvolvimento:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   python -m pip install -e .
   ```

   No Windows, ative o ambiente com `.venv\Scripts\activate` no Prompt de
   Comando ou `.venv\Scripts\Activate.ps1` no PowerShell. Consulte
   [Dependências nativas](#dependências-nativas) se o WeasyPrint precisar de
   bibliotecas do sistema.

3. Faça as alterações, adicione testes para o comportamento novo ou corrigido
   e execute os testes na raiz do projeto:

   ```bash
   python -m unittest -v test_md_to_pdf
   ```

4. Revise e registre as alterações em um commit, envie sua branch para o fork
   e abra um pull request para `main` no repositório original:

   ```bash
   git push -u origin minha-contribuicao
   ```

Descreva no pull request o que mudou e como a alteração foi testada. O
mantenedor poderá solicitar ajustes antes de integrar a contribuição.
