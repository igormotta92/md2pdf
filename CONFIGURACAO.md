# Configuração do md2pdf

Este guia mostra como instalar o comando `md2pdf` e usá-lo de qualquer pasta.
O projeto requer Python 3.11 ou superior e as dependências nativas do
WeasyPrint.

## Instalar com pipx

O [pipx](https://pipx.pypa.io/) instala o aplicativo em um ambiente virtual
isolado e disponibiliza o comando no `PATH`. No macOS, usando Homebrew:

```bash
brew install pipx
pipx ensurepath
```

Reabra o terminal se necessário. Em outros sistemas, consulte a
[instalação do pipx](https://pipx.pypa.io/stable/installation/).

Instale diretamente do GitHub:

```bash
pipx install git+https://github.com/igormotta92/md2pdf.git
```

Ou, para instalar a versão de uma cópia local:

```bash
cd /caminho/para/md2pdf
pipx install .
```

Se já existir um comando `md2pdf` instalado manualmente, verifique sua
origem com `which -a md2pdf` e resolva o conflito antes de instalar.
Confirme a instalação:

```bash
md2pdf --version
md2pdf --help
```

Execute de qualquer pasta, passando o caminho do Markdown:

```bash
md2pdf "/caminho/para/entrada.md"
```

Por padrão, o PDF é criado ao lado do arquivo Markdown. Para escolher outro caminho:

```bash
md2pdf "/caminho/com espaços/entrada.md" -o "$HOME/Desktop/saida.pdf"
```

As opções disponíveis incluem `--theme dark`, `--no-cover`, `--css`, `--subtitle`, `--meta`, `--cover-image`, `--logo` e `--page-background`. Consulte `md2pdf --help` ou o [README do conversor](./README.md).

### Dependências nativas

O pipx instala os pacotes Python, mas não as bibliotecas do sistema exigidas
pelo WeasyPrint, como o Pango. Siga as instruções oficiais para seu sistema:
[instalação do WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#installation).
Se houver erro de biblioteca ausente, consulte também a seção de resolução de
problemas dessa página.

### Atualizar ou remover

```bash
pipx upgrade md2pdf
pipx uninstall md2pdf
```

Se instalou de uma cópia local, atualize a cópia e use
`pipx install --force .` dentro dela para reinstalar.

## Disponibilizar para outras pessoas pelo Github

### 1. Oriente os usuários

Compartilhe a URL do projeto e as instruções de instalação do README. Em uma máquina macOS ou Linux, o uso básico após clonar é:

```bash
git clone git@gitlab.example.com:grupo/md2pdf.git
cd md2pdf
pipx install .
md2pdf caminho/arquivo.md
```

Consulte a seção de instalação acima para os pré-requisitos e alternativas.
