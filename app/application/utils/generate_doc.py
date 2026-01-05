import os
from docx import Document
from datetime import datetime
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from copy import deepcopy
from docx.shared import Pt
from docx.enum.text import WD_COLOR_INDEX

from app.domain.quote_structure import Quote, QuoteItem

def generate_document_from_quote(quote_data: Quote):
    main = os.getcwd().split("app")[0]
    template_path = os.path.join(main, "app", "data", "doc_templates", "doc_template.docx")

    document = Document(template_path)
    table_data, total = format_table_data(quote_data.tabla_precios)

    data_dict = {
        "{{DATE}}": datetime.now().strftime("%d/%m/%Y"),
        "{{TITLE}}": quote_data.titulo,
        "{{CLIENT}}": quote_data.persona,
        "{{DESCRIPTION}}": quote_data.descripcion,
        "{{TABLE_DATA}}": table_data,
        "{{FINAL_TOTAL}}": format_number_to_cop(total),
        }

    replace_text(document, data_dict)
    replace_tables(document, data_dict)
    replace_notes_with_bullets(document, "{{NOTES}}", quote_data.notas)

    document.save(os.path.join(main, "app", "data", "doc_templates", "generated_quote.docx"))

    return os.path.join(main, "app", "data", "doc_templates", "generated_quote.docx")


def replace_notes_with_bullets(doc, placeholder, notes):
    for i, p in enumerate(doc.paragraphs):
        if placeholder in p.text:
            insert_bullets_after_paragraph(p, notes)
            break


def insert_bullets_after_paragraph(p, notes):
    parent = p._p.getparent()
    index = parent.index(p._p)
    p.text = ""
    for i, note in enumerate(notes):
        new_p = p._parent.add_paragraph()
        apply_bullet(new_p)

        adding_text_to_run(new_p, note, bold=True, font_size=12, highlight=True)

        parent.remove(new_p._p)
        parent.insert(index + 1 + i, new_p._p)

def apply_bullet(p, level=0):
    p_pr = p._p.get_or_add_pPr()
    num_pr = OxmlElement("w:numPr")

    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), str(level))

    num_id = OxmlElement("w:numId")
    num_id.set(qn("w:val"), "1")

    num_pr.append(ilvl)
    num_pr.append(num_id)
    p_pr.append(num_pr)

def format_table_data(items: list[QuoteItem]) -> tuple[list[tuple], float]:
    table_data = []
    total = 0.0
    for item in items:
        pre_total = item.cantidad * item.precio_unitario
        total += pre_total
        row = (
            item.cantidad,
            item.material,
            format_number_to_cop(item.precio_unitario),
            format_number_to_cop(pre_total)
        )
        table_data.append(row)

    return table_data, total

def format_number_to_cop(number: float) -> str:
    return "$ {:,.2f}".format(number)

def replace_text(doc: type[Document], replacements: dict):
    for p in doc.paragraphs:
        for key, value in replacements.items():
            if key in p.text:
                if not isinstance(value, str):
                    value = str(value)
                # p.text = p.text.replace(key, value)
                full_text = p.text
                before, after = full_text.split(key, 1)
                for r in p.runs:
                    r.text = ""

                if before:
                    adding_text_to_run(p, before, bold=True, font_size=12)

                adding_text_to_run(p, value, bold=True, font_size=12)

                if after:
                    adding_text_to_run(p, after, bold=True, font_size=12)

def adding_text_to_run(p, text, bold=True, font_size=12, highlight=False):
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(font_size)

    if highlight:
        run.font.highlight_color = WD_COLOR_INDEX.YELLOW

def replace_tables(doc: type[Document], table_data: dict):
    item_data = table_data["{{TABLE_DATA}}"]

    table = doc.tables[0]
    template_row = table.rows[1]
    table._tbl.remove(table.rows[1]._tr)

    for item in item_data:
        new_row = deepcopy(template_row._tr)
        table._tbl.append(new_row)
        row = table.rows[-1]
        for i, value in enumerate(item):
            cell = row.cells[i]
            value = str(value)
            p = cell.paragraphs[0]
            if p.runs:
                p.runs[0].text = value
            else:
                p.add_run(value)


if __name__ == "__main__":
    from docx import Document

    main = os.getcwd().split("app")[0]
    template_path = os.path.join(main, "app", "data", "doc_templates", "doc_template.docx")

    document = Document(template_path)
    for style in document.styles:
        print(style.name, "-", style.type)
