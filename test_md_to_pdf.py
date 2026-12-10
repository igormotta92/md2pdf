import tempfile
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from weasyprint import HTML

import md_to_pdf


ROOT = Path(__file__).resolve().parent


def boxes(root):
    yield root
    for child in getattr(root, "children", ()):
        yield from boxes(child)


class CliTests(unittest.TestCase):
    def test_version_without_input(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "md_to_pdf.py"), "--version"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout.strip().split()[-1], md_to_pdf.__version__)


class TableLayoutTests(unittest.TestCase):
    def test_long_tables_fit_and_flow_across_pages(self):
        long_table = "projeto.dataset." + "tabela_identificador_" * 5
        long_column = "column_" + "segmento_" * 12
        rows = "\n".join(
            f"| `{long_table}` | `{long_column}{i}` | Descrição da linha {i}. |"
            for i in range(60)
        )
        markdown = (
            "# Relatório\n\n## Dados\n\n"
            "| Tabela | Coluna | Descrição |\n|---|---|---|\n"
            f"{rows}\n\n## Fim\n\nTexto final.\n"
        )

        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "report.md"
            output = Path(directory) / "report.pdf"
            source.write_text(markdown, encoding="utf-8")
            documents = []

            def render_and_write(html, target, stylesheets):
                document = html.render(stylesheets=stylesheets)
                documents.append(document)
                document.write_pdf(target)

            with patch.object(HTML, "write_pdf", render_and_write):
                md_to_pdf.convert(
                    str(source),
                    str(output),
                    extra_css_path=str(ROOT / "thema" / "gradiente-vermelho.css"),
                )
            self.assertTrue(output.read_bytes().startswith(b"%PDF"))
            document = documents[0]

        pages_with_table = []
        all_text = []
        rendered_cells = []
        for page_number, page in enumerate(document.pages, start=1):
            page_boxes = list(boxes(page._page_box))
            texts = [box.text for box in page_boxes if type(box).__name__ == "TextBox"]
            all_text.extend(texts)
            table_boxes = [box for box in page_boxes if type(box).__name__ == "TableBox"]
            if table_boxes:
                pages_with_table.append(page_number)
                self.assertIn("Tabela", texts)
                self.assertIn("Coluna", texts)
            if "Dados" in texts:
                self.assertTrue(table_boxes, "Título separado do início da tabela")
            for table in table_boxes:
                self.assertLessEqual(table.width, page._page_box.width + 1)
            for cell in (box for box in page_boxes if type(box).__name__ == "TableCellBox"):
                right_edge = cell.position_x + cell.width + cell.padding_left + cell.padding_right
                cell_text = [box for box in boxes(cell) if type(box).__name__ == "TextBox"]
                rendered_cells.append("".join(box.text for box in cell_text))
                for text in cell_text:
                    self.assertLessEqual(text.position_x + text.width, right_edge + 1)

        self.assertGreater(len(pages_with_table), 1)
        rendered = " ".join(all_text)
        self.assertIn(long_table, rendered_cells)
        for i in range(60):
            self.assertIn(f"Descrição da linha {i}.", rendered)
            self.assertIn(f"{long_column}{i}", rendered_cells)
        self.assertIn("Texto final.", rendered)


if __name__ == "__main__":
    unittest.main()
