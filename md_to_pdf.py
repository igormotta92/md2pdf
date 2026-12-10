#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
md_to_pdf.py
============
Converte um arquivo Markdown (.md) em um PDF bem formatado (tipografia,
tabelas, blocos de código com highlight, blockquotes, imagens, links,
capa opcional, cabeçalho/rodapé com numeração de página).

Requisitos:
    pip install markdown pygments weasyprint

Uso básico:
    python3 md_to_pdf.py entrada.md
    python3 md_to_pdf.py entrada.md -o saida.pdf
    python3 md_to_pdf.py entrada.md --css meu_estilo.css
    python3 md_to_pdf.py entrada.md --no-cover
    python3 md_to_pdf.py entrada.md --theme dark

As imagens referenciadas no Markdown (locais ou remotas via URL) são
resolvidas automaticamente a partir da pasta onde o .md está localizado.
"""

import argparse
import html
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import markdown
from markdown.extensions.toc import slugify
from weasyprint import HTML, CSS

__version__ = "0.1.0"


# --------------------------------------------------------------------------- #
# Temas de cores (podem ser trocados via --theme ou customizados no CSS extra)
# --------------------------------------------------------------------------- #
THEMES = {
    "light": {
        "bg": "#ffffff",
        "text": "#22242a",
        "heading": "#12213d",
        "accent": "#2456c9",
        "muted": "#5a6270",
        "code_bg": "#f4f5f7",
        "code_border": "#e1e3e8",
        "table_header_bg": "#12213d",
        "table_header_text": "#ffffff",
        "table_stripe": "#f6f7fb",
        "border": "#dfe2e8",
        "blockquote_bg": "#f2f5fc",
    },
    "dark": {
        "bg": "#1b1d23",
        "text": "#e5e7eb",
        "heading": "#ffffff",
        "accent": "#6ea8fe",
        "muted": "#a3a9b6",
        "code_bg": "#25272e",
        "code_border": "#33363f",
        "table_header_bg": "#2b2e37",
        "table_header_text": "#ffffff",
        "table_stripe": "#22242b",
        "border": "#33363f",
        "blockquote_bg": "#242731",
    },
}


def build_css(theme_name: str, pygments_css: str, page_background: str = "") -> str:
    t = THEMES.get(theme_name, THEMES["light"])
    page_background_css = ""
    page_background_rule = f"background: {t['bg']};"
    if page_background:
        page_background_rule = f"""
        background-color: {t['bg']};
        background-image: url(\"{page_background}\");
        background-repeat: no-repeat;
        background-position: center center;
        background-size: cover;
        background-attachment: fixed;
        """
    return f"""
    @page {{
        size: A4;
        margin: 2.4cm 2.1cm 2.6cm 2.1cm;
        {page_background_rule}
        @bottom-center {{
            content: counter(page) " / " counter(pages);
            font-family: 'Helvetica', 'Arial', sans-serif;
            font-size: 8.5pt;
            color: {t['muted']};
        }}
    }}

    @page cover {{
        margin: 0;
        @bottom-center {{ content: ""; }}
    }}

    @page content {{
        size: A4;
        margin: 2.4cm 2.1cm 2.6cm 2.1cm;
    }}

    * {{ box-sizing: border-box; }}

    body {{
        background: transparent;
        margin: 0;
        color: {t['text']};
        font-family: 'Helvetica', 'Arial', sans-serif;
        font-size: 10.6pt;
        line-height: 1.6;
    }}

    /* ---------- Capa ---------- */
    .cover-page {{
        page: cover;
        page-break-after: always;
        position: relative;
        overflow: hidden;
        height: 100vh;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: flex-start;
        color: #ffffff;
        padding: 4cm 2.4cm;
    }}
    .cover-page.no-cover-image {{
        background: linear-gradient(160deg, {t['heading']} 0%, {t['accent']} 100%);
    }}
    .cover-page.has-cover-image {{
        background: {t['bg']};
    }}
    .cover-page .cover-image,
    .cover-page .cover-content {{
        position: absolute;
        inset: 0;
        width: 100%;
        height: 100%;
    }}
    .cover-page .cover-image {{
        object-fit: contain;
        z-index: 0;
    }}
    .cover-page .cover-content {{
        position: relative;
        z-index: 1;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: flex-start;
        width: 100%;
        height: 100%;
        padding: 4cm 2.4cm;
    }}
    .cover-page.has-cover-image .cover-content > * {{
        text-shadow: 0 1pt 3pt rgba(0, 0, 0, 0.8);
    }}
    .cover-page .cover-kicker {{
        font-size: 11pt;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        opacity: 0.75;
        margin-bottom: 0.8cm;
    }}
    .cover-page .cover-title {{
        font-size: 30pt;
        font-weight: 700;
        line-height: 1.25;
        margin: 0 0 0.6cm 0;
    }}
    .cover-page .cover-subtitle {{
        font-size: 13pt;
        font-weight: 400;
        opacity: 0.9;
        max-width: 14cm;
    }}
    .cover-page .cover-meta {{
        margin-top: 2cm;
        font-size: 9.5pt;
        opacity: 0.75;
    }}

    /* ---------- Logo nas páginas de conteúdo ---------- */
    .content {{ page: content; }}
    .page-logo {{
        position: fixed;
        z-index: 10;
        width: 1.15cm;
        height: 1.15cm;
        object-fit: contain;
    }}
    .page-logo.top-left {{ top: -1.75cm; left: -1.5cm; }}
    .page-logo.top-right {{ top: -1.75cm; right: -1.5cm; }}
    .page-logo.bottom-left {{ bottom: -1.95cm; left: -1.5cm; }}
    .page-logo.bottom-right {{ bottom: -1.95cm; right: -1.5cm; }}

    /* ---------- Headings ---------- */
    h1, h2, h3, h4, h5, h6 {{
        color: {t['heading']};
        font-weight: 700;
        line-height: 1.3;
        break-after: avoid;
    }}
    h1 {{
        font-size: 19pt;
        border-bottom: 2.5pt solid {t['accent']};
        padding-bottom: 0.25cm;
        margin: 0 0 0.5cm 0;
        break-before: page;
    }}
    body > h1:first-of-type {{ break-before: avoid; }}
    h2 {{
        font-size: 14.5pt;
        margin: 0.9cm 0 0.35cm 0;
        border-left: 4pt solid {t['accent']};
        padding-left: 0.25cm;
    }}
    h3 {{
        font-size: 12.2pt;
        color: {t['accent']};
        margin: 0.7cm 0 0.25cm 0;
    }}
    h4 {{
        font-size: 11pt;
        margin: 0.55cm 0 0.2cm 0;
        color: {t['muted']};
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }}

    p {{ margin: 0 0 0.35cm 0; text-align: justify; orphans: 3; widows: 3; }}

    a {{ color: {t['accent']}; text-decoration: none; }}

    strong {{ color: {t['heading']}; }}

    ul, ol {{ margin: 0 0 0.4cm 0; padding-left: 0.6cm; }}
    li {{ margin-bottom: 0.12cm; }}
    li > ul, li > ol {{ margin-top: 0.12cm; }}

    hr {{
        border: none;
        border-top: 1pt solid {t['border']};
        margin: 0.7cm 0;
    }}

    /* ---------- Blockquote ---------- */
    blockquote {{
        margin: 0.4cm 0;
        padding: 0.3cm 0.5cm;
        background: {t['blockquote_bg']};
        border-left: 4pt solid {t['accent']};
        color: {t['muted']};
        border-radius: 3pt;
    }}
    blockquote p:last-child {{ margin-bottom: 0; }}

    /* ---------- Código ---------- */
    code {{
        font-family: 'Courier New', monospace;
        font-size: 9pt;
        background: {t['code_bg']};
        padding: 0.03cm 0.12cm;
        border-radius: 3pt;
        color: {t['heading']};
    }}
    pre {{
        background: {t['code_bg']};
        border: 0.75pt solid {t['code_border']};
        border-radius: 5pt;
        padding: 0.35cm 0.4cm;
        margin: 0.35cm 0 0.5cm 0;
        overflow: hidden;
        break-inside: avoid;
    }}
    pre code {{
        background: none;
        padding: 0;
        font-size: 8.5pt;
        line-height: 1.5;
        color: {t['text']};
        white-space: pre-wrap;
        word-wrap: break-word;
    }}

    /* ---------- Tabelas ---------- */
    table {{
        width: 100%;
        table-layout: fixed;
        border-collapse: collapse;
        margin: 0.35cm 0 0.55cm 0;
        font-size: 9.6pt;
        break-inside: auto;
    }}
    thead {{ display: table-header-group; }}
    tr {{ break-inside: avoid; }}
    th, td, th code, td code {{
        overflow-wrap: break-word;
    }}
    th {{
        background: {t['table_header_bg']};
        color: {t['table_header_text']};
        text-align: left;
        padding: 0.22cm 0.3cm;
        font-weight: 700;
    }}
    td {{
        padding: 0.2cm 0.3cm;
        border-bottom: 0.5pt solid {t['border']};
    }}
    tbody tr:nth-child(even) {{ background: {t['table_stripe']}; }}

    /* ---------- Imagens ---------- */
    .img-wrap {{
        margin: 0.4cm 0 0.55cm 0;
        text-align: center;
        break-inside: avoid;
    }}
    .img-wrap img {{
        max-width: 100%;
        max-height: 11cm;
        border-radius: 4pt;
        border: 0.75pt solid {t['border']};
    }}
    .img-wrap .caption {{
        margin-top: 0.15cm;
        font-size: 8.6pt;
        color: {t['muted']};
        font-style: italic;
    }}

    /* ---------- Rodapé de nota / admonition (se usado) ---------- */
    .footnote, .footnotes {{
        font-size: 8.6pt;
        color: {t['muted']};
    }}

    {pygments_css}
    """


def wrap_images_with_caption(html: str) -> str:
    """Envolve cada <img> em um <div class="img-wrap"> e usa o alt text como legenda."""

    def _replace(match):
        img_tag = match.group(0)
        alt_match = re.search(r'alt="([^"]*)"', img_tag)
        caption = alt_match.group(1) if alt_match and alt_match.group(1) else ""
        caption_html = f'<div class="caption">{caption}</div>' if caption else ""
        return f'<div class="img-wrap">{img_tag}{caption_html}</div>'

    return re.sub(r"<img[^>]*>", _replace, html)


def normalize_internal_anchor_links(html: str) -> str:
    """Normaliza links internos conforme os IDs gerados pela extensão toc."""

    def _replace(match):
        anchor = unquote(match.group(2))
        return f'{match.group(1)}#{slugify(anchor, "-", False)}{match.group(3)}'

    return re.sub(r'(href=["\'])#([^"\']+)(["\'])', _replace, html)


def resolve_asset_src(asset_path: str, base_dir: Path) -> str:
    """Aceita caminho local, URL remota ou data URI para imagens."""
    if not asset_path:
        return ""
    if asset_path.startswith(("http://", "https://", "data:")):
        return asset_path
    path = Path(asset_path).expanduser()
    if not path.is_absolute():
        path = base_dir / path
    return path.resolve().as_uri()


def build_cover_html(title: str, subtitle: str, meta: str, cover_image: str = "") -> str:
    if not title:
        return ""
    cover_class = "has-cover-image" if cover_image else "no-cover-image"
    image_html = (
        f'<img class="cover-image" src="{html.escape(cover_image, quote=True)}" alt="">'
        if cover_image
        else ""
    )
    subtitle_html = f'<div class="cover-subtitle">{subtitle}</div>' if subtitle else ""
    meta_html = f'<div class="cover-meta">{html.escape(meta)}</div>' if meta else ""
    return f"""
    <div class="cover-page {cover_class}">
        {image_html}
        <div class="cover-content">
            <div class="cover-kicker">Documento</div>
            <div class="cover-title">{title}</div>
            {subtitle_html}
            {meta_html}
        </div>
    </div>
    """


def build_page_logo_html(logo_src: str, logo_position: str) -> str:
    if not logo_src:
        return ""
    positions = ["top-left", "top-right", "bottom-left", "bottom-right"]
    selected = positions if logo_position == "all" else [logo_position]
    image = html.escape(logo_src, quote=True)
    return "\n".join(
        f'<img class="page-logo {position}" src="{image}" alt="">'
        for position in selected
    )


def extract_title_and_strip(md_html: str, strip_from_body: bool):
    """Extrai o primeiro <h1> como título de capa (opcional).

    Se strip_from_body=True, remove esse H1 do corpo do documento para
    evitar repetir o mesmo título logo abaixo da capa.
    """
    m = re.search(r"<h1[^>]*>(.*?)</h1>", md_html, re.DOTALL)
    if not m:
        return None, md_html
    title = re.sub(r"<[^>]+>", "", m.group(1)).strip()
    if strip_from_body:
        md_html = md_html[: m.start()] + md_html[m.end():]
    return title, md_html


def convert(
    md_path: str,
    output_path: str,
    theme: str = "light",
    use_cover: bool = True,
    extra_css_path: str | None = None,
    subtitle: str = "",
    meta: str = "",
    cover_image: str = "",
    logo: str = "",
    logo_position: str = "top-right",
    page_background: str = "",
):
    md_path = Path(md_path).resolve()
    if not md_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {md_path}")

    base_dir = md_path.parent
    valid_logo_positions = {"top-left", "top-right", "bottom-left", "bottom-right", "all"}
    if logo_position not in valid_logo_positions:
        raise ValueError(
            f"Posição de logo inválida: {logo_position}. "
            f"Use uma destas opções: {', '.join(sorted(valid_logo_positions))}"
        )
    md_text = md_path.read_text(encoding="utf-8")

    md = markdown.Markdown(
        extensions=[
            "extra",            # tabelas, footnotes, abreviações, etc.
            "sane_lists",
            "toc",
            "admonition",
            "codehilite",
            "nl2br",
        ],
        extension_configs={
            "codehilite": {
                "guess_lang": False,
                "css_class": "codehilite",
                "noclasses": False,
            }
        },
    )
    body_html = md.convert(md_text)
    body_html = normalize_internal_anchor_links(body_html)
    body_html = wrap_images_with_caption(body_html)

    title_for_cover, body_html = extract_title_and_strip(body_html, strip_from_body=use_cover)

    from pygments.formatters import HtmlFormatter
    pygments_css = HtmlFormatter(style="friendly" if theme == "light" else "monokai").get_style_defs(".codehilite")

    css_text = build_css(
        theme,
        pygments_css,
        page_background=resolve_asset_src(page_background, base_dir),
    )

    cover_html = ""
    if use_cover and title_for_cover:
        cover_html = build_cover_html(
            title_for_cover,
            subtitle,
            meta,
            resolve_asset_src(cover_image, base_dir),
        )

    logo_html = build_page_logo_html(resolve_asset_src(logo, base_dir), logo_position)

    full_html = f"""
    <!DOCTYPE html>
    <html lang="pt-br">
    <head><meta charset="utf-8"><title>{title_for_cover or md_path.stem}</title></head>
    <body>
        {cover_html}
        <div class="content">
            {logo_html}
            {body_html}
        </div>
    </body>
    </html>
    """

    stylesheets = [CSS(string=css_text)]
    if extra_css_path:
        stylesheets.append(CSS(filename=extra_css_path))

    # base_url permite que <img src="pasta/imagem.png"> e imagens relativas
    # sejam resolvidas a partir da pasta do markdown de origem.
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    HTML(string=full_html, base_url=str(base_dir)).write_pdf(
        output_path, stylesheets=stylesheets
    )
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Converte um arquivo Markdown em PDF estilizado.")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("input", help="Caminho do arquivo .md de entrada")
    parser.add_argument("-o", "--output", help="Caminho do PDF de saída (default: mesmo nome do .md)")
    parser.add_argument("--theme", choices=["light", "dark"], default="light", help="Tema visual do PDF")
    parser.add_argument("--no-cover", action="store_true", help="Não gerar página de capa a partir do primeiro H1")
    parser.add_argument("--css", dest="extra_css", default=None, help="Arquivo CSS extra para sobrepor estilos")
    parser.add_argument("--subtitle", default="", help="Subtítulo exibido na capa (opcional)")
    parser.add_argument("--meta", default="", help="Texto pequeno na capa, ex: autor/data (opcional)")
    parser.add_argument(
        "--cover-image",
        default="",
        help="Imagem da capa: caminho local, URL ou data URI (opcional)",
    )
    parser.add_argument(
        "--logo",
        default="",
        help="Logo repetido nas páginas após a capa: caminho local, URL ou data URI",
    )
    parser.add_argument(
        "--logo-position",
        choices=["top-left", "top-right", "bottom-left", "bottom-right", "all"],
        default="top-right",
        help="Canto do logo nas páginas de conteúdo (padrão: top-right)",
    )
    parser.add_argument(
        "--page-background",
        default="",
        help="Imagem de plano de fundo para todas as páginas do PDF (caminho local, URL ou data URI)",
    )
    args = parser.parse_args()

    output = args.output or str(Path(args.input).with_suffix(".pdf"))

    result = convert(
        args.input,
        output,
        theme=args.theme,
        use_cover=not args.no_cover,
        extra_css_path=args.extra_css,
        subtitle=args.subtitle,
        meta=args.meta,
        cover_image=args.cover_image,
        logo=args.logo,
        logo_position=args.logo_position,
        page_background=args.page_background,
    )
    print(f"PDF gerado com sucesso em: {result}")


if __name__ == "__main__":
    sys.exit(main())
