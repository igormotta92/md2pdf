# Temas customizados para PDF

Este diretório reúne três temas visuais inspirados em gradientes de marca e em paletas utilizadas pela Globo/centraldamarca:

- `gradiente-azul.css`
- `gradiente-vermelho.css`
- `gradiente-laranja.css`

## Uso

```bash
python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-azul.css \
  --subtitle "Documentação interna" \
  --meta "Tema azul" \
  -o md2pdf/exemplos/exemplo-gradiente-azul.pdf

python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-vermelho.css \
  --subtitle "Documentação interna" \
  --meta "Tema vermelho" \
  -o md2pdf/exemplos/exemplo-gradiente-vermelho.pdf

python3 md2pdf/md_to_pdf.py md2pdf/exemplo.md \
  --css md2pdf/thema/gradiente-laranja.css \
  --subtitle "Documentação interna" \
  --meta "Tema laranja" \
  -o md2pdf/exemplos/exemplo-gradiente-laranja.pdf
```

## Estilo geral

Os temas usam:

- gradiente de capa forte e elegante;
- contraste alto para texto e títulos;
- destaque em azul/vermelho/laranja para elementos importantes;
- fundo de página leve para manter legibilidade;
- bordas suaves e blocos de citação harmonizados com a paleta.

Esses temas foram pensados para preservar o padrão visual do PDF, ao mesmo tempo em que deixam o documento com aparência premium e alinhada à identidade da marca.
