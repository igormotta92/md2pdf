# Relatório de Exemplo: Conversor Markdown → PDF

Este documento demonstra os principais elementos suportados pelo conversor:
títulos, texto formatado, listas, tabelas, blocos de código, citações e imagens.

## Introdução

O objetivo deste script é transformar arquivos `.md` em documentos **PDF**
prontos para compartilhar, com uma aparência profissional e consistente.

> "A simplicidade é o último grau de sofisticação." — citação usada aqui
> apenas para testar o estilo de blockquote.

## Lista de recursos suportados

- Títulos (H1 a H4) com hierarquia visual
- **Negrito**, *itálico* e `código inline`
- Listas ordenadas e não ordenadas
- Tabelas com cabeçalho destacado
- Blocos de código com *syntax highlighting*
- Imagens locais e remotas, com legenda automática (via `alt`)
- Capa gerada automaticamente a partir do primeiro `H1`

## Exemplo de tabela

| Métrica         | Valor   | Status |
|-----------------|---------|--------|
| Cobertura       | 92%     | ✅ OK  |
| Tempo médio     | 1.4s    | ✅ OK  |
| Taxa de erro    | 0.3%    | ⚠️ Atenção |

## Exemplo de código

```python
def saudacao(nome: str) -> str:
    """Retorna uma saudação personalizada."""
    return f"Olá, {nome}! Bem-vindo ao conversor de Markdown."

print(saudacao("Time de Dados"))
```

## Exemplo de imagem

![Gráfico de exemplo mostrando uma série de valores ao longo de 4 pontos](grafico.png)

## Conclusão

Este script pode ser reutilizado para qualquer documento `.md`, bastando
executar:

```bash
python3 md_to_pdf.py exemplo.md --theme light --subtitle "Documentação interna" --meta "Gerado automaticamente"
```
