# Orientações para agentes

## Projeto

O md2pdf converte Markdown em PDF usando Python-Markdown, Pygments e
WeasyPrint. O código e as mensagens de ajuda ao usuário estão em português.
Mantenha compatibilidade com Python 3.11 ou superior.

## Estrutura e empacotamento

- `md_to_pdf.py` contém a conversão, os estilos padrão e o CLI com `argparse`.
- `pyproject.toml` define o pacote e o comando `md2pdf`, que aponta para
  `md_to_pdf:main`. Preserve também a execução direta do script.
- `requirements.txt` é a fonte das dependências do pacote; `__version__` em
  `md_to_pdf.py` é a fonte da versão e de `md2pdf --version`.
- Os temas CSS em `thema/` e os exemplos pertencem à cópia do repositório;
  não presuma que estejam disponíveis na instalação via pipx.
- Dependências nativas do WeasyPrint precisam ser documentadas separadamente
  das dependências Python.

## Comportamento a preservar

- Mantenha as opções e os padrões existentes do CLI, salvo solicitação
  explícita de mudança incompatível. Sem `-o`, o PDF é criado ao lado do
  Markdown, com o mesmo nome.
- Preserve os temas `light` e `dark`, a capa opcional e as opções de CSS,
  subtítulo, metadados, imagem de capa, logo e fundo.
- Resolva imagens do conteúdo, da capa, do logo e do fundo relativas ao
  diretório do Markdown, mantendo o suporte existente a caminhos locais, URLs
  e data URIs.
- Preserve a renderização de tabelas, código, imagens e links, inclusive a
  continuidade de tabelas em várias páginas.

## Alterações e validação

- Faça mudanças pontuais, seguindo os padrões existentes e sem adicionar
  dependências desnecessárias. Atualize `README.md` e `CONFIGURACAO.md` quando
  o uso, a instalação ou os requisitos mudarem.
- Adicione testes focados para comportamentos novos ou corrigidos, usando
  `unittest` e arquivos temporários, conforme `test_md_to_pdf.py`.
- Com as dependências instaladas, execute na raiz:

  ```bash
  python -m unittest -v test_md_to_pdf
  ```

- Para alterações no empacotamento ou no CLI, valide também a instalação
  isolada, `md2pdf --help`, `md2pdf --version` e uma conversão real.
- Respeite `.gitignore`: não inclua ambientes virtuais, caches ou PDFs
  gerados por uso normal. Os PDFs em `exemplos/` são exemplos do projeto.
- Não sobrescreva alterações existentes nem publique, faça commit ou altere o
  histórico sem solicitação do usuário.
