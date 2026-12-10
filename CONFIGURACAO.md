# Configuração do md2pdf

Este guia mostra como chamar o `md2pdf` a partir de qualquer pasta do macOS e como disponibilizar o conversor para outras pessoas pelo GitLab. O programa é um script Python; a instalação abaixo cria um ambiente virtual para suas dependências e um comando `md2pdf` no `PATH`.

## Usar o comando em qualquer pasta do computador

### 1. Escolha um local permanente para o código

O comando global apontará para uma cópia local do projeto, que precisa continuar no mesmo lugar. Por exemplo, mantenha ou clone o repositório em:

```text
~/Developer/dataeng-backlog
```

Se o repositório estiver em outro local, use esse caminho no restante do guia. Não é necessário mover o projeto se você preferir manter o caminho atual.

### 2. Crie o ambiente Python e instale as dependências

No Terminal, entre na pasta do conversor e instale as dependências em um ambiente virtual:

```bash
cd ~/Developer/dataeng-backlog/md2pdf
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se o WeasyPrint reportar que falta uma biblioteca nativa, instale a dependência indicada pela mensagem de erro e consulte as instruções oficiais de instalação do WeasyPrint para macOS.

### 3. Crie um comando global

Crie uma pasta para comandos pessoais e um pequeno executável que encaminha os argumentos para o script:

```bash
mkdir -p "$HOME/.local/bin"
cat > "$HOME/.local/bin/md2pdf" <<'EOF'
#!/bin/sh
exec "$HOME/Developer/dataeng-backlog/md2pdf/.venv/bin/python" \
  "$HOME/Developer/dataeng-backlog/md2pdf/md_to_pdf.py" "$@"
EOF
chmod +x "$HOME/.local/bin/md2pdf"
```

Se o repositório estiver em outro lugar, troque `"$HOME/Developer/dataeng-backlog"` pelo caminho correto nas duas linhas do executável.

### 4. Inclua a pasta no `PATH`

O macOS usa zsh por padrão. Adicione a pasta de comandos ao `PATH`:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$HOME/.zshrc"
source "$HOME/.zshrc"
```

Se você usa Bash, coloque a mesma linha no `~/.bash_profile` e execute `source "$HOME/.bash_profile"`. Abra um novo Terminal se o comando ainda não for encontrado.

### 5. Teste a instalação

Confirme que o comando está disponível:

```bash
md2pdf --help
```

Agora ele pode ser executado de qualquer pasta, passando o caminho do Markdown:

```bash
md2pdf "$HOME/Developer/dataeng-backlog/md2pdf/exemplo.md"
```

Por padrão, o PDF é criado ao lado do arquivo Markdown. Para escolher outro caminho:

```bash
md2pdf "/caminho/com espaços/entrada.md" -o "$HOME/Desktop/saida.pdf"
```

As opções disponíveis incluem `--theme dark`, `--no-cover`, `--css`, `--subtitle`, `--meta`, `--cover-image`, `--logo` e `--page-background`. Consulte `md2pdf --help` ou o [README do conversor](./README.md).

### Atualizar o conversor

Atualize a cópia do repositório normalmente e, se o arquivo `requirements.txt` mudar, atualize também o ambiente virtual:

```bash
cd ~/Developer/dataeng-backlog
git pull
cd md2pdf
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Se mover o repositório para outra pasta, atualize os dois caminhos no executável `~/.local/bin/md2pdf`.

## Disponibilizar para outras pessoas pelo GitLab

O repositório atual também contém documentos de backlog. Por isso, **não altere a visibilidade desse repositório para público apenas para compartilhar o conversor**. A opção mais segura é criar um projeto GitLab separado contendo somente os arquivos necessários do `md2pdf`.

### 1. Defina quem deve acessar

- Para um grupo específico, mantenha o projeto como **Private** e adicione as pessoas ou o grupo em **Manage > Members** (o nome do menu pode variar conforme a versão do GitLab).
- Para pessoas autenticadas na instância, avalie **Internal**, se essa opção estiver habilitada pelos administradores.
- Para acesso público, selecione **Public** somente se as políticas da instância permitirem e depois de revisar o conteúdo, os arquivos e o histórico que serão publicados. Escolha e inclua uma licença apropriada; um projeto público sem licença não concede automaticamente permissão de reutilização.

As opções efetivamente disponíveis podem ser limitadas pelos administradores ou pelo grupo do GitLab.

### 2. Crie um projeto independente

No GitLab, crie um projeto em branco, por exemplo `md2pdf`. Escolha o grupo proprietário, a visibilidade e, se for inicializar o repositório por linha de comando, deixe desmarcada a opção de criar um README inicial.

Prepare uma pasta nova para o projeto. Copie para ela o script, `requirements.txt`, README, testes, temas e os assets de exemplo que deseja distribuir. Inclua este guia se ele também for útil aos usuários. Não copie o restante do repositório nem sua pasta `.git`; revise os arquivos e o histórico antes de publicar, especialmente se o projeto for público.

### 3. Envie os arquivos ao GitLab

Na pasta preparada, inicialize um repositório e use a URL SSH ou HTTPS apresentada pelo GitLab:

```bash
cd /caminho/para/md2pdf
git init
git add .
git commit -m "Publica conversor Markdown para PDF"
git branch -M main
git remote add origin git@gitlab.example.com:grupo/md2pdf.git
git push -u origin main
```

Substitua `git@gitlab.example.com:grupo/md2pdf.git` pela URL real do projeto. Para SSH, cada usuário precisa configurar uma chave SSH na própria conta GitLab; com HTTPS, use o método de autenticação aceito pela instância. Não coloque tokens ou senhas na URL nem nos arquivos do projeto.

### 4. Oriente os usuários

Compartilhe a URL do projeto e as instruções de instalação do README. Em uma máquina macOS ou Linux, o uso básico após clonar é:

```bash
git clone git@gitlab.example.com:grupo/md2pdf.git
cd md2pdf
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python md_to_pdf.py caminho/arquivo.md
```

Quem quiser usar `md2pdf` de qualquer pasta pode seguir a seção de comando global deste guia, adaptando os caminhos para a pasta onde clonou o projeto. No Windows, é possível usar o script via `python md_to_pdf.py ...`; a criação de um comando global depende do terminal escolhido, como PowerShell ou Git Bash.
