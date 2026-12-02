"""Tests for skills/_consumer_drafting_base/fix_docx_tables.py."""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.shared import Cm

SRC_ROOT = Path(__file__).resolve().parent.parent
FIX_SCRIPT = SRC_ROOT / "skills" / "_consumer_drafting_base" / "fix_docx_tables.py"


def _load_fix_module():
    spec = importlib.util.spec_from_file_location("fix_docx_tables", FIX_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_fix_table_profiles_and_header_locking():
    mod = _load_fix_module()
    doc = Document()

    for n_cols, expected_pct in mod.PROFILES.items():
        table = doc.add_table(rows=2, cols=n_cols)
        table.rows[0].cells[0].text = "Header"
        table.rows[1].cells[0].text = "Value"

        mod.fix_table(table)

        layout = table._tbl.tblPr.find(qn("w:tblLayout"))
        assert layout is not None
        assert layout.get(qn("w:type")) == "fixed"

        grid_cols = table._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
        expected_twips = [
            str(int((mod.USABLE_WIDTH_CM * p / 100) * 567))
            for p in expected_pct
        ]
        assert [gc.get(qn("w:w")) for gc in grid_cols] == expected_twips

        for cell in table.rows[0].cells:
            assert cell.vertical_alignment == WD_ALIGN_VERTICAL.CENTER
            for p in cell.paragraphs:
                assert p.alignment == WD_ALIGN_PARAGRAPH.CENTER
                assert p.paragraph_format.first_line_indent == Cm(0)

    # Unknown column count (e.g. 6 columns) falls back to uniform widths
    table6 = doc.add_table(rows=1, cols=6)
    mod.fix_table(table6)
    grid_cols6 = table6._tbl.find(qn("w:tblGrid")).findall(qn("w:gridCol"))
    assert len(grid_cols6) == 6


def test_fix_docx_tables_cli_main(tmp_path, monkeypatch):
    mod = _load_fix_module()
    in_path = tmp_path / "sample.docx"
    out_path = tmp_path / "fixed.docx"

    doc = Document()
    table = doc.add_table(rows=2, cols=2)
    table.rows[0].cells[0].text = "Date"
    table.rows[0].cells[1].text = "Event"
    doc.save(str(in_path))

    monkeypatch.setattr(sys, "argv", ["fix_docx_tables.py", str(in_path), str(out_path)])
    mod.main()

    assert out_path.is_file()
    fixed = Document(str(out_path))
    layout = fixed.tables[0]._tbl.tblPr.find(qn("w:tblLayout"))
    assert layout is not None
    assert layout.get(qn("w:type")) == "fixed"
